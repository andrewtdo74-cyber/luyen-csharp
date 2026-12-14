--- LESSON s0c | Tạo project đầu tiên
VIDEO: https://youtu.be/p-SSVywcxSc
## Bạn sẽ học được gì
- Tạo một **project**: thư mục chứa chương trình của bạn.
- Hiểu Solution, Project, file `Program.cs` là gì và lồng vào nhau thế nào.
- Tìm và mở được file `Program.cs`, nơi bạn sẽ viết code suốt khóa học.

## 1. Project là gì?
Một chương trình không chỉ có code, mà còn có vài file cài đặt đi kèm. Rider gom tất cả vào một thư mục gọi là **project** (dự án). Nhiều project có thể gom vào một **solution** (giải pháp), giống như nhiều ngăn kéo trong một tủ hồ sơ.

Trong khóa này bạn chỉ cần **một** solution chứa **một** project, cùng tên `HocCSharp`. File quan trọng nhất là `Program.cs`: đuôi `.cs` nghĩa là file chứa code C#.

:::fig Hình 1. Solution chứa Project, Project chứa Program.cs
{{nest}}
:::

## 2. Các bước tạo project trong Rider
:::fig Hình 2. Hộp thoại New Solution, các số ứng với các bước bên dưới
{{dialog}}
:::

Ở màn hình chào của Rider (màn hình hiện ra khi chưa mở project nào), bấm **New Solution**, rồi:
1. Cột bên trái, chọn mẫu **Console** (đôi khi ghi là "Console Application"). "Console" là chương trình chạy trong cửa sổ chữ, đúng loại chúng ta học.
2. Ô **Solution name**: gõ `HocCSharp`. Đây là tên solution, Rider tự đặt tên project giống vậy.
3. Ô **Location**: để mặc định hoặc chọn thư mục dễ nhớ, ví dụ `D:\HocCSharp`. **Ghi lại** thư mục này ra giấy, bài cuối của Level 0 sẽ cần.
4. Ô **Framework**: chọn **net10.0** (bản .NET bạn đã cài ở bài trước).
5. Bấm **Create**. Chờ Rider tạo xong (lần đầu có thể mất 1–2 phút).

:::tip Tên project
Tên nên viết liền, không dấu, không khoảng trắng, ví dụ `HocCSharp`. Tên có dấu hoặc khoảng trắng đôi khi gây lỗi khó hiểu về sau.
:::

## 3. Tìm và mở Program.cs
Bên trái là khung **Explorer** hiện cây thư mục. Mở `HocCSharp` → bấm đúp vào `Program.cs`. Bạn sẽ thấy khoảng 2 dòng:
```csharp
// See https://aka.ms/new-console-template for more information
Console.WriteLine("Hello, World!");
```
- Dòng bắt đầu bằng `//` là **chú thích**: ghi chú cho người đọc, máy bỏ qua. Bạn có thể xóa dòng này.
- Dòng thứ hai là chỉ dẫn in chữ `Hello, World!` ("Xin chào, thế giới!"). **Giữ lại**, chúng ta sẽ chạy và sửa nó ở bài sau.

"Hello, World!" là chương trình truyền thống mà hầu như ai học lập trình cũng viết đầu tiên.

:::stuck Không thấy mẫu Console
Kiểm tra lại đã cài .NET SDK chưa (bài trước, Bước 2). Nếu đã cài, đóng Rider và mở lại. Trong danh sách mẫu, mẫu Console có thể nằm trong nhóm **.NET / .NET Core**.
:::
:::stuck Ô Framework trống hoặc không có net10.0
Rider chưa tìm thấy .NET SDK. Cài .NET SDK (bài trước), sau đó khởi động lại Rider.
:::
:::stuck Không thấy khung Explorer / không tìm thấy Program.cs
Bấm **Alt + 1** để bật khung Explorer. Mở rộng thư mục project bằng cách bấm vào mũi tên bên cạnh tên.
:::

## Tóm tắt bài học
| Từ | Nghĩa |
|---|---|
| Solution | "tủ hồ sơ" chứa một hay nhiều project |
| Project | một chương trình, gồm code và file cài đặt |
| `Program.cs` | file code C# của chương trình, nơi bạn viết code |
| `//` | chú thích, máy bỏ qua |

## Tự kiểm tra
:::reveal Câu 1. Bạn sẽ gõ code vào file nào?
`Program.cs`, nằm trong project `HocCSharp`.
:::

:::reveal Câu 2. Không thấy cây thư mục bên trái thì bấm phím gì?
**Alt + 1** để bật khung Explorer.
:::
