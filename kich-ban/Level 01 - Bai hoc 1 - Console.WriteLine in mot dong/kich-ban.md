# Kịch bản video – Level 1 · Bài học 1: Console.WriteLine — in một dòng

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 1 · Console.WriteLine — in một dòng (mã `t1a`) |
| Người xem | Đã xong Level 0: chạy và sửa được Program.cs |
| Mục tiêu sau video | Tự viết chương trình in nhiều dòng theo yêu cầu; in dòng trống; biết C# phân biệt hoa thường và cần dấu ; |
| Thời lượng ước tính | khoảng 13 phút |
| Bài tập cuối video | Bài tập 1.1 "Xin chào C#" và 1.2 "Giới thiệu bản thân"; bài về nhà 1.5, 1.6 |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 1 · Bài 1", tiêu đề "Console.WriteLine — in một dòng". Mục tiêu:

- Tự viết chương trình in nhiều dòng
- In một dòng trống
- Tránh hai lỗi gõ phổ biến nhất

**Lời thoại:**

> Chào bạn, chào mừng đến Level 1. Ở Level 0, bạn mới chỉ sửa câu chữ có sẵn. Hôm nay bạn sẽ tự viết chương trình từ đầu: in nhiều dòng chữ theo ý mình, in một dòng trống, và biết cách tránh hai lỗi gõ mà gần như người mới nào cũng gặp.

**Hiệu ứng:** Logo mờ vào; ba mục tiêu hiện lần lượt.

### Cảnh 2 · Nhắc lại Level 0 (00:35 – 01:25)

**Màn hình:**

```csharp
Console.WriteLine("Xin chao, toi la Andrew!");
```

Các nhãn: Console (cửa sổ chữ) · WriteLine (viết một dòng) · "..." (chữ in ra) · ; (hết chỉ dẫn).

**Lời thoại:**

> Nhắc lại một chút. Đây là dòng code bạn đã sửa ở Level 0. Console là cửa sổ chữ. WriteLine nghĩa là viết ra một dòng. Phần trong dấu nháy kép được in y nguyên. Và dấu chấm phẩy đánh dấu hết một chỉ dẫn. Hôm nay mình dùng chính lệnh này, nhưng viết nhiều dòng liên tiếp.

**Hiệu ứng:** Bốn nhãn hiện lần lượt cạnh từng phần của dòng code.

### Cảnh 3 · Đặt vấn đề (01:25 – 02:05)

**Màn hình:** Một tấm thiệp mời cần in 4 dòng, dòng thứ 3 để trống:

```text
Mot
Hai

Ba
```

**Lời thoại:**

> Giả sử bạn cần in ra bốn dòng như thế này: "Một", "Hai", một dòng trống, rồi "Ba". Có hai câu hỏi. Thứ nhất, in nhiều dòng thì viết thế nào? Thứ hai, dòng trống ở giữa thì in bằng cách nào, khi nó không có chữ gì cả?

**Hiệu ứng:** Dòng trống được đánh dấu bằng khung nét đứt và dấu hỏi.

### Cảnh 4 · Mỗi lệnh WriteLine là một dòng (02:05 – 03:30)

**Màn hình:**

```csharp
Console.WriteLine("Mot");
Console.WriteLine("Hai");
Console.WriteLine();
Console.WriteLine("Ba");
```

Bảng ghi nhớ:

| Viết | Ý nghĩa |
|---|---|
| Console.WriteLine("abc"); | In abc rồi xuống dòng |
| Console.WriteLine(); | In một dòng trống |

**Lời thoại:**

> Câu trả lời cho câu hỏi thứ nhất: mỗi lệnh Console chấm WriteLine in chữ rồi xuống dòng. Muốn bốn dòng thì viết bốn lệnh, mỗi lệnh một dòng code.
>
> Câu trả lời cho câu hỏi thứ hai nằm ở dòng code thứ ba. Lệnh này vẫn là Console chấm WriteLine, nhưng trong cặp ngoặc tròn không có gì cả, không có cả dấu nháy kép. Khi đó máy không in chữ nào, chỉ xuống dòng. Kết quả là một dòng trống.
>
> Và vì máy làm lần lượt từ trên xuống, thứ tự các lệnh chính là thứ tự các dòng trên màn hình.

**Hiệu ứng:** Dòng code thứ 3 được phóng to, cặp ngoặc rỗng tô vàng có nhãn "không có chữ → dòng trống".

### Cảnh 5 · Đoán trước (03:30 – 04:10)

**Màn hình:** Bốn dòng code của cảnh 4, khung kết quả trống, đếm ngược 5 giây.

**Lời thoại:**

> Bạn thử đoán: chương trình bốn dòng này in ra mấy dòng trên màn hình, và dòng nào là dòng trống? Viết ra giấy trước nhé. [dừng 5 giây]

**Hiệu ứng:** Cây bút vàng nhấp nháy ở đầu khung kết quả.

### Cảnh 6 · Chạy từng dòng (04:10 – 05:30)

**Màn hình:** Kết quả hiện dần:

```text
Mot
Hai

Ba
```

**Lời thoại:**

> Mình chạy từng dòng nhé. Lệnh một in chữ "Một" rồi xuống dòng. Lệnh hai in chữ "Hai" rồi xuống dòng. Lệnh ba không có chữ, nên không in gì, chỉ xuống dòng, tạo ra một dòng trống. Lệnh bốn in chữ "Ba".
>
> Vậy trên màn hình có bốn dòng, dòng thứ ba là dòng trống. Bốn lệnh WriteLine cho ra đúng bốn dòng.

**Hiệu ứng:** Mỗi dòng code sáng lên đúng lúc dòng kết quả tương ứng xuất hiện; dòng trống có khung nét đứt.

### Cảnh 7 · Hoa thường và dấu chấm phẩy (05:30 – 06:50)

**Màn hình:** Ba dòng đặt cạnh nhau, dòng sai có dấu X đỏ:

```csharp
console.writeline("Mot");   // sai: chu thuong
Console.WriteLine("Mot")    // sai: thieu ;
Console.WriteLine("Mot");   // dung
```

**Lời thoại:**

> Có hai quy tắc cần nhớ ngay từ đầu.
>
> Quy tắc thứ nhất: C Sharp phân biệt chữ hoa và chữ thường. Console phải viết hoa chữ C, WriteLine phải viết hoa chữ W và chữ L. Nếu bạn gõ toàn chữ thường, máy coi đó là một từ khác hẳn mà nó không biết, nên sẽ báo lỗi.
>
> Quy tắc thứ hai: mỗi lệnh phải kết thúc bằng dấu chấm phẩy. Thiếu dấu chấm phẩy, máy không biết lệnh này kết thúc ở đâu, và chương trình không chạy.
>
> Riêng phần chữ trong dấu nháy kép thì bạn viết hoa hay thường tùy ý, vì máy chỉ in y nguyên.

**Hiệu ứng:** Chữ c, w, l thường ở dòng 1 được khoanh đỏ; vị trí thiếu dấu ; ở dòng 2 nhấp nháy đỏ; dòng 3 có dấu tích xanh.

### Cảnh 8 · Thử thay đổi (06:50 – 07:50)

**Màn hình:** Đổi chỗ hai dòng đầu:

```csharp
Console.WriteLine("Hai");
Console.WriteLine("Mot");
Console.WriteLine();
Console.WriteLine("Ba");
```

Kết quả hiện sau 3 giây.

**Lời thoại:**

> Giờ mình đổi chỗ dòng "Một" và dòng "Hai". Bạn đoán xem kết quả thay đổi thế nào? [dừng 3 giây] Bây giờ "Hai" được in trước, "Một" in sau, còn dòng trống và chữ "Ba" vẫn ở vị trí cũ. Thứ tự lệnh đổi thì thứ tự dòng đổi theo.

**Hiệu ứng:** Hai dòng code trượt đổi chỗ; kết quả cập nhật theo.

### Cảnh 9 · Ba lỗi hay gặp (07:50 – 08:50)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| Rider gạch đỏ chữ console | Viết hoa C trong Console, W và L trong WriteLine |
| Gạch đỏ ở cuối dòng | Thiếu dấu ; |
| Chữ in ra kèm dấu nháy, hoặc lỗi lạ | Dùng nháy kép " " chứ không phải nháy đơn ' ' |

**Lời thoại:**

> Ba lỗi hay gặp. Thứ nhất, Rider gạch đỏ chữ console: kiểm tra chữ hoa. Thứ hai, gạch đỏ ở cuối dòng: thường là thiếu dấu chấm phẩy. Thứ ba, dùng nhầm dấu nháy đơn thay cho nháy kép. Trong C Sharp, câu chữ phải nằm trong dấu nháy kép; dấu nháy đơn dành cho một ký tự duy nhất, mình sẽ học sau.

**Hiệu ứng:** Mỗi thẻ lật ra khi giọng đọc tới; thẻ đang nói có viền vàng.

### Cảnh 10 · Làm mẫu trong Rider (08:50 – 11:40)

**Màn hình:** Mô phỏng Rider, 6 bước "Bước N/6":

1. Mở HocCSharp, mở Program.cs, Ctrl + A rồi Delete để xóa code cũ.
2. Gõ `Console.` → danh sách gợi ý → gõ `WriteL` → chọn WriteLine, Enter; gõ `("Mot");`.
3. Enter xuống dòng, gõ tiếp `Console.WriteLine("Hai");` và `Console.WriteLine();`.
4. Gõ dòng cuối `Console.WriteLine("Ba");`, bấm Shift + F10: khung Run hiện 4 dòng.
5. Cố ý sửa `Console` thành `console` ở dòng 2: Rider gạch đỏ; rê chuột thấy thông báo không tìm thấy tên này.
6. Sửa lại chữ C hoa: gạch đỏ biến mất; chạy lại bình thường.

**Lời thoại:**

> Bây giờ mình viết chương trình này trong Rider từ đầu, bạn làm theo nhé.
>
> Bước một: mở project HocCSharp, mở Program chấm xi ét. Bấm Control cộng A để chọn toàn bộ code cũ, rồi bấm Delete để xóa. Khung code giờ trống trơn.
>
> Bước hai: gõ chữ Console rồi dấu chấm. Rider hiện danh sách gợi ý. Gõ thêm vài chữ W, r, i, t, e, L, danh sách lọc lại, bạn chọn WriteLine và bấm Enter. Gõ dấu ngoặc mở, Rider tự thêm ngoặc đóng. Gõ dấu nháy kép, Rider tự thêm nháy đóng. Gõ chữ Mot, bấm End để ra cuối dòng, gõ dấu chấm phẩy.
>
> Bước ba: bấm Enter để xuống dòng và viết lệnh in chữ Hai theo cách tương tự. Dòng tiếp theo, viết Console chấm WriteLine, cặp ngoặc rỗng, dấu chấm phẩy.
>
> Bước bốn: viết dòng in chữ Ba. Bấm Shift cộng F10. Khung Run hiện đúng bốn dòng, dòng thứ ba trống.
>
> Bước năm: mình cố ý sửa chữ C hoa trong Console ở dòng hai thành c thường. Rider lập tức gạch đỏ. Rê chuột vào, Rider báo không tìm thấy tên console, vì với máy, console viết thường là một từ lạ.
>
> Bước sáu: sửa lại thành C hoa, gạch đỏ biến mất. Chạy lại, mọi thứ bình thường.

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào danh sách gợi ý, cặp ngoặc rỗng, khung Run, đường gạch đỏ. Phím Ctrl + A, Delete, Enter, End, Shift + F10 hiện thành biểu tượng phím.

### Cảnh 11 · Bài tập 1.1 và 1.2 (11:40 – 12:30)

**Màn hình:** Hai đề bài:

- Bài tập 1.1 "Xin chào C#": in đúng một dòng `Hello, C#!`
- Bài tập 1.2 "Giới thiệu bản thân": in 3 dòng, mỗi thông tin một dòng:

```text
Andrew
Bien tap vien
Toi dang hoc C#
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải của từng bài tập trên dashboard".

**Lời thoại:**

> Giờ đến bài tập. Bài tập 1.1: in ra đúng một dòng "Hello, C Sharp!". Bài tập 1.2: in ra ba dòng, gồm tên của bạn, công việc của bạn, và câu "Tôi đang học C Sharp", mỗi thông tin nằm trên một dòng riêng.
>
> Video không giải hai bài này. Bạn tạm dừng, mở Rider và tự làm. Nếu cần xem lời giải, bấm nút Bài giải ngay bên cạnh từng bài tập trên dashboard.

**Hiệu ứng:** Hai đề bài hiện lần lượt, không có code lời giải. Cuối cảnh hiện nhãn "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết và bài về nhà (12:30 – 13:05)

**Màn hình:** Thẻ tóm tắt:

- Mỗi Console.WriteLine("...") là một dòng
- Console.WriteLine(); là một dòng trống
- Viết đúng hoa thường, nhớ dấu ;

Bên dưới: "Bài về nhà: 1.5 Bắt lỗi chính tả · 1.6 Sửa lỗi: chương trình không chạy".

**Lời thoại:**

> Tóm lại, mỗi lệnh Console chấm WriteLine in một dòng, cặp ngoặc rỗng cho một dòng trống, và nhớ viết đúng chữ hoa cùng dấu chấm phẩy. Làm xong bài tập 1.1 và 1.2, bạn mở tab Bài về nhà để làm bài 1.5 và 1.6. Phần này không có trợ giúp sẵn; nếu thật sự bí, nút Bài giải vẫn ở đó nhưng bài đó sẽ được tính 0 điểm. Hẹn gặp bạn ở bài sau: Write và WriteLine.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây cuối; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| HocCSharp | Học Xi Sáp |
| console | con xôn |
| writeline | rai lai |
| Hello, C# | Hé lô, Xi sáp |

## Thông tin dựng video

- The one message: "Moi Console.WriteLine la mot dong; viet dung hoa thuong va nho dau ;."
- Thư mục: `kich-ban/Level 01 - Bai hoc 1 - Console.WriteLine in mot dong`
