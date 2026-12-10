# Prompt dựng video bài mới (dán vào session mới)

Thay 3 chỗ trong <...>, rồi dán cả khối dưới đây. Trước khi gửi, tắt Cloudflare WARP để tạo được giọng.

```text
Dùng skill motion-studio làm video bài giảng từ kịch bản "kich-ban/<Level 01 - Bai hoc 3 - Ky tu dac biet trong chuoi>/kich-ban.md".
Thư mục video: videos/<bai-1-3-ky-tu-dac-biet>. Bài này là bài <t1c> trên dashboard luyen-csharp.

Làm giống hệt video bài 1.2 (videos/bai-1-2-write-writeline), đã duyệt và đã đăng:
- Lấy lại frame.md, assets/theme.css và cách dựng cảnh của bài 1.2 (nền giấy sáng, chữ đen, nhấn vàng, code trong khung tối kiểu Rider, console có con trỏ "cây bút"). Không chọn phong cách mới.
- Đọc kich-ban/HUONG-DAN-CHUNG.md và phần "Thông tin dựng video" cuối kịch bản.
- Giọng: chạy kich-ban/tao-giong.py (giọng nữ), file giọng để trong thư mục voice cạnh kịch bản. Dùng file .words.json để khớp hình với lời. Mỗi cảnh dài bằng giọng đọc cộng 1 giây (cảnh bài tập cộng 3 giây, cảnh cuối cộng 5 giây).
- Chữ trên màn hình tiếng Việt có dấu; code và output không dấu, đúng nguyên văn kịch bản.
- Các chữ có thể sửa (tên khóa, nhãn bài, tiêu đề, màu nhấn, bài tập, bài về nhà, bài sau) là variables có nhãn tiếng Việt.

Thứ tự: storyboard (bảng cảnh + ảnh tĩnh) cho mình duyệt → làm thử cảnh 1–3 → mình duyệt xong thì làm hết các cảnh còn lại một lèo, không cần dừng chờ → mở preview → mình đồng ý thì render MP4.
Sau khi render, mình sẽ tự đăng YouTube (Unlisted) rồi gửi link để gắn vào bài trên dashboard (dòng VIDEO: trong luyen-csharp, xem memory).
```
