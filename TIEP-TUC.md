# Tiếp tục làm video bài giảng (cập nhật 2026-12-11, 17:20)

## Tiến độ
| Bài | Mã | Trạng thái |
|---|---|---|
| 1.2 | t1b | Đã có video (mẫu thiết kế: videos/bai-1-2-write-writeline) |
| 1.3 | t1c | Đã render, đã gắn YouTube https://youtu.be/Oapcil9wY5E |
| 0.1 | s0a | Đã render (7:08), đã gắn YouTube https://youtu.be/q4luUst1zl4 |
| 0.2 | s0b | Đã render (7:53), đã gắn YouTube https://youtu.be/u-ZvTvPiI9A |
| 0.3 | s0c | Đã render (6:55), đã gắn YouTube https://youtu.be/p-SSVywcxSc |
| 0.4 | s0d | Đã render (6:21), đã gắn YouTube https://youtu.be/IjvG84VCF9o |
| 0.5 | s0e | Đã render (6:28), đã gắn YouTube https://youtu.be/bhQS6p42PL0 |
| 1.1 | t1a | Đã render (6:36), đã gắn YouTube https://youtu.be/ArFCXHEPk_g |
| 2.1 | t2a | Spec đã viết (specs/t2a.py, đã chạy thử cue cảnh 1–7 khớp); giọng có cảnh 1–9, còn thiếu 10–12; chưa dựng |
| còn lại | xem kich-ban/DANH-SACH-BAI.md | chưa làm |

File MP4 không lên git (renders/). Render lại được bằng render.sh.

## Làm tiếp bài 2.1 trên máy khác
1. Tạo giọng cảnh còn thiếu: `python kich-ban/tao-giong.py --canh N "kich-ban/Level 02 - Bai hoc 1 - Bien chiec hop co ten/kich-ban.md" "kich-ban/Level 02 - Bai hoc 1 - Bien chiec hop co ten/voice"` với N = 10, 11, 12 (Edge TTS hay báo NoAudioReceived: cứ chạy lại).
2. `python videos/_engine/build.py videos/_engine/specs/t2a.py`, rồi check, snapshot, render như các bước dưới.

## Cách làm một bài
1. Giọng: `FFMPEG=<ffmpeg.exe> PYTHONIOENCODING=utf-8 python kich-ban/tao-giong.py "kich-ban/<thư mục>/kich-ban.md" "kich-ban/<thư mục>/voice"` (cần `pip install edge-tts`; tắt WARP nếu lỗi).
2. Viết spec `videos/_engine/specs/<mã>.py` (xem s0a…s0d làm mẫu; khung Run nhiều kết quả: "runs" + step "run": k; cue = cụm từ trong lời đọc đã đổi phát âm, xem words.json).
3. `python videos/_engine/build.py videos/_engine/specs/<mã>.py`
4. `npx --yes hyperframes@0.8.181 check` và `snapshot` trong thư mục video, xem ảnh.
5. `bash videos/_engine/render.sh <tên thư mục video>`
6. Khi có link YouTube: thêm `VIDEO: <link>` dưới `--- LESSON <mã>` trong luyen-csharp/content/level-*.txt, chạy `python tools/build_lessons.py`, commit + push repo luyen-csharp.

## Cài trên máy mới
- motion-studio: chép thư mục `motion-studio/` vào `~/.claude/skills/motion-studio`, chạy `bash ~/.claude/skills/motion-studio/scripts/install.sh`, mở phiên Claude Code mới.
- Python 3 + `pip install edge-tts`.
- Clone thêm repo dashboard: https://github.com/andrewtdo74-cyber/luyen-csharp
- FFPROBE trong build.py và render.sh nay tự lấy theo thư mục người dùng (~/.claude/skills/motion-studio/...), không cần sửa theo tên user; muốn dùng file khác thì đặt biến môi trường FFPROBE. render.sh tự tìm thư mục video cạnh _engine, chạy được bằng Git Bash.
- ffmpeg cho tao-giong.py: `FFMPEG=~/.claude/skills/motion-studio/node_modules/ffmpeg-static/ffmpeg.exe`.
- Cue trong spec phải viết theo phát âm đã đổi (ví dụ "pro dếch", "xô lu sần", "Rai đờ"), không viết chữ gốc.
