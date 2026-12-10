---
workflow: general-video
flow: automation
storyboard: yes
message: "Write in xong thì ở lại cùng dòng, WriteLine in xong thì xuống dòng"
destination: youtube
aspect: 1920x1080
language: vi
audience: "Người chưa từng lập trình, đã xem video 'Console.WriteLine — in một dòng'"
length: ~14min (mỗi cảnh = độ dài file giọng canh-NN.mp3)
angle: lecture
voice: vi-VN-HoaiMyNeural (Edge TTS, -10%)
---

## Intent

Video bài giảng Level 1 · Bài 2 "Write và WriteLine — cùng dòng hay xuống dòng" của khóa Luyện C#
(mã bài `t1b` trên dashboard). 12 cảnh theo đúng kịch bản `../../kich-ban/bai-1-2-write-writeline.md`
(lời thoại, màn hình, hiệu ứng từng cảnh), dạy theo nhịp một buổi học: nhắc bài cũ → vấn đề → giảng →
đoán → giải thích → thử sửa → lỗi hay gặp → làm mẫu → bài tập → tổng kết. Giọng như giáo viên đang
giảng, xưng "mình – bạn". Sau video, người học tự chọn đúng Write/WriteLine và tự sửa lỗi chữ dính nhau,
chữ rơi xuống dòng.

## Assets

- ../../kich-ban/bai-1-2-write-writeline.md — kịch bản gốc (nguồn sự thật cho lời thoại và màn hình).
- ../../kich-ban/bai-1-2/voice/canh-01.mp3 … canh-12.mp3 — giọng đọc từng cảnh (tạo bằng
  ../../kich-ban/tao-giong.py, giọng nữ HoaiMy, 0,9×); chép vào assets/voice/ khi dựng. Độ dài file quyết
  định độ dài cảnh.

## Customizations

- Phong cách (người dùng nói): nền sáng, chữ đen, một màu nhấn vàng, code trong khung tối kiểu cửa sổ Rider.
- Màu và font lấy từ dashboard Luyện C#: nền #ffffff, chữ #141413, chữ phụ #5d5d58, mảng nền #ecece8,
  viền #d2d2cc, vàng #ffe600; Hanken Grotesk + JetBrains Mono. Khung code tối #1e1f22, màu cú pháp kiểu
  Rider dark.
- Vàng chỉ làm nền nhấn (dải tô sau chữ đen, ô dấu cách, viền thẻ đang nói, con trỏ "cây bút" trên nền
  tối), không làm màu chữ trên nền trắng.
- Logo "Luyện C#" dựng lại kiểu dashboard: ô vuông đen bo góc chữ C# (mono) + chữ "Luyện C#".
- Cảnh 10: mô phỏng giao diện Rider dark bằng HTML (cây file, editor, gợi ý, khung Run, gạch đỏ lỗi),
  không dùng logo JetBrains.
- Đồng bộ hình với giọng: lấy mốc thời gian từng từ bằng transcribe chạy trên máy.
- Mỗi cảnh một sub-composition (12 khối trên timeline).
- Variables (nhãn tiếng Việt): course_name "Tên khóa học", lesson_label "Nhãn bài", lesson_title
  "Tiêu đề bài", accent "Màu nhấn", exercise "Bài tập", homework "Bài về nhà", next_lesson "Bài sau".
  Code và output cố định trong từng cảnh.

## Notes

- Quy trình duyệt người dùng yêu cầu: storyboard (bảng cảnh + ảnh tĩnh) → làm thử cảnh 1–3 có chuyển
  động và giọng, duyệt trong Studio preview → làm cảnh 4–12 → preview toàn bộ → render khi được đồng ý.
- Không nhạc nền (giữ giọng giảng rõ); có thể thêm lớp nhạc rất nhỏ sau khi dựng nếu người dùng muốn.
- Chữ trên màn hình tiếng Việt có dấu; mọi đoạn code và output không dấu, giống hệt dashboard.
- Bài tập cuối video chỉ nêu đề và kết quả cần đạt, không gợi ý, không giải.
- Render cục bộ 14 phút sẽ lâu; bản thử 1–3 xem trong preview.

## Delivered (2026-12-10)

- Render: `renders/bai-1-2-write-writeline.mp4` — 9:34, 1920×1080, 30 fps (giọng thật ngắn hơn ước tính 14 phút của kịch bản).
- Đã đăng YouTube (Unlisted): https://youtu.be/QU64H9HovLs, gắn vào bài `t1b` trên luyen-csharp.vercel.app.
- Thiết kế (frame.md, assets/theme.css) dùng lại cho các video bài sau.
