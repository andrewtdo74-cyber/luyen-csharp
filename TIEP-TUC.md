# Tiếp tục làm video bài giảng (cập nhật 2026-12-12, 11:22)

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
| 2.1 | t2a | Đã render (7:35), chưa gắn YouTube |
| 2.2 | t2b | Đã render (7:30), đã gắn YouTube https://youtu.be/dp57TF9fg_M |
| 3.1 | t3a | Đã render (7:23), đã gắn YouTube https://youtu.be/e1osn4t3gCA |
| 3.2 | t3b | Đã render (6:56), đã gắn YouTube https://youtu.be/d7XP7c9pSXE |
| còn lại | xem kich-ban/DANH-SACH-BAI.md (tiếp theo: 4.1 t4a) | chưa làm |

File MP4 không lên git (renders/). Render lại được bằng render.sh.

## Cách làm một bài
1. Giọng: `FFMPEG=<ffmpeg.exe> PYTHONIOENCODING=utf-8 python kich-ban/tao-giong.py "kich-ban/<thư mục>/kich-ban.md" "kich-ban/<thư mục>/voice"` (cần `pip install edge-tts`; tắt WARP nếu lỗi).
2. Viết spec `videos/_engine/specs/<mã>.py` (xem s0a…s0d làm mẫu; khung Run nhiều kết quả: "runs" + step "run": k; cue = cụm từ trong lời đọc đã đổi phát âm, xem words.json).
3. `python videos/_engine/build.py videos/_engine/specs/<mã>.py`
4. `npx --yes hyperframes@0.8.181 check` và `snapshot` trong thư mục video, xem ảnh.
5. `bash videos/_engine/render.sh <tên thư mục video>`
6. Khi có link YouTube: thêm `VIDEO: <link>` dưới `--- LESSON <mã>` trong luyen-csharp/content/level-*.txt, chạy `python tools/build_lessons.py`, commit + push repo luyen-csharp.

## Công cụ trong videos/_engine
- `specs/`: đã có kịch bản dựng cho mọi bài tới 16.3; `helpers.py` là các khối dùng chung.
- `python check_cues.py specs/<mã>.py`: kiểm tra mọi cue (chưa có giọng thì dùng thời gian giả).
- `bash preview.sh <mã>`: dựng + check + ảnh xem trước trong `.snaps/`.
- `bash rq.sh <thư mục video>`: render, tự xếp hàng nếu đang có bài khác render.
- `python finish.py <mã> <m:ss> <mã bài sau>`: ghi TIEP-TUC.md, commit và push.
- `bash voice_all.sh 0 2` và `bash voice_all.sh 1 2` (hai cửa sổ chạy song song): tạo giọng cho mọi bài còn thiếu, cảnh có rồi thì bỏ qua.
- `bash auto.sh <file duyệt> <mã> <mã> …`: làm lần lượt từng bài (chờ đủ 12 cảnh giọng và mã bài có trong file duyệt, rồi kiểm tra cue, dựng, render, commit, push). File duyệt: mỗi dòng một mã.

## Đang dở lúc tắt máy (2026-12-12, khoảng 11:30)
- Yêu cầu của người dùng: làm hết các bài còn lại, không cần chờ duyệt; xong bài nào báo bài đó.
- Giọng: đủ tới bài 5.1; bài 5.2 và 6.1 mới có cảnh 01–08; từ 6.2 trở đi chưa có. Chạy `voice_all.sh` để làm tiếp.
- Spec: có đủ tới 16.3, mọi cue đã kiểm tra OK bằng thời gian giả hoặc giọng thật.
- build.py vừa sửa: code dài tự cuộn tới dòng đang giảng, cảnh đoán không che câu hỏi, nhãn dài dưới chân tự thu nhỏ, gõ code xong mới hiện kết quả. Riêng sửa đổi cuối (gõ code xong mới hiện kết quả) CHƯA xem thử trên hình.
- Trước khi render mỗi bài từ 4.1: chạy `bash preview.sh <mã>` và xem ảnh trong `.snaps/`, nhất là cảnh 10. Bài 16.1, 16.2, 16.3 chưa xem bố cục lần nào.
- Bài tiếp theo: 4.1 (t4a), dựng lại bằng build.py mới rồi render.

## Cài trên máy mới
- motion-studio: chép thư mục `motion-studio/` vào `~/.claude/skills/motion-studio`, chạy `bash ~/.claude/skills/motion-studio/scripts/install.sh`, mở phiên Claude Code mới.
- Python 3 + `pip install edge-tts`.
- Clone thêm repo dashboard: https://github.com/andrewtdo74-cyber/luyen-csharp
- FFPROBE trong build.py và render.sh nay tự lấy theo thư mục người dùng (~/.claude/skills/motion-studio/...), không cần sửa theo tên user; muốn dùng file khác thì đặt biến môi trường FFPROBE. render.sh tự tìm thư mục video cạnh _engine, chạy được bằng Git Bash.
- ffmpeg cho tao-giong.py: `FFMPEG=~/.claude/skills/motion-studio/node_modules/ffmpeg-static/ffmpeg.exe`.
- Cue trong spec viết theo chữ gốc của kịch bản cũng được, build.py tự đổi phát âm.
