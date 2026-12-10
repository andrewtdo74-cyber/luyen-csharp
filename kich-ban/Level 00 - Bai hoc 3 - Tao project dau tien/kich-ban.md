# Kịch bản video – Level 0 · Bài học 3: Tạo project đầu tiên

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 0 · Tạo project đầu tiên (mã `s0c`) |
| Người xem | Đã cài .NET SDK 10 và Rider |
| Mục tiêu sau video | Tạo solution HocCSharp từ mẫu Console; mở được Program.cs; phân biệt dòng chú thích và dòng chỉ dẫn |
| Thời lượng ước tính | khoảng 13 phút |
| Bài tập cuối video | Bài tập 0.3 "Tạo project HocCSharp" (đánh dấu 3 bước) |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo "Luyện C#", "Level 0 · Bài 3", tiêu đề "Tạo project đầu tiên". Mục tiêu:

- Tạo project HocCSharp
- Tìm file Program.cs
- Đọc hiểu code có sẵn

**Lời thoại:**

> Chào bạn. Máy của bạn đã có .NET SDK và Rider. Hôm nay mình sẽ tạo project đầu tiên, tìm ra file nơi bạn sẽ viết code trong suốt khóa học, và đọc hiểu hai dòng code mà Rider tạo sẵn. Bạn mở Rider lên và làm theo nhé.

**Hiệu ứng:** Logo mờ vào, tiêu đề trượt lên, ba mục tiêu hiện lần lượt.

### Cảnh 2 · Nhắc lại bài trước (00:35 – 01:15)

**Màn hình:** Màn hình chào của Rider với nút New Solution; góc trái ghi lại "Bài trước: cài .NET SDK + Rider".

**Lời thoại:**

> Ở bài trước, bạn đã cài .NET SDK, người phiên dịch giúp máy chạy code C Sharp, và cài Rider, nơi viết code. Khi mở Rider, bạn sẽ thấy màn hình chào này, có nút New Solution. Hôm nay mình bắt đầu từ chính nút đó.

**Hiệu ứng:** Nút New Solution sáng nhẹ, nhấp nháy một lần.

### Cảnh 3 · Đặt vấn đề (01:15 – 02:00)

**Màn hình:** Hình ảnh một tập hồ sơ với nhãn "HocCSharp", bên trong có nhiều tờ giấy; một tờ được tô vàng ghi "Program.cs".

**Lời thoại:**

> Code không thể viết lơ lửng ở đâu đó. Nó phải nằm trong một file, và file đó phải nằm trong một thư mục mà Rider và .NET biết cách xử lý. Thư mục đó gọi là project. Bạn có thể hình dung project như một tập hồ sơ: bên trong có nhiều tờ giấy, mỗi tờ là một file. Trong đó có một tờ quan trọng nhất, nơi bạn viết code: file Program chấm xi ét.

**Hiệu ứng:** Tập hồ sơ mở ra, các tờ giấy xòe ra, tờ Program.cs nổi lên trên cùng.

### Cảnh 4 · Project, solution và mẫu Console (02:00 – 03:30)

**Màn hình:** Bảng từ mới:

| Từ | Nghĩa |
|---|---|
| Project | Thư mục chứa chương trình của bạn |
| Solution | Cái hộp chứa một hoặc nhiều project |
| Mẫu Console | Loại chương trình chạy trong cửa sổ chữ |
| Program.cs | File bạn viết code |

**Lời thoại:**

> Có vài từ mới, mình giải thích từng từ. Project là thư mục chứa chương trình của bạn. Solution là cái hộp bên ngoài, có thể chứa một hoặc nhiều project. Khi mới học, mỗi solution chỉ có một project, nên bạn có thể coi hai thứ gần như một.
>
> Khi tạo project, Rider hỏi bạn muốn làm loại chương trình nào. Mình chọn mẫu Console. Console là chương trình chạy trong cửa sổ chữ, giống những gì bạn đã thấy ở bài một: in chữ ra, đọc chữ vào. Đây đúng là loại mình học trong khóa này.
>
> Cuối cùng, Program chấm xi ét là file bạn sẽ viết code. Đuôi chấm xi ét là viết tắt của C Sharp.

**Hiệu ứng:** Các dòng bảng hiện lần lượt. Hình hộp "Solution" bao quanh hình thư mục "Project", bên trong có tờ "Program.cs".

### Cảnh 5 · Đoán trước (03:30 – 04:10)

**Màn hình:** Hai dòng code Rider tạo sẵn, chưa giải thích:

```csharp
// See https://aka.ms/new-console-template for more information
Console.WriteLine("Hello, World!");
```

Câu hỏi: "Khi chạy, dòng nào sẽ in ra chữ?" Đếm ngược 5 giây.

**Lời thoại:**

> Khi tạo xong project, Rider sẽ viết sẵn hai dòng như thế này. Bạn đã biết lệnh Console chấm WriteLine từ bài một. Hãy đoán: khi chạy, dòng nào sẽ in ra chữ trên màn hình, và in ra chữ gì? [dừng 5 giây]

**Hiệu ứng:** Hai dòng nhấp nháy luân phiên trong lúc đếm ngược.

### Cảnh 6 · Giải thích hai dòng có sẵn (04:10 – 05:40)

**Màn hình:** Hai dòng được tách màu: dòng 1 màu xám có nhãn "chú thích — máy bỏ qua", dòng 2 có nhãn "chỉ dẫn in chữ". Khung kết quả:

```text
Hello, World!
```

**Lời thoại:**

> Chỉ có dòng thứ hai in ra chữ, và chữ đó là "Hello, World!".
>
> Dòng thứ nhất bắt đầu bằng hai dấu gạch chéo. Mọi thứ sau hai dấu gạch chéo trên cùng một dòng gọi là chú thích. Chú thích là ghi chú cho người đọc, máy hoàn toàn bỏ qua khi chạy. Ở đây, Rider ghi chú một đường link để bạn đọc thêm nếu muốn. Bạn có thể xóa dòng này mà chương trình vẫn chạy y như cũ.
>
> Dòng thứ hai là chỉ dẫn in chữ quen thuộc: Console chấm WriteLine, trong ngoặc là chữ "Hello, World!" nằm giữa hai dấu nháy kép, cuối dòng là dấu chấm phẩy. Đây là dòng mình giữ lại để sửa ở bài sau.

**Hiệu ứng:** Dòng 1 mờ dần như bị máy "bỏ qua"; mũi tên vàng nối dòng 2 với khung kết quả.

### Cảnh 7 · Chú thích dùng để làm gì (05:40 – 06:30)

**Màn hình:**

```csharp
// In loi chao
Console.WriteLine("Hello, World!"); // dong nay in chu
```

**Lời thoại:**

> Chú thích rất hữu ích khi chương trình dài ra. Bạn có thể viết chú thích trên một dòng riêng, hoặc ở cuối một dòng code, như ví dụ này. Máy chỉ đọc phần trước hai dấu gạch chéo, còn phần sau là lời nhắn cho chính bạn khi đọc lại sau này. Trong khóa học, mình sẽ thường dùng chú thích để đánh dấu chỗ bạn cần viết code.

**Hiệu ứng:** Phần sau `//` ở cả hai dòng chuyển màu xám, có nhãn "máy bỏ qua".

### Cảnh 8 · Thử thay đổi (06:30 – 07:20)

**Màn hình:** Xóa dòng chú thích, chỉ còn:

```csharp
Console.WriteLine("Hello, World!");
```

Kết quả sau 3 giây: `Hello, World!`

**Lời thoại:**

> Mình thử xóa dòng chú thích đi. Theo bạn, kết quả có thay đổi không? [dừng 3 giây] Không thay đổi gì cả, vẫn là "Hello, World!". Vì máy vốn đã bỏ qua dòng chú thích, nên có hay không cũng như nhau. Ngược lại, nếu bạn xóa dòng thứ hai thì chương trình sẽ không in gì.

**Hiệu ứng:** Dòng chú thích bị xóa từng ký tự; kết quả hiện lại y hệt, có dấu "=" giữa hai kết quả trước và sau.

### Cảnh 9 · Ba lỗi hay gặp (07:20 – 08:30)

**Màn hình:** Ba thẻ:

| Triệu chứng | Cách xử lý |
|---|---|
| Không thấy mẫu Console | Kiểm tra đã cài .NET SDK; đóng mở lại Rider; tìm trong nhóm .NET / .NET Core |
| Ô Framework trống, không có net10.0 | Rider chưa thấy .NET SDK: cài .NET rồi khởi động lại Rider |
| Không thấy khung Explorer | Bấm Alt + 1; bấm mũi tên cạnh tên project để mở rộng |

**Lời thoại:**

> Ba lỗi hay gặp ở bài này. Thứ nhất, không thấy mẫu Console trong danh sách. Bạn kiểm tra lại đã cài .NET SDK chưa, sau đó đóng Rider mở lại. Mẫu Console đôi khi nằm trong nhóm có tên .NET hoặc .NET Core.
>
> Thứ hai, ô Framework trống hoặc không có net mười chấm không. Nghĩa là Rider chưa tìm thấy .NET SDK. Cài .NET SDK rồi khởi động lại Rider.
>
> Thứ ba, không thấy khung Explorer bên trái nên không tìm được Program chấm xi ét. Bạn bấm phím Alt cộng 1 để bật khung này, rồi bấm vào mũi tên nhỏ bên cạnh tên project để mở rộng.

**Hiệu ứng:** Mỗi thẻ lật ra khi giọng đọc tới; phím Alt + 1 hiện thành biểu tượng phím.

### Cảnh 10 · Làm mẫu trong Rider (08:30 – 11:30)

**Màn hình:** Mô phỏng Rider, 6 bước có nhãn "Bước N/6":

1. Màn hình chào: bấm New Solution.
2. Cột trái chọn mẫu Console (Console Application).
3. Ô Solution name gõ `HocCSharp`; ô Location để mặc định hoặc `D:\HocCSharp`; ô Framework chọn `net10.0`.
4. Bấm Create, chờ Rider tạo xong.
5. Khung Explorer bên trái: mở `HocCSharp`, bấm đúp `Program.cs`, thấy 2 dòng code.
6. Cố ý gõ sai tên thành `Hoc CSharp` (có dấu cách) ở bước 3 để thấy kết quả: Rider vẫn tạo nhưng tên thư mục khác; quay lại xóa dấu cách cho đúng tên `HocCSharp`.

**Lời thoại:**

> Bây giờ mình làm từng bước trong Rider, bạn làm theo trên máy của mình.
>
> Bước một: ở màn hình chào, bấm New Solution.
>
> Bước hai: cột bên trái là danh sách các mẫu. Bạn chọn Console, đôi khi ghi là Console Application.
>
> Bước ba: điền thông tin. Ô Solution name, gõ HocCSharp, viết liền, không dấu cách. Ô Location là chỗ lưu thư mục; bạn để mặc định, hoặc chọn một thư mục dễ nhớ như ổ D, thư mục HocCSharp. Ô Framework, chọn net mười chấm không.
>
> Bước bốn: bấm Create và chờ. Lần đầu tiên Rider có thể mất một đến hai phút để chuẩn bị.
>
> Bước năm: nhìn khung Explorer bên trái. Bấm mũi tên cạnh chữ HocCSharp để mở ra, rồi bấm đúp vào Program chấm xi ét. Khung giữa hiện ra hai dòng code mình vừa học.
>
> Bước sáu: một lỗi nhỏ người mới hay mắc là gõ tên có dấu cách, ví dụ "Hoc CSharp". Rider vẫn tạo được, nhưng tên thư mục sẽ khác với tên trong bài học, và sau này bạn dễ tìm nhầm. Vì vậy mình quay lại bước ba và gõ đúng HocCSharp viết liền. Tên project nên viết liền, không dấu, không dấu cách.

**Hiệu ứng:** Nhãn "Bước N/6" ở góc. Phóng to vào nút New Solution, danh sách mẫu, các ô nhập, nút Create, khung Explorer. Ở bước 6, dấu cách trong "Hoc CSharp" được tô đỏ rồi xóa đi. Con trỏ chuột có vòng tròn vàng mỗi lần nhấp.

### Cảnh 11 · Bài tập 0.3 (11:30 – 12:10)

**Màn hình:** Bài tập 0.3 "Tạo project HocCSharp", 3 ô đánh dấu:

- Đã tạo solution HocCSharp từ mẫu Console
- Đã mở được file Program.cs
- Biết dòng nào là chú thích, dòng nào là chỉ dẫn in chữ

Cuối cảnh: màn "Tạm dừng và tự làm", ghi "Cần xem lại: nút Bài giải của bài tập 0.3 trên dashboard".

**Lời thoại:**

> Bài tập hôm nay là bài tập 0.3 trên dashboard. Bạn tự tạo solution HocCSharp từ mẫu Console, mở được file Program chấm xi ét, và tự chỉ ra dòng nào là chú thích, dòng nào là chỉ dẫn in chữ. Xong bước nào thì đánh dấu bước đó.
>
> Bạn tạm dừng video và tự làm nhé. Nếu cần xem lại, bấm nút Bài giải ngay bên cạnh bài tập trên dashboard.

**Hiệu ứng:** Ba ô để trống. Cuối cảnh hiện nhãn "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết (12:10 – 12:45)

**Màn hình:** Thẻ tóm tắt:

- Project = thư mục chứa chương trình
- Code viết trong Program.cs
- Dòng bắt đầu bằng // là chú thích, máy bỏ qua

Bên dưới: "Bài sau: Chạy rồi thay đổi".

**Lời thoại:**

> Tóm lại, project là thư mục chứa chương trình, code nằm trong file Program chấm xi ét, và dòng bắt đầu bằng hai dấu gạch chéo là chú thích, máy bỏ qua. Hẹn gặp bạn ở bài sau: mình sẽ bấm chạy chương trình này, sửa nó, và chạy lại.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây cuối; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| Hello, World! | Hé lô, Guơn! |
| New Solution | Niu xô lu sần |
| Solution name | Xô lu sần nêm |
| Solution | Xô lu sần |
| Console Application | Con xôn áp li kê sần |
| Location | Lô kê sần |
| Framework | Frêm guốc |
| Create | Cri ết |
| Explorer | Ích xplo rơ |
| Project | Pro dếch |
| project | pro dếch |
| HocCSharp | Học Xi Sáp |
| Hoc CSharp | Học Xi Sáp |
| .NET Core | Đốt nét co |
| .NET SDK | Đốt nét ét đi kây |
| .NET | Đốt nét |
| Alt | An |

## Thông tin dựng video

- The one message: "Code viet trong Program.cs cua project HocCSharp; dong // la chu thich."
- Thư mục: `kich-ban/Level 00 - Bai hoc 3 - Tao project dau tien`
