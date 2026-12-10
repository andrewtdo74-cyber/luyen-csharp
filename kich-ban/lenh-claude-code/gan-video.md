---
description: Gắn link YouTube của video bài giảng vào bài học trên dashboard luyen-csharp
argument-hint: <mã bài> <link YouTube>
---

Gắn video cho bài học trên dashboard luyen-csharp. Tham số: $ARGUMENTS (mã bài, rồi link YouTube).

1. Mở `kich-ban/DANH-SACH-BAI.md`, tìm dòng của mã bài để biết **File nội dung** (trong `luyen-csharp/content/`).
2. Trong file đó, tìm dòng `--- LESSON <mã bài> | ...`. Thêm (hoặc thay nếu đã có) dòng `VIDEO: <link>` ngay bên dưới, giống bài t1b.
3. Chạy `python tools/build_lessons.py` trong thư mục `luyen-csharp`, kiểm tra không báo lỗi và `data/lessons.json` có trường video cho bài đó.
4. Cho mình xem diff, rồi hỏi mình trước khi commit và push lên GitHub (push sẽ tự deploy lên Vercel).
5. Ghi link vào mục "Delivered" trong BRIEF.md của thư mục video tương ứng.
