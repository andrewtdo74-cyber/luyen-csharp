---
description: Dựng video bài giảng Luyện C# từ kịch bản (motion-studio), giống hệt video mẫu bài 1.2
argument-hint: <mã bài, ví dụ t1c>
---

Dùng skill motion-studio làm video bài giảng cho bài có mã **$ARGUMENTS** trên dashboard luyen-csharp.

## 1. Tìm đúng file

Mở `kich-ban/DANH-SACH-BAI.md`, tìm dòng có mã `$ARGUMENTS`. Dòng đó cho biết:
- **Kịch bản**: đường dẫn `kich-ban/<thư mục>/kich-ban.md`. Đây là nguồn sự thật cho lời thoại, màn hình và hiệu ứng của 12 cảnh.
- **Video**: thư mục dự án cần tạo, dạng `videos/bai-L-K-...`.
- **File nội dung**: file của luyen-csharp sẽ nhận dòng `VIDEO:` sau khi đăng YouTube.

Nếu cột "Kịch bản" ghi "đang viết" hoặc file kịch bản chưa có, dừng lại và báo mình.
Đọc thêm `kich-ban/HUONG-DAN-CHUNG.md` và mục "Thông tin dựng video" ở cuối kịch bản (câu "The one message").
Đường dẫn có dấu cách: luôn đặt trong dấu nháy kép khi chạy lệnh.

## 2. Giữ y nguyên thiết kế của video mẫu

Video mẫu đã duyệt và đã đăng: `videos/bai-1-2-write-writeline` (xem `BRIEF.md` của nó).
- Chép `frame.md` và `assets/theme.css` sang dự án mới. Không chọn phong cách mới, không mở gallery.
- Dùng lại cách dựng cảnh của bài 1.2: nền giấy sáng, chữ đen, nhấn vàng (vàng chỉ làm nền nhấn, không làm màu chữ trên nền trắng), code trong khung tối kiểu Rider, console có con trỏ "cây bút", logo "Luyện C#" dựng bằng chữ.
- Cảnh nào cùng dạng với bài 1.2 thì lấy composition tương ứng làm khuôn: mở đầu (s01), bảng lỗi hay gặp (s09), mô phỏng Rider (s10, có nhãn "Bước N/6", phóng to chỗ thao tác, phím tắt hiện thành biểu tượng phím), bài tập (s11), tổng kết (s12).
- Mỗi cảnh một sub-composition (12 khối trên timeline).
- BRIEF.md viết theo mẫu BRIEF của bài 1.2, thay nội dung bài mới.

## 3. Giọng đọc

- Nếu thư mục `voice` cạnh kịch bản chưa đủ 12 file thì chạy (giọng nữ HoaiMy, mặc định -10%):
  `python kich-ban/tao-giong.py "<kịch bản>" "<thư mục kịch bản>/voice"`
- Script tự áp bảng "Phát âm thêm" cuối kịch bản. Nghe thử vài file; từ nào đọc sai thì sửa bảng đó trong kịch bản rồi tạo lại riêng cảnh đó bằng `--canh N`.
- Chép `canh-01.mp3 … canh-12.mp3` vào `assets/voice/` của dự án video. Dùng `canh-NN.words.json` để khớp từng chuyển động với đúng chữ đang được đọc.
- Các chỗ `[dừng N giây]` trong kịch bản đã là khoảng lặng có sẵn trong file giọng; không chèn thêm.
- Độ dài mỗi cảnh = độ dài file giọng + 1 giây (cảnh bài tập + 3 giây, cảnh cuối + 5 giây).

## 4. Nội dung trên màn hình

- Chữ trên màn hình tiếng Việt có dấu. Code và output không dấu, đúng nguyên văn kịch bản, font monospace.
- Cảnh bài tập chỉ nêu đề và kết quả cần đạt, không gợi ý, không hiện lời giải.
- Variables nhãn tiếng Việt như bài 1.2: course_name "Tên khóa học", lesson_label "Nhãn bài", lesson_title "Tiêu đề bài", accent "Màu nhấn", exercise "Bài tập", homework "Bài về nhà", next_lesson "Bài sau".

## 5. Thứ tự làm và duyệt

1. Storyboard (bảng cảnh + ảnh tĩnh) cho mình duyệt.
2. Làm thử cảnh 1–3 có chuyển động và giọng, mở preview cho mình xem.
3. Mình duyệt xong thì làm hết cảnh 4–12 một lèo, không dừng chờ.
4. Mở preview toàn bộ. Mình đồng ý thì render MP4 vào `renders/`.
5. Ghi vào BRIEF.md mục "Delivered" (thời lượng, đường dẫn MP4).

Không nhạc nền. Nói chuyện với mình bằng tiếng Việt.
Sau khi render, mình tự đăng YouTube (Unlisted) rồi dùng lệnh `/gan-video` để gắn link vào dashboard.
