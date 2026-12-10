---
workflow: general-video
flow: automation
storyboard: yes
message: "Dau \\ bao ky tu sau la dac biet: \\n xuong dong, \\\" nhay kep, \\\\ dau \\."
destination: youtube
aspect: 1920x1080
language: vi
audience: "Đã biết WriteLine và Write (đã xem video Level 1 · Bài 2)"
length: theo giọng thật (mỗi cảnh = độ dài file giọng canh-NN.mp3 + 1 s)
angle: lecture
voice: vi-VN-HoaiMyNeural (Edge TTS, -10%)
---

## Intent

Video bài giảng Level 1 · Bài 3 "Ký tự đặc biệt trong chuỗi" của khóa Luyện C# (mã bài `t1c` trên
dashboard), bài cuối của Level 1. 12 cảnh theo đúng kịch bản
`../../kich-ban/Level 01 - Bai hoc 3 - Ky tu dac biet trong chuoi/kich-ban.md`, nhịp một buổi học:
mở đầu → nhắc bài cũ → vấn đề → giảng escape sequence → đoán → giải thích → dấu @ → thử sửa → lỗi hay
gặp → làm mẫu Rider → bài tập 1.4 → tổng kết Level 1. Xưng "mình – bạn". Sau video, người học in được
\n, \t, \", \\ và dùng @ cho đường dẫn.

## Assets

- Kịch bản gốc (nguồn sự thật cho lời thoại, màn hình, hiệu ứng).
- `../../kich-ban/Level 01 - Bai hoc 3 - Ky tu dac biet trong chuoi/voice/canh-01.mp3 … canh-12.mp3`
  và `canh-NN.words.json` (mốc từng từ); chép vào `assets/voice/`.

## Customizations

- Giữ y nguyên thiết kế video mẫu `../bai-1-2-write-writeline` (`frame.md`, `assets/theme.css` chép
  nguyên): nền sổ kẻ dòng trắng, chữ đen, vàng #ffe600 chỉ làm nền nhấn, code trong khung tối kiểu Rider,
  console "trang giấy" có con trỏ cây bút, logo "Luyện C#" dựng bằng chữ.
- Cặp ký tự đặc biệt (\n, \t, \", \\, @) luôn có nền vàng khi được nhắc tới.
- Khuôn cảnh lấy từ bài 1.2: s01 mở đầu, s09 ba thẻ lỗi, s10 mô phỏng Rider ("Bước N/6", phóng to chỗ
  thao tác, phím tắt thành biểu tượng phím), s11 bài tập, s12 tổng kết.
- Mỗi cảnh một sub-composition (12 khối trên timeline).
- Variables (nhãn tiếng Việt): course_name "Tên khóa học", lesson_label "Nhãn bài", lesson_title
  "Tiêu đề bài", accent "Màu nhấn", exercise "Bài tập", homework "Bài về nhà", next_lesson "Bài sau".
  Code và output cố định trong từng cảnh.

## Notes

- Quy trình duyệt: storyboard (bảng cảnh + ảnh tĩnh) → thử cảnh 1–3 có chuyển động và giọng → làm hết
  4–12 một lèo → preview toàn bộ → render khi được đồng ý.
- Không nhạc nền.
- Chữ trên màn hình tiếng Việt có dấu; code và output không dấu, đúng nguyên văn kịch bản.
- Bài tập cuối video chỉ nêu đề và kết quả cần đạt, không gợi ý, không giải.
- Khoảng lặng `[dừng N giây]` đã có sẵn trong file giọng.

## Delivered (2026-12-10)

- Render: `renders/bai-1-3-ky-tu-dac-biet-trong-chuoi.mp4` — 7:28, 1920×1080, 30 fps, có giọng, 22.6 MB.
- Chưa đăng YouTube; sau khi đăng dùng `/gan-video t1c <link>` để gắn vào bài `t1c`.
- Đã đăng YouTube (Unlisted): https://youtu.be/Oapcil9wY5E, gắn vào bài `t1c` trên luyen-csharp (chờ push).
