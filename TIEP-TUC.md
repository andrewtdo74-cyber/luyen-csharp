# Tiếp tục làm video bài giảng (cập nhật 2026-12-11)

## Tiến độ
| Bài | Mã | Trạng thái |
|---|---|---|
| 1.2 | t1b | Đã có video (mẫu thiết kế: videos/bai-1-2-write-writeline) |
| 1.3 | t1c | Đã render, đã gắn YouTube https://youtu.be/Oapcil9wY5E |
| 0.1 | s0a | Đã render (7:08), đã gắn YouTube https://youtu.be/q4luUst1zl4 |
| 0.2 | s0b | Đã render (7:53), đã gắn YouTube https://youtu.be/u-ZvTvPiI9A |
| 0.3 | s0c | Spec đã viết (videos/_engine/specs/s0c.py), chưa dựng |
| còn lại | xem kich-ban/DANH-SACH-BAI.md | chưa làm |

File MP4 không lên git (renders/). Render lại được bằng render.sh.

## Cách làm một bài
1. Giọng: `FFMPEG=<ffmpeg.exe> PYTHONIOENCODING=utf-8 python kich-ban/tao-giong.py "kich-ban/<thư mục>/kich-ban.md" "kich-ban/<thư mục>/voice"` (cần `pip install edge-tts`; tắt WARP nếu lỗi).
2. Viết spec `videos/_engine/specs/<mã>.py` (xem s0a/s0b/s0c làm mẫu; cue = cụm từ trong lời đọc đã đổi phát âm, xem words.json).
3. `python videos/_engine/build.py videos/_engine/specs/<mã>.py`
4. `npx --yes hyperframes@0.8.181 check` và `snapshot` trong thư mục video, xem ảnh.
5. `bash videos/_engine/render.sh <tên thư mục video>`
6. Khi có link YouTube: thêm `VIDEO: <link>` dưới `--- LESSON <mã>` trong luyen-csharp/content/level-*.txt, chạy `python tools/build_lessons.py`, commit + push repo luyen-csharp.

## Cài trên máy mới
- motion-studio: chép thư mục `motion-studio/` vào `~/.claude/skills/motion-studio`, chạy `bash ~/.claude/skills/motion-studio/scripts/install.sh`, mở phiên Claude Code mới.
- Python 3 + `pip install edge-tts`.
- Clone thêm repo dashboard: https://github.com/andrewtdo74-cyber/luyen-csharp
- Sửa đường dẫn FFPROBE trong videos/_engine/build.py và render.sh nếu tên user khác `MSI`.
