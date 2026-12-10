# Kịch bản video – Level 5 · Bài học 1: if / else và toán tử so sánh

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 5 · if / else và toán tử so sánh (mã `t5a`) |
| Người xem | Đã biết biến, toán tử, ReadLine, Parse, TryParse |
| Mục tiêu sau video | Viết if, else, else if; dùng 6 toán tử so sánh; phân biệt = và ==; kết hợp điều kiện bằng && || !; hiểu else if xét từ trên xuống |
| Thời lượng ước tính | khoảng 16 phút |
| Bài tập cuối video | Bài tập 5.1 "Chẵn hay lẻ"; bài về nhà 5.2 (nhiệm vụ bắt buộc), 5.3, 5.4, 5.7, 5.8 |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 5 · Bài 1", tiêu đề "if / else và toán tử so sánh". Mục tiêu:

- Cho chương trình tự quyết định
- So sánh hai giá trị
- Kết hợp nhiều điều kiện

**Lời thoại:**

> Chào bạn, chào mừng đến Level 5. Đến giờ, chương trình của bạn luôn chạy thẳng từ trên xuống, dòng nào cũng được làm. Hôm nay, chương trình sẽ biết tự quyết định: nếu điều này đúng thì làm việc này, ngược lại thì làm việc khác. Đây là bước biến chương trình từ máy in thành một thứ biết suy nghĩ.

**Hiệu ứng:** Logo mờ vào; một con đường thẳng tách thành hai nhánh rẽ.

### Cảnh 2 · Nhắc lại Level 4 (00:35 – 01:20)

**Màn hình:**

```csharp
bool ok = int.TryParse("abc", out int n);
Console.WriteLine(ok);   // False
```

**Lời thoại:**

> Ở Level 4, bạn đã gặp kiểu bool, chỉ có hai giá trị true là đúng và false là sai. TryParse trả về true nếu đổi được và false nếu không. Mình đã hứa là ở Level 5, chương trình sẽ dùng giá trị đúng sai này để tự chọn việc cần làm. Hôm nay mình giữ lời hứa đó.

**Hiệu ứng:** Giá trị False phát sáng; hai biển "true" và "false" hiện ra ở hai nhánh đường.

### Cảnh 3 · Đặt vấn đề (01:20 – 02:05)

**Màn hình:** Bảng xếp loại: ≥ 80 Giỏi · ≥ 65 Khá · còn lại Trung bình. Bong bóng: "Điểm 75 thì in gì? Code viết thế nào?"

**Lời thoại:**

> Giả sử bạn làm chương trình xếp loại: điểm từ 80 trở lên in "Giỏi", từ 65 trở lên in "Khá", còn lại in "Trung bình". Với điểm 75, chỉ được in đúng một chữ là "Khá". Nhưng mọi lệnh bạn biết đến giờ đều luôn được chạy. Làm sao để máy chỉ chạy một dòng in, tùy theo điểm?

**Hiệu ứng:** Điểm 75 di chuyển dọc bảng, dừng ở dòng "Khá".

### Cảnh 4 · Cấu trúc if / else (02:05 – 04:00)

**Màn hình:**

```csharp
int score = 75;
if (score >= 80)
{
    Console.WriteLine("Gioi");
}
else
{
    Console.WriteLine("Chua gioi");
}
```

Nhãn: `if` (nếu) · `( ... )` (điều kiện, ra true/false) · `{ }` (khối lệnh) · `else` (ngược lại).

**Lời thoại:**

> Mình bắt đầu với hai nhánh. Từ khóa if nghĩa là "nếu". Sau if là một điều kiện đặt trong ngoặc tròn, ở đây là score lớn hơn hoặc bằng 80. Điều kiện luôn cho ra một giá trị bool: đúng hoặc sai.
>
> Nếu điều kiện đúng, máy chạy các lệnh nằm trong cặp ngoặc nhọn ngay sau if. Cặp ngoặc nhọn gom nhiều lệnh thành một khối.
>
> Từ khóa else nghĩa là "ngược lại". Nếu điều kiện sai, máy bỏ qua khối của if và chạy khối của else.
>
> Quan trọng: chỉ một trong hai khối được chạy, không bao giờ cả hai. Và để ý: không có dấu chấm phẩy sau dòng if hay dòng else; dấu chấm phẩy chỉ nằm cuối các lệnh bên trong khối.

**Hiệu ứng:** Các phần được gắn nhãn lần lượt. Một mũi tên đi tới điều kiện, đèn hiện "false" (75 < 80), mũi tên nhảy qua khối if vào khối else; khối if mờ đi.

### Cảnh 5 · Sáu toán tử so sánh (04:00 – 05:20)

**Màn hình:**

| Toán tử | Nghĩa | Ví dụ (x = 5) |
|---|---|---|
| == | bằng | x == 5 → true |
| != | khác | x != 5 → false |
| > | lớn hơn | x > 3 → true |
| < | nhỏ hơn | x < 3 → false |
| >= | lớn hơn hoặc bằng | x >= 5 → true |
| <= | nhỏ hơn hoặc bằng | x <= 4 → false |

**Lời thoại:**

> Điều kiện thường được viết bằng các toán tử so sánh. Có sáu toán tử. Hai dấu bằng liền nhau là so sánh bằng. Dấu chấm than và dấu bằng là khác nhau. Lớn hơn, nhỏ hơn thì giống toán học. Lớn hơn hoặc bằng viết là dấu lớn hơn rồi dấu bằng; nhỏ hơn hoặc bằng cũng tương tự.
>
> Điểm hay nhầm nhất: một dấu bằng là gán, tức cất giá trị vào hộp. Hai dấu bằng mới là so sánh. Trong điều kiện của if, bạn luôn dùng hai dấu bằng.

**Hiệu ứng:** Bảng hiện từng dòng; ở dòng == có ô so sánh "=" (gán, hộp) và "==" (so sánh, cân thăng bằng).

### Cảnh 6 · else if và đoán trước (05:20 – 07:00)

**Màn hình:**

```csharp
int score = 75;
if (score >= 80)
{
    Console.WriteLine("Gioi");
}
else if (score >= 65)
{
    Console.WriteLine("Kha");
}
else
{
    Console.WriteLine("Trung binh");
}
```

Đếm ngược 5 giây, sau đó kết quả: `Kha`.

**Lời thoại:**

> Khi có nhiều hơn hai trường hợp, bạn dùng else if, nghĩa là "ngược lại, nếu". Bạn thử đoán: với score bằng 75, chương trình in ra chữ gì? [dừng 5 giây]
>
> Kết quả là "Khá". Máy xét các điều kiện từ trên xuống. Điều kiện đầu, 75 lớn hơn hoặc bằng 80, sai, nên bỏ qua. Điều kiện thứ hai, 75 lớn hơn hoặc bằng 65, đúng, nên in "Khá". Và ngay khi gặp nhánh đúng đầu tiên, máy dừng xét, bỏ qua toàn bộ phần còn lại, kể cả else. Nhánh else chỉ chạy khi tất cả điều kiện phía trên đều sai.

**Hiệu ứng:** Mũi tên đi qua từng điều kiện: điều kiện 1 đèn đỏ, điều kiện 2 đèn xanh, khối "Kha" sáng lên, phần còn lại mờ đi kèm nhãn "bỏ qua".

### Cảnh 7 · Kết hợp điều kiện: && || ! (07:00 – 08:40)

**Màn hình:**

| Toán tử | Nghĩa | Đúng khi |
|---|---|---|
| && | VÀ | cả hai vế đúng |
| \|\| | HOẶC | ít nhất một vế đúng |
| ! | PHỦ ĐỊNH | đảo đúng thành sai và ngược lại |

```csharp
if (age >= 18 && hasId) { ... }
if (day == "Sat" || day == "Sun") { ... }
```

**Lời thoại:**

> Đôi khi một điều kiện chưa đủ. Ví dụ: được vào cửa khi đủ 18 tuổi và có mang giấy tờ. Hai dấu và liền nhau nghĩa là VÀ: toàn bộ điều kiện chỉ đúng khi cả hai vế đều đúng. Thiếu một trong hai là không được vào.
>
> Hai dấu gạch đứng liền nhau nghĩa là HOẶC: chỉ cần một vế đúng là đủ. Ví dụ ngày là thứ Bảy hoặc Chủ nhật thì là cuối tuần. Dấu gạch đứng thường nằm ở phím phía trên phím Enter, bấm cùng phím Shift.
>
> Dấu chấm than đứng trước một điều kiện là phủ định: đúng thành sai, sai thành đúng.

**Hiệu ứng:** Hai công tắc nối tiếp minh họa VÀ (cả hai bật mới sáng đèn), hai công tắc song song minh họa HOẶC (một cái bật là sáng). Phím | trên bàn phím được tô vàng.

### Cảnh 8 · Thử thay đổi: thứ tự else if (08:40 – 09:50)

**Màn hình:** Đảo thứ tự hai điều kiện:

```csharp
if (score >= 65) Console.WriteLine("Kha");
else if (score >= 80) Console.WriteLine("Gioi");
else Console.WriteLine("Trung binh");
```

Với score = 95.

**Lời thoại:**

> Giờ mình đảo thứ tự, đặt điều kiện lớn hơn hoặc bằng 65 lên trước, và cho score bằng 95. Bạn đoán chương trình in gì? [dừng 3 giây] Nó in "Khá", dù 95 đáng lẽ là "Giỏi". Vì máy xét từ trên xuống: 95 lớn hơn hoặc bằng 65 đúng ngay từ đầu, nên in "Khá" và dừng, không bao giờ xét tới điều kiện "Giỏi". Quy tắc: với chuỗi else if, hãy đặt điều kiện hẹp nhất, khắt khe nhất lên trước.
>
> Bạn cũng thấy ở đây cách viết gọn: khi khối chỉ có một lệnh, có thể bỏ cặp ngoặc nhọn. Nhưng khi mới học, mình khuyên bạn luôn viết ngoặc nhọn cho rõ ràng.

**Hiệu ứng:** Hai điều kiện trượt đổi chỗ; số 95 đi xuống, dừng ngay ở điều kiện đầu, nhãn "Kha" có dấu X đỏ.

### Cảnh 9 · Ba lỗi hay gặp (09:50 – 11:00)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| Gạch đỏ trong if (x = 5) | Dùng == để so sánh |
| Khối if luôn chạy dù điều kiện sai | Thừa dấu ; ngay sau if ( ... ) |
| Kết quả xếp loại sai | Thứ tự else if: điều kiện hẹp lên trước |

**Lời thoại:**

> Ba lỗi hay gặp. Thứ nhất, viết if, ngoặc, x bằng 5 với một dấu bằng: Rider gạch đỏ, vì đó là lệnh gán chứ không phải so sánh. Thứ hai, khối if luôn chạy dù điều kiện sai: thường do có dấu chấm phẩy ngay sau ngoặc tròn của if. Dấu chấm phẩy đó tạo ra một lệnh rỗng, và khối ngoặc nhọn phía sau trở thành khối độc lập luôn chạy. Thứ ba, kết quả xếp loại sai: kiểm tra lại thứ tự các nhánh else if.

**Hiệu ứng:** Mỗi thẻ lật ra; ở thẻ 2, dấu ; sau if được khoanh đỏ.

### Cảnh 10 · Làm mẫu trong Rider (11:00 – 14:00)

**Màn hình:** Mô phỏng Rider, 6 bước "Bước N/6":

1. Mở Program.cs, Ctrl + A, Delete.
2. Gõ `Console.Write("Nhap diem: ");` và `int score = int.Parse(Console.ReadLine());`.
3. Gõ `if` — Rider gợi ý mẫu if; gõ `(score >= 80)`, Enter, Rider tự thêm cặp `{ }`; gõ lệnh in "Gioi".
4. Thêm `else if (score >= 65) { ... "Kha" }` và `else { ... "Trung binh" }`.
5. Cố ý viết `if (score = 80)`: gạch đỏ; rê chuột thấy không chuyển int sang bool. Sửa thành `>=`.
6. Chạy 3 lần, gõ 90, 75, 40: lần lượt Gioi, Kha, Trung binh.

**Lời thoại:**

> Bây giờ mình làm trong Rider.
>
> Bước một: mở Program chấm xi ét, Control cộng A rồi Delete.
>
> Bước hai: hỏi "Nhập điểm", và đọc điểm bằng int chấm Parse của Console chấm ReadLine.
>
> Bước ba: gõ chữ if. Rider có thể gợi ý sẵn một mẫu if; bạn gõ tiếp ngoặc tròn, điều kiện score lớn hơn hoặc bằng 80, đóng ngoặc, bấm Enter. Gõ dấu ngoặc nhọn mở, Rider tự thêm ngoặc nhọn đóng và canh lề cho bạn. Bên trong, viết lệnh in "Giỏi".
>
> Bước bốn: sau ngoặc nhọn đóng, viết else if, điều kiện score lớn hơn hoặc bằng 65, khối in "Khá". Rồi else, khối in "Trung bình". Để ý Rider canh lề các lệnh bên trong khối thụt vào, giúp bạn nhìn rõ lệnh nào thuộc nhánh nào.
>
> Bước năm: mình cố ý sửa điều kiện đầu thành score bằng 80, một dấu bằng. Rider gạch đỏ, báo không thể chuyển int sang bool: vì score bằng 80 là phép gán, kết quả là số, không phải đúng sai. Mình sửa lại cho đúng.
>
> Bước sáu: chạy ba lần. Gõ 90, in "Giỏi". Gõ 75, in "Khá". Gõ 40, in "Trung bình". Mỗi lần chỉ đúng một dòng được in.

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào gợi ý mẫu if, cặp ngoặc nhọn tự thêm, phần canh lề (vệt sáng dọc theo lề), đường gạch đỏ, và ba lần chạy đặt cạnh nhau. Phím tắt hiện thành biểu tượng phím.

### Cảnh 11 · Bài tập 5.1 (14:00 – 14:45)

**Màn hình:** Đề bài tập 5.1 "Chẵn hay lẻ": nhập một số nguyên, in `<n> la so chan` hoặc `<n> la so le`. Dòng có sẵn:

```csharp
Console.Write("Nhap n: ");
int n = int.Parse(Console.ReadLine());
```

Kết quả mẫu:

```text
Nhap n: 7
7 la so le
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải của bài tập 5.1 trên dashboard".

**Lời thoại:**

> Giờ đến bài tập 5.1. Dashboard cho sẵn hai dòng đọc số n. Bạn viết tiếp để in ra "n là số chẵn" hoặc "n là số lẻ", tùy số người dùng nhập.
>
> Video không giải bài này. Bạn tạm dừng và tự làm. Cần xem lời giải thì bấm nút Bài giải bên cạnh bài tập trên dashboard.

**Hiệu ứng:** Đề bài giữ yên. Cuối cảnh hiện "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết (14:45 – 15:30)

**Màn hình:** Thẻ tóm tắt:

- if (dieu kien) { } else if (...) { } else { }
- == != > < >= <= · = là gán, == là so sánh
- && VÀ · || HOẶC · ! PHỦ ĐỊNH
- else if xét từ trên xuống, dừng ở nhánh đúng đầu tiên

Bên dưới: "Bài về nhà: 5.2 Xếp loại học lực (nhiệm vụ bắt buộc) · 5.3 Năm nhuận · 5.4 Số lớn nhất trong 3 số · 5.7 Thứ tự else if · 5.8 Nhập an toàn".

**Lời thoại:**

> Tóm lại, if, else if và else giúp chương trình chọn một nhánh để chạy. Điều kiện dùng sáu toán tử so sánh, và nhớ hai dấu bằng mới là so sánh. Muốn kết hợp điều kiện thì dùng VÀ, HOẶC, PHỦ ĐỊNH. Các nhánh được xét từ trên xuống và dừng ở nhánh đúng đầu tiên. Bài về nhà của bài này khá nhiều: 5.2, 5.3, 5.4, 5.7 và 5.8, trong đó 5.2 là nhiệm vụ bắt buộc. Hẹn gặp bạn ở bài sau: switch và toán tử ba ngôi.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| if | íp |
| else if | eo íp |
| else | eo |
| score | x co |
| bool | bun |
| true | tru |
| false | phôn |
| False | Phôn |
| int.Parse | in chấm Pác |
| TryParse | Trai pác |
| hasId | hét ai đi |
| age | ết |
| Sat | Xát |
| Sun | Xân |
| int | in |

## Thông tin dựng video

- The one message: "if/else if/else chon mot nhanh; == la so sanh; xet tu tren xuong."
- Thư mục: `kich-ban/Level 05 - Bai hoc 1 - if else va toan tu so sanh`
