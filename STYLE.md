# Profile style guide

Quy tắc cho `README.md` của profile. Mục tiêu: người đọc tin vì kiểm chứng được, không phải vì trang trí.

## Nguyên tắc

1. **Mọi nhận định phải bấm được.** Mỗi dự án có link tới repo public, store, release hoặc demo. Không có link thì ghi rõ `Private` và không hứa hẹn thêm.
2. **Động từ và danh từ, không tính từ.** Viết "strips tracking parameters from links", không viết "powerful privacy tool". Cấm: *robust, powerful, passionate, professional, cutting-edge, seamless, modern*.
3. **Số liệu chỉ khi có thật và có nguồn.** "2k installs (Play Console)" được; "blazing fast" thì không.
4. **Không widget.** Không typing SVG, thẻ stats, streak, counter, badge trang trí. Lý do: phụ thuộc dịch vụ ngoài, và với tài khoản ít sao thì nó làm nổi điểm yếu thay vì điểm mạnh.
5. **Không emoji.** Cả heading lẫn nội dung.
6. **Một màn hình.** Tối đa 4 dự án featured. Thêm dự án mới thì phải bỏ bớt một.
7. **Trạng thái trung thực.** Dùng đúng một trong: `In development`, `Released`, `Maintained`, `Archived`.
8. **Tiếng Anh, câu ngắn, ngôi thứ nhất.**
9. **Không thông tin cá nhân.** Không email, số điện thoại, mạng xã hội cá nhân, nơi ở, tên công ty. Người cần liên hệ dùng GitHub (issue, discussion) của dự án. Nếu sau này cần kênh liên hệ, chỉ dùng kênh công việc (LinkedIn hoặc email riêng cho công việc).

## Cấu trúc cố định

```
# Tên

1–2 câu: làm gì, ở đâu, xây loại thứ gì.

## Projects        ← tối đa 4 dòng, mỗi dòng theo mẫu bên dưới
## Stack           ← một dòng, chỉ công nghệ đã dùng trong dự án ở trên
```

Mẫu một dòng dự án:

```
- **[Tên](link)**: <làm gì, cho ai, một câu>. <Stack>. *<Trạng thái>.*
```

## Khi nào một dự án được vào README

Đủ cả 4 điều kiện:

- [ ] Repo public có README giải thích dự án làm gì và cách chạy (hoặc có link store/release thật).
- [ ] Dự án làm được một việc cụ thể, không chỉ là scaffold hay bài tập.
- [ ] Commit gần nhất trong 6 tháng, hoặc đã gắn nhãn `Released` / `Archived` rõ ràng.
- [ ] Repo có description và topics trên GitHub.

Dự án private quan trọng: được ghi một dòng, không link, gắn `Private`.

## Quy trình khi có dự án mới

1. Hoàn thiện README + description + topics của repo dự án trước.
2. Viết dòng dự án theo mẫu. Đọc lại và xoá mọi tính từ.
3. Nếu đã đủ 4 dự án: bỏ dòng yếu nhất (ít kiểm chứng được nhất).
4. Cập nhật dòng `Stack` nếu dự án mới thêm công nghệ; bỏ công nghệ không còn dự án nào chứng minh.
5. Cập nhật pinned repos cho khớp danh sách Projects.

## Review định kỳ (mỗi quý)

- [ ] Mọi link còn chạy, không link nào trỏ tới repo private.
- [ ] Trạng thái từng dự án còn đúng.
- [ ] Pinned repos khớp README.
- [ ] Bio và name trên profile còn đúng; không có thông tin cá nhân lọt vào README hoặc repo.
