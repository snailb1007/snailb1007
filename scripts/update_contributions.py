#!/usr/bin/env python3
"""Regenerate the Contributions section of README.md.

Lists pull requests and issues the user opened in repositories they do not
own, using the GitHub search API. Only public activity is returned.

Order: pull requests first, then issues. Within each group, accepted items
come first (merged PRs, issues closed as completed), then open ones; ties are
broken by the target project's star count, then by newest first.

Left out on purpose: PRs closed without merging, and issues closed as
"not planned" or "duplicate". They were not accepted, so they are not shown.

Run locally:  python3 scripts/update_contributions.py
In CI, set GITHUB_TOKEN to avoid the unauthenticated rate limit.
"""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

USER = "snailb1007"
README = Path(__file__).resolve().parent.parent / "README.md"
START = "<!-- contributions:start -->"
END = "<!-- contributions:end -->"
MAX_PRS = 10
MAX_ISSUES = 5
EXCLUDE_REPOS: set[str] = set()  # "owner/repo" entries to hide
API = "https://api.github.com"


def get(url: str) -> dict:
    req = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "profile-readme-updater",
        },
    )
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def search(kind: str) -> list[dict]:
    query = f"author:{USER} type:{kind} -user:{USER}"
    items: list[dict] = []
    page = 1
    while True:
        params = urllib.parse.urlencode({"q": query, "per_page": 100, "page": page})
        data = get(f"{API}/search/issues?{params}")
        items.extend(data["items"])
        if not data["items"] or len(items) >= data["total_count"] or page >= 10:
            return items
        page += 1


def repo_name(item: dict) -> str:
    return item["repository_url"].split("/repos/", 1)[1]


def pr_status(item: dict) -> str | None:
    if (item.get("pull_request") or {}).get("merged_at"):
        return "Merged"
    if item["state"] == "open":
        return "Open"
    return None


def issue_status(item: dict) -> str | None:
    if item["state"] == "open":
        return "Open"
    if item.get("state_reason") == "completed":
        return "Resolved"
    return None


RANK = {"Merged": 0, "Resolved": 0, "Open": 1}


def collect(kind: str, status_of, stars: dict[str, int]) -> list[dict]:
    rows = []
    for item in search(kind):
        repo = repo_name(item)
        status = status_of(item)
        if status is None or repo in EXCLUDE_REPOS:
            continue
        rows.append({"repo": repo, "status": status, "item": item})
    for repo in {r["repo"] for r in rows} - stars.keys():
        stars[repo] = get(f"{API}/repos/{repo}")["stargazers_count"]
    rows.sort(
        key=lambda r: (
            RANK[r["status"]],
            -stars[r["repo"]],
            -_timestamp(r["item"]["created_at"]),
        )
    )
    return rows


def _timestamp(iso: str) -> int:
    return int(re.sub(r"\D", "", iso))


def md_escape(text: str) -> str:
    return re.sub(r"([\[\]\\*_`<>])", r"\\\1", text)


def clean_title(text: str, limit: int = 90) -> str:
    text = re.sub(r"^\[[^\]]+\]:?\s*", "", text.strip())  # drop "[Bug]:" style tags
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def render_group(title: str, rows: list[dict], limit: int, kind: str) -> list[str]:
    if not rows:
        return []
    lines = [f"**{title}**", ""]
    for row in rows[:limit]:
        item = row["item"]
        repo = row["repo"]
        lines.append(
            f"- **[{repo}](https://github.com/{repo})**: "
            f"[{md_escape(clean_title(item['title']))}]({item['html_url']}). "
            f"*{row['status']}.*"
        )
    if len(rows) > limit:
        query = urllib.parse.quote(f"author:{USER} is:{kind} -user:{USER}")
        lines.append(
            f"- [All {title.lower()}]"
            f"(https://github.com/search?q={query}&type={'pullrequests' if kind == 'pr' else 'issues'})"
        )
    lines.append("")
    return lines


def render() -> str:
    stars: dict[str, int] = {}
    prs = collect("pr", pr_status, stars)
    issues = collect("issue", issue_status, stars)
    if not prs and not issues:
        return f"{START}\n{END}"
    body = ["## Contributions", ""]
    body += render_group("Pull requests", prs, MAX_PRS, "pr")
    body += render_group("Issues", issues, MAX_ISSUES, "issue")
    return f"{START}\n" + "\n".join(body).rstrip() + f"\n{END}"


def main() -> int:
    text = README.read_text(encoding="utf-8")
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.DOTALL)
    if not pattern.search(text):
        print(f"Markers {START} / {END} not found in {README}", file=sys.stderr)
        return 1
    updated = pattern.sub(lambda _: render(), text, count=1)
    if updated == text:
        print("Contributions unchanged.")
        return 0
    README.write_text(updated, encoding="utf-8")
    print("Contributions updated.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
