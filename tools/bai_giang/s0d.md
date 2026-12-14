--- LESSON s0d | Chạy rồi thay đổi
VIDEO: https://youtu.be/IjvG84VCF9o
## Bạn sẽ học được gì
- Chạy chương trình trong Rider và biết nhìn kết quả ở đâu.
- Sửa một dòng, chạy lại và thấy kết quả thay đổi theo đúng chỗ bạn sửa.
- Làm quen với vòng lặp **sửa → chạy → so kết quả**, cách bạn sẽ học suốt khóa này.

## 1. Chạy chương trình gốc
Mở project `HocCSharp`, mở `Program.cs` (bài trước). File đang có dòng:
```csharp
Console.WriteLine("Hello, World!");
```
1. Bấm nút **tam giác xanh (Run)** ở góc trên bên phải, hoặc phím tắt **Shift + F10**.
2. Chờ vài giây. Khung **Run** hiện ở dưới cùng, có dòng `Hello, World!`.

Lần chạy đầu tiên có thể lâu hơn một chút vì .NET phải dịch toàn bộ project. Những lần sau sẽ nhanh hơn.

:::note Trong khung Run có thêm vài dòng lạ?
Ngoài `Hello, World!`, khung Run có thể hiện đường dẫn tới file chương trình, hoặc dòng `Process finished with exit code 0.` ("chương trình đã chạy xong, không có lỗi"). Đó là Rider báo thêm thông tin, không phải chữ chương trình của bạn in ra. Bạn chỉ cần nhìn những dòng do `Console.WriteLine` in ra.
:::

## 2. Sửa và chạy lại
1. Trong `Program.cs`, đổi phần chữ trong nháy kép thành lời chào của bạn:
```csharp
Console.WriteLine("Xin chao, toi la Andrew!");
```
2. Bấm Run lần nữa. Khung Run giờ hiện câu mới.

:::fig Hình 1. Đổi chữ trong nháy kép, kết quả đổi theo
{{change}}
:::

Bạn chỉ đổi phần chữ **bên trong** dấu nháy kép, giữ nguyên `Console.WriteLine(`, hai dấu nháy, `)` và `;`. Đây là cách sửa an toàn nhất khi mới học: mỗi lần chỉ đổi **một chỗ nhỏ**, chạy lại, rồi mới đổi tiếp.

## 3. Vòng lặp sửa → chạy → so kết quả
:::fig Hình 2. Cách bạn sẽ học trong toàn khóa
{{cycle}}
:::

Người lập trình giỏi cũng làm đúng như vậy: sửa một chút, chạy, nhìn kết quả, rồi sửa tiếp. Đừng viết thật nhiều rồi mới chạy một lần, vì khi có lỗi bạn sẽ không biết lỗi nằm ở đâu.

:::stuck Chạy xong vẫn thấy chữ cũ
Kiểm tra bạn đang sửa đúng `Program.cs` của project đang chạy (tên project ghi ở góc trên). Rider tự lưu file, nhưng bạn có thể bấm **Ctrl + S** cho chắc rồi Run lại.
:::
:::stuck Code bị gạch chân đỏ, không chạy được
Thường là thiếu một dấu. Đối chiếu từng ký tự: đủ cặp nháy kép `" "`, đủ cặp ngoặc `( )`, có dấu `;` ở cuối, chữ `Console` viết hoa chữ C. Bài đầu tiên của Level 1 có danh sách đầy đủ các lỗi hay gặp.
:::
:::stuck Bấm Run nhưng không thấy khung Run
Khung Run có thể đang bị thu nhỏ hoặc bị đóng. Vào menu **View → Tool Windows → Run** để mở lại.
:::

## Tóm tắt bài học
| Việc | Cách làm |
|---|---|
| Chạy chương trình | nút tam giác xanh, hoặc **Shift + F10** |
| Xem kết quả | khung **Run** ở dưới cùng (mất thì vào **View → Tool Windows → Run**) |
| Lưu file | Rider tự lưu, hoặc **Ctrl + S** |

- Mỗi lần chỉ sửa một chỗ nhỏ, chạy lại, so kết quả.

## Tự kiểm tra
:::reveal Câu 1. Phím tắt để chạy chương trình trong Rider là gì?
**Shift + F10**.
:::

:::reveal Câu 2. Muốn chương trình in "Chao buoi sang", bạn sửa phần nào của dòng Console.WriteLine("Hello, World!");?
Chỉ sửa phần chữ giữa hai dấu nháy kép: `Console.WriteLine("Chao buoi sang");`.
:::
