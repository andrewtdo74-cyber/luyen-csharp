---
workflow: general-video
flow: automation
storyboard: no
message: "x += 5 la x = x + 5; x++ tang 1; Math co san can, luy thua, lam tron."
destination: youtube
aspect: 1920x1080
language: vi
audience: "Đã biết + - * / %, bẫy chia số nguyên"
length: theo giọng thật (mỗi cảnh = giọng canh-NN.mp3 + 1 s; cảnh 11 +3 s, cảnh 12 +5 s)
angle: lecture
voice: vi-VN-HoaiMyNeural (Edge TTS, -10%)
---

## Intent

Video bài giảng Level 3 · Bài 2 "Gán kết hợp, ++/-- và Math" của khóa Luyện C#. 12 cảnh theo đúng kịch bản
`../../kich-ban/Level 03 - Bai hoc 2 - Gan ket hop tang giam va Math/kich-ban.md` (lời thoại, màn hình, hiệu ứng). Xưng "mình – bạn".

## Assets

- Kịch bản gốc (nguồn sự thật).
- `../../kich-ban/Level 03 - Bai hoc 2 - Gan ket hop tang giam va Math/voice/canh-01.mp3 … canh-12.mp3` + `canh-NN.words.json`, chép vào `assets/voice/`.

## Customizations

- Giữ y nguyên thiết kế video mẫu `../bai-1-2-write-writeline` (frame.md, assets/theme.css): nền sổ kẻ dòng,
  chữ đen, vàng #ffe600 chỉ làm nền nhấn, code trong khung tối kiểu Rider, logo "Luyện C#" dựng bằng chữ.
- Dựng bằng `../_engine/build.py` với spec `../_engine/specs/t3b.py`; mốc chuyển động lấy từ words.json.
- Mỗi cảnh một sub-composition (12 khối). Variables nhãn tiếng Việt như bài 1.2.

## Notes

- Người dùng cho làm thẳng tới render, không cần storyboard/preview duyệt (2026-12-10).
- Không nhạc nền. Bài tập chỉ nêu đề, không giải.

## Delivered (2026-12-12)

- Render: `renders/bai-3-2-gan-ket-hop-tang-giam-va-math.mp4` — 6:56, 1920×1080, 30 fps, có giọng, 17 MB.
- YouTube: https://youtu.be/d7XP7c9pSXE
