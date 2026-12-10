# Kịch bản video – Level 6 · Bài học 1: for và while

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 6 · for và while (mã `t6a`) |
| Người xem | Đã biết biến, toán tử, if / else |
| Mục tiêu sau video | Viết vòng lặp for (khởi tạo; điều kiện; bước nhảy); viết while và do-while; dùng mẫu cộng dồn; kẻ bảng theo dõi biến qua từng lượt lặp |
| Thời lượng ước tính | khoảng 16 phút |
| Bài tập cuối video | Bài tập 6.1 "Đếm từ 1 đến 10", 6.2 "Tổng 1 đến n"; bài về nhà 6.3, 6.4, 6.5, 6.9, 6.10 (nhiệm vụ bắt buộc), 6.11 (dự án mốc 2) |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 6 · Bài 1", tiêu đề "for và while". Mục tiêu:

- Lặp lại một việc nhiều lần
- Chọn for hay while
- Cộng dồn qua vòng lặp

**Lời thoại:**

> Chào bạn, chào mừng đến Level 6. Máy tính giỏi nhất ở một việc: làm đi làm lại cùng một thao tác hàng nghìn lần mà không mệt, không sai. Hôm nay bạn học cách bảo máy lặp lại, bằng hai cấu trúc quan trọng: vòng lặp for và vòng lặp while.

**Hiệu ứng:** Logo mờ vào; một mũi tên vòng tròn quay quanh tiêu đề.

### Cảnh 2 · Nhắc lại Level 5 (00:35 – 01:15)

**Màn hình:**

```csharp
if (n % 2 == 0) Console.WriteLine("Chan");
else Console.WriteLine("Le");
```

**Lời thoại:**

> Ở Level 5, bạn đã cho chương trình tự quyết định bằng điều kiện đúng sai. Vòng lặp cũng dùng điều kiện đúng sai, nhưng theo cách khác: còn đúng thì làm tiếp, sai rồi thì dừng. Hãy xem vì sao mình cần nó.

**Hiệu ứng:** Điều kiện `n % 2 == 0` sáng lên, nhãn "điều kiện đúng/sai".

### Cảnh 3 · Đặt vấn đề (01:15 – 02:00)

**Màn hình:**

```csharp
Console.WriteLine("Lan 1");
Console.WriteLine("Lan 2");
Console.WriteLine("Lan 3");
// ... den Lan 100?
```

**Lời thoại:**

> Giả sử bạn cần in từ "Lần 1" tới "Lần 100". Với những gì đã học, bạn phải viết một trăm dòng gần như giống hệt nhau. Còn nếu cần tính tổng các số từ 1 tới một triệu thì sao? Rõ ràng phải có cách nói với máy: "làm việc này một trăm lần", chỉ bằng vài dòng code.

**Hiệu ứng:** Các dòng code nhân lên liên tục, cuộn dài ra khỏi màn hình; bộ đếm góc màn hình tăng tới 100.

### Cảnh 4 · Vòng lặp for (02:00 – 04:00)

**Màn hình:**

```csharp
for (int i = 1; i <= 5; i++)
{
    Console.WriteLine($"Lan {i}");
}
```

Ba phần trong ngoặc tô ba màu: `int i = 1` (khởi tạo) · `i <= 5` (điều kiện) · `i++` (bước nhảy).

**Lời thoại:**

> Khi biết trước số lần lặp, mình dùng vòng lặp for. Trong ngoặc tròn sau chữ for có ba phần, cách nhau bằng dấu chấm phẩy.
>
> Phần một là khởi tạo: int i bằng 1. Mình tạo một biến đếm tên i, bắt đầu từ 1. Phần này chỉ chạy một lần, lúc bắt đầu.
>
> Phần hai là điều kiện: i nhỏ hơn hoặc bằng 5. Trước mỗi lượt, máy kiểm tra điều kiện. Còn đúng thì chạy khối lệnh trong ngoặc nhọn, sai thì dừng hẳn vòng lặp.
>
> Phần ba là bước nhảy: i cộng cộng. Sau mỗi lượt, i tăng thêm 1.
>
> Vậy thứ tự là: khởi tạo, kiểm tra điều kiện, chạy khối lệnh, bước nhảy, rồi lại kiểm tra điều kiện, và cứ thế. Mỗi lần chạy khối lệnh gọi là một lượt lặp.

**Hiệu ứng:** Ba phần sáng lên lần lượt. Sau đó một sơ đồ vòng tròn: "khởi tạo" (chỉ 1 lần) → "điều kiện?" → "khối lệnh" → "bước nhảy" → quay về "điều kiện?"; nhánh "sai" thoát ra ngoài.

### Cảnh 5 · Đoán trước (04:00 – 04:40)

**Màn hình:** Cùng vòng for, khung kết quả trống. Đếm ngược 5 giây.

**Lời thoại:**

> Bạn thử đoán: vòng lặp này in ra mấy dòng, và dòng cuối cùng là gì? Để ý dấu nhỏ hơn hoặc bằng trong điều kiện. [dừng 5 giây]

**Hiệu ứng:** Dấu `<=` nhấp nháy.

### Cảnh 6 · Chạy từng lượt bằng bảng (04:40 – 06:30)

**Màn hình:** Kết quả:

```text
Lan 1
Lan 2
Lan 3
Lan 4
Lan 5
```

Bảng theo dõi:

| Lượt | i | i <= 5? | In ra |
|---|---|---|---|
| 1 | 1 | đúng | Lan 1 |
| 2 | 2 | đúng | Lan 2 |
| … | … | … | … |
| 5 | 5 | đúng | Lan 5 |
| — | 6 | sai | dừng |

**Lời thoại:**

> In ra năm dòng, từ "Lần 1" tới "Lần 5". Mình kẻ bảng để thấy rõ.
>
> Ban đầu i bằng 1. Kiểm tra 1 nhỏ hơn hoặc bằng 5, đúng, in "Lần 1", rồi i tăng lên 2. Kiểm tra 2 nhỏ hơn hoặc bằng 5, đúng, in "Lần 2", i lên 3. Cứ thế đến lượt thứ năm, i bằng 5, vẫn đúng vì 5 nhỏ hơn hoặc bằng 5, in "Lần 5", i lên 6.
>
> Giờ kiểm tra 6 nhỏ hơn hoặc bằng 5: sai. Vòng lặp dừng. Để ý: i đã tăng lên 6 nhưng dòng "Lần 6" không được in.
>
> Kẻ bảng như thế này là cách tốt nhất để hiểu và tìm lỗi vòng lặp. Bạn sẽ dùng nó trong bài về nhà 6.10.

**Hiệu ứng:** Bảng điền từng dòng đồng bộ với kết quả; hộp i đổi giá trị; ở dòng i = 6, ô "sai" đỏ và mũi tên thoát khỏi vòng.

### Cảnh 7 · Mẫu cộng dồn (06:30 – 07:50)

**Màn hình:**

```csharp
int sum = 0;
for (int i = 1; i <= 100; i++)
{
    sum += i;
}
Console.WriteLine(sum);   // 5050
```

**Lời thoại:**

> Một mẫu bạn sẽ dùng rất nhiều là cộng dồn. Trước vòng lặp, tạo biến sum bằng 0, như một cái giỏ rỗng. Trong mỗi lượt, cộng i vào giỏ: sum cộng bằng i.
>
> Lượt một, sum thành 1. Lượt hai, cộng thêm 2, thành 3. Lượt ba, cộng 3, thành 6. Cứ thế đến i bằng 100. Sau vòng lặp, sum là tổng từ 1 tới 100, bằng 5050.
>
> Chú ý vị trí: sum phải được tạo trước vòng lặp. Nếu đặt nó bên trong, mỗi lượt nó lại bị đặt về 0, và giỏ không bao giờ đầy.

**Hiệu ứng:** Cái giỏ "sum" nhận lần lượt các số 1, 2, 3…; số trên giỏ tăng 1, 3, 6, 10… rồi tua nhanh tới 5050.

### Cảnh 8 · while và do-while (07:50 – 09:40)

**Màn hình:**

```csharp
int n = 1234, count = 0;
while (n > 0)
{
    n /= 10;
    count++;
}
Console.WriteLine(count);   // 4
```

```csharp
int x;
do
{
    Console.Write("Nhap so duong: ");
    x = int.Parse(Console.ReadLine());
} while (x <= 0);
```

**Lời thoại:**

> Khi không biết trước phải lặp bao nhiêu lần, chỉ biết "lặp cho tới khi xong", mình dùng while. while nghĩa là "trong khi": trong khi điều kiện còn đúng thì còn lặp.
>
> Ví dụ đếm chữ số của 1234. Trong khi n còn lớn hơn 0, mình bỏ chữ số cuối bằng n chia bằng 10, và đếm thêm một. 1234 thành 123, rồi 12, rồi 1, rồi 0. Lặp bốn lần, count bằng 4. Bạn thử đoán: với n bằng 50000 thì count bằng mấy? [dừng 3 giây] Bằng 5, vì có năm chữ số.
>
> Biến thể thứ hai là do-while: làm trước, kiểm tra sau. Khối lệnh luôn chạy ít nhất một lần, rồi mới kiểm tra điều kiện ở cuối. Rất hợp cho việc hỏi người dùng: hỏi một lần, nếu nhập số không dương thì hỏi lại. Nhớ dấu chấm phẩy sau dòng while ở cuối do-while.

**Hiệu ứng:** Ví dụ while: số 1234 mất dần chữ số cuối, bộ đếm count tăng. Ví dụ do-while: mũi tên chạy khối lệnh trước rồi mới tới điều kiện ở đáy; nhập -3 thì quay lại hỏi, nhập 5 thì thoát.

### Cảnh 9 · Ba lỗi hay gặp (09:40 – 10:50)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| Thiếu lượt cuối | Dùng < thay vì <= trong điều kiện |
| Chương trình chạy mãi không dừng | Biến trong điều kiện không bao giờ đổi (quên i++ hoặc n /= 10) |
| Tổng luôn sai hoặc bằng số cuối | Biến sum đặt bên trong vòng lặp |

**Lời thoại:**

> Ba lỗi hay gặp. Thứ nhất, thiếu mất lượt cuối: thường do viết nhỏ hơn thay vì nhỏ hơn hoặc bằng. Kẻ bảng theo dõi sẽ thấy ngay. Thứ hai, chương trình chạy mãi không dừng, gọi là vòng lặp vô hạn: biến trong điều kiện không bao giờ thay đổi, ví dụ quên i cộng cộng. Khi gặp, bạn bấm nút vuông đỏ trong khung Run để dừng. Thứ ba, tổng sai: biến sum bị đặt bên trong vòng lặp nên bị đặt lại về 0 mỗi lượt.

**Hiệu ứng:** Mỗi thẻ lật ra; ở thẻ 2, nút vuông đỏ Stop trong khung Run được khoanh vàng.

### Cảnh 10 · Làm mẫu trong Rider (10:50 – 13:50)

**Màn hình:** Mô phỏng Rider, 6 bước "Bước N/6":

1. Mở Program.cs, Ctrl + A, Delete.
2. Gõ `for` — Rider gợi ý mẫu for; gõ `(int i = 1; i <= 5; i++)` và khối in `$"Lan {i}"`. Chạy: 5 dòng.
3. Xóa vòng cũ. Gõ `int sum = 0;` và `for (int i = 1; i <= 100; i++) { sum += i; }`, in sum: 5050.
4. Cố ý chuyển `int sum = 0;` vào trong vòng lặp: Rider gạch đỏ ở lệnh in sum phía dưới (sum không tồn tại ngoài vòng). Đưa lại ra ngoài.
5. Viết `int n = 1234, count = 0; while (n > 0) { n /= 10; count++; }`, in count: 4.
6. Cố ý xóa `n /= 10;` rồi chạy: khung Run không dừng; bấm nút vuông đỏ Stop. Gõ lại dòng đã xóa, chạy lại: 4.

**Lời thoại:**

> Bây giờ mình làm trong Rider.
>
> Bước một: mở Program chấm xi ét, Control cộng A rồi Delete.
>
> Bước hai: gõ chữ for. Rider có thể gợi ý một mẫu for sẵn. Bạn gõ đủ ba phần: int i bằng 1, chấm phẩy, i nhỏ hơn hoặc bằng 5, chấm phẩy, i cộng cộng. Trong khối, in "Lần" kèm i. Chạy: năm dòng.
>
> Bước ba: xóa vòng cũ. Tạo int sum bằng 0, viết vòng for từ 1 tới 100, bên trong sum cộng bằng i. Sau vòng lặp, in sum. Chạy: 5050.
>
> Bước bốn: mình cố ý chuyển dòng tạo sum vào bên trong vòng lặp. Rider gạch đỏ ở lệnh in sum phía dưới, vì biến tạo bên trong ngoặc nhọn chỉ tồn tại bên trong ngoặc nhọn đó. Mình đưa nó lại ra ngoài.
>
> Bước năm: viết ví dụ while đếm chữ số của 1234. Chạy: 4.
>
> Bước sáu: mình cố ý xóa dòng n chia bằng 10. Chạy lên, khung Run cứ chạy mãi không dừng, vì n luôn là 1234, điều kiện luôn đúng. Mình bấm nút vuông đỏ ở khung Run để dừng chương trình. Gõ lại dòng vừa xóa, chạy lại, kết quả 4.

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào ba phần của for, vị trí dòng sum (trong và ngoài ngoặc), đường gạch đỏ, nút vuông đỏ Stop. Ở bước 6, biểu tượng đồng hồ quay liên tục trong khung Run. Phím tắt hiện thành biểu tượng phím.

### Cảnh 11 · Bài tập 6.1 và 6.2 (13:50 – 14:45)

**Màn hình:**

- Bài tập 6.1 "Đếm từ 1 đến 10": dùng for in các số từ 1 đến 10 trên cùng một dòng, cách nhau dấu cách:

```text
1 2 3 4 5 6 7 8 9 10
```

- Bài tập 6.2 "Tổng 1 đến n": nhập n, tính tổng 1 + 2 + … + n bằng vòng lặp:

```text
Nhap n: 100
Tong = 5050
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải của từng bài tập trên dashboard".

**Lời thoại:**

> Giờ đến bài tập. Bài tập 6.1: dùng vòng for in các số từ 1 đến 10 trên cùng một dòng, cách nhau dấu cách. Bài tập 6.2: cho người dùng nhập n, rồi tính tổng từ 1 tới n bằng vòng lặp, in ra theo mẫu.
>
> Video không giải hai bài này. Bạn tạm dừng và tự làm. Cần xem lời giải thì bấm nút Bài giải bên cạnh từng bài tập trên dashboard.

**Hiệu ứng:** Hai đề hiện lần lượt. Cuối cảnh hiện "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết (14:45 – 15:30)

**Màn hình:** Thẻ tóm tắt:

- for (khởi tạo; điều kiện; bước nhảy) — biết trước số lần
- while (điều kiện) — lặp tới khi xong
- do { } while (...); — chạy ít nhất 1 lần
- Cộng dồn: tạo sum = 0 trước vòng, sum += i trong vòng

Bên dưới: "Bài về nhà: 6.3 · 6.4 · 6.5 · 6.9 · 6.10 Sửa lỗi: thiếu lượt cuối (nhiệm vụ bắt buộc) · 6.11 Dự án thư viện · Mốc 2".

**Lời thoại:**

> Tóm lại, for dùng khi biết trước số lần lặp, với ba phần khởi tạo, điều kiện, bước nhảy. while lặp cho tới khi điều kiện sai, và do-while luôn chạy ít nhất một lần. Mẫu cộng dồn cần tạo biến tổng trước vòng lặp. Bài về nhà của bài này gồm 6.3, 6.4, 6.5, 6.9, 6.10 và 6.11. Bài 6.10 là nhiệm vụ bắt buộc, và bài 6.11 là mốc 2 của dự án thư viện. Hẹn gặp bạn ở bài sau: break, continue và vòng lặp lồng.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| for | pho |
| while | oai |
| do-while | đu oai |
| do | đu |
| sum | xăm |
| count | cao |
| i | i |
| int.Parse | in chấm Pác |
| int | in |

## Thông tin dựng video

- The one message: "for khi biet truoc so lan, while khi lap toi luc xong; ke bang de theo doi."
- Thư mục: `kich-ban/Level 06 - Bai hoc 1 - for va while`
