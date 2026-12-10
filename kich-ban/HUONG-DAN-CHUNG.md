# Hướng dẫn chung cho mọi kịch bản video Luyện C#

Mỗi bài học có một thư mục riêng trong `E:\Hoc CSharp\kich-ban\`, tên dạng `Level 03 - Bai hoc 1 - Toan tu so hoc`. Trong mỗi thư mục:

- `kich-ban.md`: kịch bản 12 cảnh (Màn hình / Lời thoại / Hiệu ứng).
- `voice\canh-01.mp3` … `canh-12.mp3`: giọng đọc, tạo bằng script `tao-giong.py` (thư mục này chỉ có sau khi chạy script).

## Quy tắc chung đã chốt

- **Nhịp bài giảng:** nhắc bài cũ → vấn đề → giảng → đoán → giải thích → thử sửa → lỗi hay gặp → làm mẫu → bài tập → tổng kết.
- **Giảng kỹ:** tách từng phần của lệnh ra giải thích; sau mỗi bước nói rõ máy đang làm gì; có ví dụ đời thường; chấp nhận video dài hơn.
- **Xưng hô:** "mình – bạn".
- **Cảnh làm mẫu:** mô phỏng Rider, đi từng bước có đánh số, phóng to chỗ đang thao tác, hiện phím tắt trên màn hình, có một lần cố ý làm sai để xem Rider báo lỗi.
- **Bài tập cuối video:** chỉ nêu đề và kết quả cần đạt, không gợi ý, không giải. Lời giải nằm ở nút Bài giải trên dashboard.
- Chữ trên màn hình tiếng Việt có dấu; mọi code và output không dấu, font monospace, đặt trong khung tối kiểu Rider; màu nhấn vàng.
- "Bài học" là bài lý thuyết (video); "bài tập 3.2" là bài tập trong dashboard.

## Quy ước trong kịch bản

- **Màn hình**: những gì hiện trên video.
- **Lời thoại**: câu giọng AI đọc nguyên văn. `[dừng N giây]` là khoảng lặng, không đọc.
- **Hiệu ứng**: chuyển động gợi ý cho motion-studio.
- Mốc thời gian là ước tính; mỗi cảnh co giãn theo độ dài file `voice/canh-NN.mp3`.

## Tạo giọng đọc (Edge TTS)

Trong Claude Code ở thư mục `E:\Hoc CSharp`:

```text
python kich-ban/tao-giong.py "kich-ban/<ten thu muc>/kich-ban.md" "kich-ban/<ten thu muc>/voice"
```

Tùy chọn: `--giong nam`, `--toc-do -10%`, `--canh 3,7` (tạo lại vài cảnh), `--xem-truoc` (chỉ in câu sẽ đọc). Từ nào đọc sai thì thêm vào bảng `PHAT_AM` đầu script.

## Dựng video (motion-studio)

Trong Claude Code mở ở `E:\Hoc CSharp`, gõ `/clear` rồi dán (thay `t1c` bằng mã bài, tra trong `kich-ban/DANH-SACH-BAI.md`):

```text
Lam theo kich-ban/lenh-claude-code/lam-video.md voi ma bai t1c
```

File đó tự tìm kịch bản, tạo giọng nếu chưa có, dùng lại thiết kế của video mẫu `videos/bai-1-2-write-writeline`, và đi theo thứ tự storyboard → thử cảnh 1–3 → làm hết → preview → render.

Đăng YouTube (Unlisted) xong thì dán: `Lam theo kich-ban/lenh-claude-code/gan-video.md voi t1c <link>` để thêm dòng `VIDEO:` vào bài trên dashboard.

Muốn gõ ngắn thành `/lam-video t1c` và `/gan-video t1c <link>`: chép 2 file trong `kich-ban/lenh-claude-code/` vào `E:\Hoc CSharp\.claude\commands\` (tạo thư mục `commands` nếu chưa có), rồi mở lại Claude Code.

Video dài nên dựng lâu và tốn usage; mỗi video nên bắt đầu bằng `/clear`.

## Phát âm chung cho giọng AI

Script `tao-giong.py` tự thay các từ sau khi đọc. Mỗi kịch bản ghi thêm từ mới của bài đó ở cuối.

| Chữ | Đọc là |
|---|---|
| C# | Xi sáp |
| Console | Con xôn |
| Write / WriteLine | Rai / Rai lai |
| Rider | Rai đờ |
| Run | Ran |
| Shift + F10 | Síp cộng ép mười |
| Ctrl / Control | Con trôn |
| Delete / Enter / End | Đi lít / En tơ / En |
| Program.cs | Prô gram chấm xi ét (viết sẵn trong lời thoại) |
