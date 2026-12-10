# Kịch bản video – Level 0 · Bài học 4: Chạy rồi thay đổi

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 0 · Chạy rồi thay đổi (mã `s0d`) |
| Người xem | Đã tạo project HocCSharp, mở được Program.cs |
| Mục tiêu sau video | Bấm chạy chương trình; sửa chữ trong nháy kép; chạy lại và thấy kết quả đổi đúng chỗ đã sửa; nắm quy trình sửa → chạy → so kết quả |
| Thời lượng ước tính | khoảng 13 phút |
| Bài tập cuối video | Bài tập 0.4 "Dòng nào đã thay đổi?" (trắc nghiệm) |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 0 · Bài 4", tiêu đề "Chạy rồi thay đổi". Mục tiêu:

- Chạy chương trình lần đầu
- Sửa một dòng, chạy lại
- Quy trình: sửa → chạy → so kết quả

**Lời thoại:**

> Chào bạn. Bạn đã có project HocCSharp và file Program chấm xi ét. Hôm nay là khoảnh khắc thú vị: bạn sẽ chạy chương trình lần đầu tiên, rồi tự sửa để máy in ra lời chào của chính bạn. Và mình sẽ học một quy trình mà bạn dùng suốt cả khóa: sửa, chạy, rồi so kết quả.

**Hiệu ứng:** Logo mờ vào; ba mục tiêu hiện lần lượt; mục 3 có ba ô nối bằng mũi tên tạo thành vòng tròn.

### Cảnh 2 · Nhắc lại bài trước (00:35 – 01:20)

**Màn hình:**

```csharp
// See https://aka.ms/new-console-template for more information
Console.WriteLine("Hello, World!");
```

**Lời thoại:**

> Ở bài trước, Rider đã tạo sẵn hai dòng này. Dòng đầu là chú thích, máy bỏ qua. Dòng thứ hai là lệnh in chữ "Hello, World!". Nhưng đến giờ mình mới chỉ nhìn code, chưa thật sự chạy nó. Hôm nay mình sẽ chạy.

**Hiệu ứng:** Dòng 1 mờ, dòng 2 sáng lên.

### Cảnh 3 · Đặt vấn đề (01:20 – 02:00)

**Màn hình:** Bong bóng: "Mình muốn máy chào bằng tên của mình. Sửa ở đâu?"

**Lời thoại:**

> Câu "Hello, World!" là câu mặc định mà ai cũng có. Nhưng bạn muốn máy chào bằng tiếng Việt, và giới thiệu tên của bạn. Vậy phải sửa chỗ nào trong dòng code? Sửa chữ Console, sửa chữ WriteLine, hay sửa phần nào khác? Và sửa xong làm sao biết là đúng?

**Hiệu ứng:** Ba mũi tên dấu hỏi chỉ vào Console, WriteLine và phần trong nháy kép.

### Cảnh 4 · Chạy và quy trình ba bước (02:00 – 03:30)

**Màn hình:** Vòng tròn 3 ô: "Sửa code" → "Chạy" → "So kết quả" → quay lại "Sửa code". Bên cạnh: nút tam giác xanh và phím tắt Shift + F10.

**Lời thoại:**

> Trước hết là cách chạy. Trong Rider, bạn bấm nút tam giác xanh ở góc trên bên phải, hoặc phím tắt Shift cộng F10. Khi đó Rider nhờ .NET dịch code của bạn rồi chạy, và kết quả hiện trong khung Run ở dưới cùng.
>
> Còn quy trình làm việc của người lập trình gồm ba bước lặp đi lặp lại. Một: sửa code. Hai: chạy. Ba: so kết quả trên màn hình với kết quả bạn mong muốn. Nếu chưa giống, quay lại bước một. Ngay cả lập trình viên lâu năm cũng làm việc theo đúng vòng này, mỗi ngày hàng trăm lần.

**Hiệu ứng:** Vòng tròn 3 ô quay một vòng; mỗi ô sáng lên khi giọng đọc tới. Nút Run nhấp nháy.

### Cảnh 5 · Đoán trước (03:30 – 04:10)

**Màn hình:** Câu hỏi: "Muốn máy in Xin chao, toi la Andrew! thì sửa phần nào?" Ba lựa chọn: Console · WriteLine · phần trong dấu nháy kép. Đếm ngược 5 giây.

**Lời thoại:**

> Bạn thử đoán: muốn máy in ra câu "Xin chào, tôi là Andrew", thì sửa phần nào của dòng code? Chữ Console, chữ WriteLine, hay phần chữ nằm trong dấu nháy kép? [dừng 5 giây]

**Hiệu ứng:** Ba lựa chọn hiện thành ba thẻ, chưa đánh dấu đáp án.

### Cảnh 6 · Sửa đúng chỗ (04:10 – 05:40)

**Màn hình:**

```csharp
// Truoc khi sua
Console.WriteLine("Hello, World!");
// Sau khi sua
Console.WriteLine("Xin chao, toi la Andrew!");
```

Kết quả: `Xin chao, toi la Andrew!`

**Lời thoại:**

> Đáp án là phần chữ nằm trong dấu nháy kép. Console và WriteLine là tên lệnh, giữ nguyên. Dấu ngoặc, dấu nháy kép và dấu chấm phẩy cũng giữ nguyên. Bạn chỉ thay phần chữ ở giữa hai dấu nháy.
>
> Hãy nhìn kỹ hai dòng trước và sau khi sửa: chỉ có đoạn giữa hai dấu nháy kép là khác nhau, mọi thứ khác giống hệt. Chạy lại, khung Run hiện đúng câu mới: "Xin chào, tôi là Andrew!".
>
> Nhớ là trong code, mình viết không dấu. Và bạn thay chữ Andrew bằng tên của bạn nhé.

**Hiệu ứng:** Hai dòng đặt chồng lên nhau, phần khác nhau tô vàng, phần giống nhau mờ đi. Mũi tên nối phần vàng với khung kết quả.

### Cảnh 7 · Lưu file (05:40 – 06:30)

**Màn hình:** Thanh tiêu đề Rider; biểu tượng phím Ctrl + S.

**Lời thoại:**

> Một câu hỏi người mới hay thắc mắc: sửa xong có cần lưu file không? Rider tự lưu khi bạn bấm chạy, nên thường bạn không cần làm gì thêm. Nhưng nếu muốn chắc chắn, bạn bấm Control cộng S để lưu. Đây cũng là thói quen tốt khi dùng mọi phần mềm khác.

**Hiệu ứng:** Biểu tượng phím Ctrl + S nảy lên; một dấu tích nhỏ "Đã lưu" hiện ở thanh tiêu đề.

### Cảnh 8 · Thử thay đổi (06:30 – 07:30)

**Màn hình:** Sửa thêm một lần:

```csharp
Console.WriteLine("Hom nay toi chay chuong trinh dau tien");
```

Kết quả hiện sau 3 giây.

**Lời thoại:**

> Giờ mình đổi thêm một lần, thành câu "Hôm nay tôi chạy chương trình đầu tiên". Trước khi bấm chạy, bạn đoán xem khung Run sẽ hiện gì? [dừng 3 giây] Đúng như bạn nghĩ: máy in y nguyên câu trong dấu nháy kép. Bạn có thể đổi bao nhiêu lần tùy thích; mỗi lần đổi, hãy đoán trước rồi mới chạy để kiểm tra.

**Hiệu ứng:** Chữ cũ bị xóa, chữ mới được gõ từng ký tự; kết quả hiện ra sau khi bấm Run.

### Cảnh 9 · Hai lỗi hay gặp (07:30 – 08:40)

**Màn hình:** Hai thẻ:

| Triệu chứng | Cách xử lý |
|---|---|
| Chạy xong vẫn thấy chữ cũ | Kiểm tra đang sửa đúng Program.cs của project đang chạy; bấm Ctrl + S rồi Run lại |
| Code bị gạch đỏ, không chạy | Đối chiếu: đủ cặp nháy kép, đủ cặp ngoặc, có dấu ; cuối, chữ C của Console viết hoa |

**Lời thoại:**

> Hai lỗi hay gặp nhất ở bài này. Thứ nhất, chạy xong vẫn thấy chữ cũ. Thường là bạn đang sửa nhầm file, hoặc đang mở một project khác. Hãy nhìn tên project ở góc trên của Rider, bấm Control cộng S cho chắc rồi chạy lại.
>
> Thứ hai, code bị gạch chân đỏ và không chạy được. Gần như luôn là thiếu một dấu nào đó. Bạn đối chiếu từng ký tự: đủ cặp dấu nháy kép, đủ cặp dấu ngoặc, có dấu chấm phẩy ở cuối, và chữ C trong Console viết hoa. C Sharp phân biệt chữ hoa và chữ thường.

**Hiệu ứng:** Mỗi thẻ lật ra khi giọng đọc tới; các ký hiệu " " ( ) ; và chữ C được khoanh vàng lần lượt.

### Cảnh 10 · Làm mẫu trong Rider (08:40 – 11:30)

**Màn hình:** Mô phỏng Rider, 6 bước có nhãn "Bước N/6":

1. Mở project HocCSharp, mở Program.cs.
2. Bấm nút tam giác xanh: khung Run hiện `Hello, World!`.
3. Bấm đúp vào chữ Hello để chọn, sửa phần trong nháy kép thành `Xin chao, toi la Andrew!`.
4. Bấm Ctrl + S, rồi Shift + F10: khung Run hiện câu mới.
5. Cố ý xóa dấu nháy kép đóng: chữ chuyển màu lạ, Rider gạch đỏ; rê chuột thấy thông báo lỗi.
6. Gõ lại dấu nháy kép: gạch đỏ biến mất; chạy lại bình thường.

**Lời thoại:**

> Bây giờ mình làm lại trong Rider, bạn làm theo nhé.
>
> Bước một: mở project HocCSharp và mở file Program chấm xi ét.
>
> Bước hai: bấm nút tam giác xanh. Khung Run hiện ra ở dưới, có dòng "Hello, World!". Đây là lần đầu tiên chương trình của bạn chạy.
>
> Bước ba: đặt con trỏ vào giữa hai dấu nháy kép, xóa chữ "Hello, World!", gõ "Xin chao, toi la" và tên của bạn, kèm dấu chấm than. Cẩn thận đừng xóa mất dấu nháy kép.
>
> Bước bốn: bấm Control cộng S để lưu, rồi Shift cộng F10 để chạy. Khung Run hiện câu mới của bạn.
>
> Bước năm: mình thử cố ý xóa dấu nháy kép đóng ở cuối câu. Ngay lập tức phần chữ đổi màu khác và Rider gạch đỏ, vì máy không biết câu chữ kết thúc ở đâu. Rê chuột vào chỗ gạch đỏ để đọc thông báo lỗi.
>
> Bước sáu: gõ lại dấu nháy kép, gạch đỏ biến mất. Chạy lại, mọi thứ bình thường. Bạn vừa đi trọn một vòng sửa, chạy, so kết quả.

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào nút Run, phần chữ trong nháy kép, khung Run, đường gạch đỏ. Phím tắt Ctrl + S và Shift + F10 hiện thành biểu tượng phím. Con trỏ chuột có vòng tròn vàng khi nhấp.

### Cảnh 11 · Bài tập 0.4 (11:30 – 12:10)

**Màn hình:** Đề bài tập 0.4:

"Bạn sửa chương trình từ bản trên thành bản dưới rồi chạy lại. Phần nào trong code quyết định chữ mới xuất hiện trên màn hình?"

```csharp
// Truoc khi sua
Console.WriteLine("Hello, World!");
// Sau khi sua
Console.WriteLine("Xin chao, toi la Andrew!");
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải của bài tập 0.4 trên dashboard".

**Lời thoại:**

> Bài tập hôm nay là bài tập 0.4 trên dashboard. Đề bài cho bạn hai phiên bản trước và sau khi sửa, và hỏi: phần nào trong code quyết định chữ mới xuất hiện trên màn hình? Bạn chọn một trong bốn đáp án.
>
> Video không giải bài này. Bạn tạm dừng và tự chọn nhé. Nếu cần xem lời giải, bấm nút Bài giải ngay bên cạnh bài tập trên dashboard.

**Hiệu ứng:** Đề bài giữ yên, không đánh dấu đáp án. Cuối cảnh hiện nhãn "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết (12:10 – 12:45)

**Màn hình:** Thẻ tóm tắt:

- Chạy: nút tam giác xanh hoặc Shift + F10
- Muốn đổi chữ in ra: sửa phần trong nháy kép
- Quy trình: sửa → chạy → so kết quả

Bên dưới: "Bài sau: Đóng và tự mở lại project".

**Lời thoại:**

> Tóm lại, bạn chạy chương trình bằng nút tam giác xanh hoặc Shift cộng F10. Muốn đổi chữ in ra thì sửa phần nằm trong dấu nháy kép. Và hãy luôn làm theo vòng sửa, chạy, so kết quả. Hẹn gặp bạn ở bài sau: mình sẽ đóng project và tự mở lại, để lần sau bạn tự tìm được chương trình của mình.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây cuối; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| Hello, World! | Hé lô, Guơn! |
| Hello | Hé lô |
| HocCSharp | Học Xi Sáp |
| .NET | Đốt nét |
| Andrew | En đru |
| Ctrl + S | Con trôn cộng ét |

## Thông tin dựng video

- The one message: "Sua phan trong nhay kep -> chay -> so ket qua."
- Thư mục: `kich-ban/Level 00 - Bai hoc 4 - Chay roi thay doi`
