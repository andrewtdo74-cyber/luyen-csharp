---
workflow: general-video
flow: automation
storyboard: no
message: "Tu mo lai HocCSharp, sua, chay, roi dan code vao dashboard."
destination: youtube
aspect: 1920x1080
language: vi
audience: "Đã chạy và sửa được Program.cs"
length: theo giọng thật (mỗi cảnh = giọng canh-NN.mp3 + 1 s; cảnh 11 +3 s, cảnh 12 +5 s)
angle: lecture
voice: vi-VN-HoaiMyNeural (Edge TTS, -10%)
---

## Intent

Video bài giảng Level 0 · Bài 5 "Đóng và tự mở lại project" của khóa Luyện C#. 12 cảnh theo đúng kịch bản
`../../kich-ban/Level 00 - Bai hoc 5 - Dong va tu mo lai project/kich-ban.md` (lời thoại, màn hình, hiệu ứng). Xưng "mình – bạn".

## Assets

- Kịch bản gốc (nguồn sự thật).
- `../../kich-ban/Level 00 - Bai hoc 5 - Dong va tu mo lai project/voice/canh-01.mp3 … canh-12.mp3` + `canh-NN.words.json`, chép vào `assets/voice/`.

## Customizations

- Giữ y nguyên thiết kế video mẫu `../bai-1-2-write-writeline` (frame.md, assets/theme.css): nền sổ kẻ dòng,
  chữ đen, vàng #ffe600 chỉ làm nền nhấn, code trong khung tối kiểu Rider, logo "Luyện C#" dựng bằng chữ.
- Dựng bằng `../_engine/build.py` với spec `../_engine/specs/s0e.py`; mốc chuyển động lấy từ words.json.
- Mỗi cảnh một sub-composition (12 khối). Variables nhãn tiếng Việt như bài 1.2.

## Notes

- Người dùng cho làm thẳng tới render, không cần storyboard/preview duyệt (2026-12-10).
- Không nhạc nền. Bài tập chỉ nêu đề, không giải.

## Delivered (2026-12-11)

- Render: `renders/bai-0-5-dong-va-tu-mo-lai-project.mp4` — 6:28, 1920×1080, 30 fps, có giọng, 16 MB.
- YouTube: https://youtu.be/bhQS6p42PL0
