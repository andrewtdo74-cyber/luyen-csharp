--- LESSON s0e | Đóng và tự mở lại project
VIDEO: https://youtu.be/bhQS6p42PL0
## Bạn sẽ học được gì
- Đóng project đúng cách và tự mở lại được vào lần sau, không cần ai chỉ.
- Biết project nằm ở đâu trên ổ đĩa.
- Nắm quy trình làm một bài tập: từ đọc đề tới lưu bài trên dashboard.

## 1. Đóng và mở lại trong Rider
1. Trong Rider, vào menu **File → Close Solution**. Rider quay về màn hình chào.
2. Ở danh sách bên trái màn hình chào, bấm vào **HocCSharp** để mở lại.
3. Mở `Program.cs`, đổi lời chào thêm một lần nữa, chạy lại.

:::fig Hình 1. Màn hình chào của Rider
{{welcome}}
:::

Bạn cũng có thể tắt hẳn Rider (nút X góc trên bên phải). Lần sau mở Rider, nó thường tự mở lại project bạn dùng gần nhất. Nếu không, bạn sẽ thấy màn hình chào như hình trên.

:::stuck Không thấy HocCSharp trong danh sách
Bấm **Open** ở màn hình chào, tìm tới thư mục bạn đã chọn ở ô Location khi tạo project (ví dụ `D:\HocCSharp`), chọn file `HocCSharp.sln` hoặc chính thư mục đó.
:::

## 2. Project nằm ở đâu trên ổ đĩa?
Project chỉ là một thư mục bình thường. Mở **File Explorer** của Windows (phím **Windows + E**), đi tới thư mục ở ô Location, bạn sẽ thấy:

:::fig Hình 2. Thư mục project trên ổ đĩa
{{disk}}
:::

- `HocCSharp.sln`: file solution. Bấm đúp vào nó cũng mở được project bằng Rider. (Rider bản mới có thể tạo file đuôi `.slnx` thay cho `.sln`, dùng y như nhau.)
- `Program.cs`: file code của bạn.
- `bin` và `obj`: Rider tự tạo khi chạy chương trình. Không cần mở, không cần xóa.

## 3. Quy ước cho cả khóa
- Mọi bài tập đều viết trong `Program.cs` của project `HocCSharp`. Làm bài mới thì **xóa code cũ** (hoặc tạo project mới nếu muốn giữ lại).
- Chạy đúng trong Rider xong, **dán bản code vừa chạy vào dashboard** để lưu lại. Dashboard chỉ lưu phần bạn dán hoặc gõ trên web, không tự đọc được file trong Rider.

:::fig Hình 3. Quy trình làm một bài tập
{{flow}}
:::

:::tip Phím tắt sao chép toàn bộ code
Trong `Program.cs`, bấm **Ctrl + A** (chọn hết), rồi **Ctrl + C** (sao chép). Sang dashboard, bấm vào ô code rồi **Ctrl + V** (dán).
:::

:::tip Muốn giữ lại code bài cũ?
Trước khi xóa, bạn có thể biến code cũ thành chú thích: chọn các dòng đó rồi bấm **Ctrl + /**. Máy sẽ bỏ qua chúng. Nhưng file sẽ dài dần, nên cách gọn nhất vẫn là xóa: code của bạn đã được lưu trên dashboard rồi.
:::

## Tóm tắt bài học
| Việc | Cách làm |
|---|---|
| Đóng project | **File → Close Solution** |
| Mở lại | bấm **HocCSharp** ở màn hình chào, hoặc **Open** rồi tìm thư mục |
| Lưu bài lên dashboard | **Ctrl + A**, **Ctrl + C** trong Rider, rồi **Ctrl + V** trên dashboard |

## Tự kiểm tra
:::reveal Câu 1. Màn hình chào không có HocCSharp. Bạn làm gì?
Bấm **Open**, tìm tới thư mục đã chọn khi tạo project (ví dụ `D:\HocCSharp`), chọn file `HocCSharp.sln`.
:::

:::reveal Câu 2. Viết xong và chạy đúng trong Rider rồi, dashboard có tự biết không?
Không. Bạn phải sao chép code và dán vào ô code trên dashboard.
:::
