# Quy tắc bắt buộc khi sửa repo này

- Mỗi lần sửa `index.html`: chạy `python3 phat-hanh.py` ngay trước khi commit. Lệnh này tăng số bản và ghi ngày giờ Việt Nam vào trang và `phien-ban.json`. Commit cả hai file cùng lúc.
- Không sửa tay số bản hay ngày giờ. Trước khi push chạy `python3 phat-hanh.py --kiem`, phải báo "da dong dau".
- Ghi số bản vào lời nhắn commit, ví dụ `Bản 1.45: ...`.
- Push xong, xem https://hocutien.github.io/baocaotindung/phien-ban.json đã ra số mới rồi mới báo là đã cập nhật, và báo kèm số bản, ngày giờ.
- `phien-ban.json` cũng ghi bản VBA mới nhất, vì file VBA hỏi file này để báo có bản mới.
- Repo công khai: không ghi thông tin riêng hay số liệu.
