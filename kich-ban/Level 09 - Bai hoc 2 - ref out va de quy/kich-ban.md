# Kịch bản video – Level 9 · Bài học 2: ref, out và đệ quy

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 9 · ref, out và đệ quy (mã `t9b`) |
| Người xem | Đã biết khai báo và gọi phương thức, return, void |
| Mục tiêu sau video | Hiểu tham số số được truyền bản sao; dùng ref để sửa biến gốc; dùng out để trả thêm kết quả; viết hàm đệ quy có điều kiện dừng |
| Thời lượng ước tính | khoảng 16 phút |
| Bài tập cuối video | Bài tập 9.4 "Hoán đổi bằng ref", 9.5 "Chia lấy thương và dư"; bài về nhà 9.6, 9.7, 9.8 |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 9 · Bài 2", tiêu đề "ref, out và đệ quy". Mục tiêu:

- Cho hàm sửa được biến bên ngoài
- Trả về nhiều hơn một kết quả
- Hàm tự gọi lại chính nó

**Lời thoại:**

> Chào bạn. Ở bài trước, hàm nhận dữ liệu vào qua tham số và trả về đúng một kết quả qua return. Hôm nay mình học ba kỹ thuật mở rộng: ref để hàm sửa được biến bên ngoài, out để trả về thêm kết quả, và đệ quy, khi một hàm tự gọi lại chính nó.

**Hiệu ứng:** Logo mờ vào; ba mục tiêu hiện lần lượt; mục 3 có hình hai tấm gương đối diện phản chiếu vô tận.

### Cảnh 2 · Nhắc lại bài trước (00:35 – 01:15)

**Màn hình:**

```csharp
static int Add(int a, int b)
{
    return a + b;
}
```

**Lời thoại:**

> Nhắc lại: hàm Add nhận a và b, rồi return a cộng b. Khi gọi Add 3 phẩy 4, số 3 và 4 được đưa vào a và b. Nhưng có một câu hỏi bạn có thể chưa nghĩ tới: nếu bên trong hàm mình sửa a, thì biến bên ngoài có bị đổi theo không?

**Hiệu ứng:** Số 3 và 4 bay vào hàm; dấu hỏi hiện cạnh tham số a.

### Cảnh 3 · Đặt vấn đề (01:15 – 02:05)

**Màn hình:**

```csharp
int a = 5;
AddTen(a);
Console.WriteLine(a);

static void AddTen(int x) { x += 10; }
```

**Lời thoại:**

> Hãy xem ví dụ này. Biến a bằng 5. Gọi hàm AddTen, hàm này cộng 10 vào tham số x. Sau đó in a. Bạn đoán in ra 15 hay 5? [dừng 3 giây] Kết quả là 5. Hàm đã cộng 10, nhưng biến a bên ngoài không hề thay đổi. Vì sao vậy? Và nếu mình thật sự muốn hàm sửa biến bên ngoài thì làm thế nào?

**Hiệu ứng:** Hộp a bên ngoài có số 5; một bản photocopy số 5 bay vào hộp x trong hàm và thành 15; hộp a vẫn là 5.

### Cảnh 4 · Truyền bản sao và ref (02:05 – 04:00)

**Màn hình:**

```csharp
int n = 5;
GapDoi(ref n);
Console.WriteLine(n);   // 10

static void GapDoi(ref int x) { x *= 2; }
```

**Lời thoại:**

> Câu trả lời cho ví dụ vừa rồi: với các kiểu số như int, double, khi gọi hàm, máy đưa vào một bản sao của giá trị, gọi là truyền tham trị. Hàm sửa bản sao, bản gốc bên ngoài không bị ảnh hưởng. Giống như bạn đưa cho bạn bè một bản photo, họ viết gì lên đó cũng không làm thay đổi bản gốc của bạn.
>
> Muốn hàm sửa được bản gốc, bạn dùng từ khóa ref, nghĩa là tham chiếu. Viết ref ở cả hai chỗ: trong danh sách tham số của hàm, và ở lời gọi hàm. Khi có ref, máy không đưa bản sao, mà đưa đường dẫn tới chính chiếc hộp gốc. Hàm sửa x cũng chính là sửa n.
>
> Ví dụ trên, hàm GapDoi nhân x với 2. Vì có ref, n từ 5 thành 10.

**Hiệu ứng:** Trường hợp không ref: bản photocopy bay vào hàm. Trường hợp ref: một sợi dây nối hộp x trong hàm với hộp n bên ngoài; x nhân 2 thì n cũng đổi thành 10.

### Cảnh 5 · out: trả thêm kết quả (04:00 – 05:40)

**Màn hình:**

```csharp
MinMax(new[] { 3, 9, 1 }, out int lo, out int hi);
Console.WriteLine($"{lo} {hi}");   // 1 9

static void MinMax(int[] a, out int min, out int max)
{
    min = a.Min();
    max = a.Max();
}
```

**Lời thoại:**

> Hàm chỉ return được một giá trị. Nếu cần trả về hai kết quả, như số nhỏ nhất và số lớn nhất, bạn dùng out, nghĩa là đầu ra. Bạn đã gặp out với TryParse ở Level 4.
>
> Trong hàm MinMax, hai tham số min và max có chữ out. Hàm bắt buộc phải gán giá trị cho chúng trước khi kết thúc. Ở đây mình dùng chấm Min và chấm Max có sẵn của mảng để lấy giá trị nhỏ nhất và lớn nhất.
>
> Ở lời gọi, bạn viết out int lo, out int hi: tạo luôn hai biến mới để hứng kết quả. Sau khi gọi, lo bằng 1 và hi bằng 9.
>
> Khác nhau giữa ref và out: ref thì biến phải có giá trị trước khi gọi, và hàm có thể đọc lẫn sửa. out thì biến không cần có giá trị trước, nhưng hàm bắt buộc phải gán cho nó.

**Hiệu ứng:** Hàm MinMax có một cửa vào (mảng) và hai cửa ra có nhãn "out"; số 1 và 9 rơi vào hai hộp mới lo và hi. Bảng nhỏ so sánh ref và out.

### Cảnh 6 · Đệ quy và đoán trước (05:40 – 07:20)

**Màn hình:**

```csharp
Console.WriteLine(Factorial(4));

static int Factorial(int n)
{
    if (n <= 1) return 1;          // dieu kien dung
    return n * Factorial(n - 1);   // goi lai voi bai toan nho hon
}
```

Đếm ngược 5 giây.

**Lời thoại:**

> Phần cuối bài: đệ quy. Đệ quy là khi một hàm tự gọi lại chính nó, nhưng với một bài toán nhỏ hơn.
>
> Ví dụ giai thừa. 4 giai thừa là 4 nhân 3 nhân 2 nhân 1. Để ý rằng 4 giai thừa bằng 4 nhân 3 giai thừa. Hàm Factorial dựa đúng vào nhận xét đó: Factorial của n bằng n nhân Factorial của n trừ 1.
>
> Nhưng nếu cứ gọi mãi như vậy thì không bao giờ dừng. Vì thế mọi hàm đệ quy cần một điều kiện dừng: khi n nhỏ hơn hoặc bằng 1, trả về 1 luôn, không gọi tiếp nữa.
>
> Bạn thử đoán: Factorial của 4 bằng bao nhiêu? [dừng 5 giây]

**Hiệu ứng:** Hai dòng trong thân hàm được gắn nhãn "điều kiện dừng" và "gọi lại với bài toán nhỏ hơn".

### Cảnh 7 · Theo dõi các lời gọi đệ quy (07:20 – 09:00)

**Màn hình:** Kết quả: `24`. Chồng các lời gọi:

```text
Factorial(4) = 4 * Factorial(3)
  Factorial(3) = 3 * Factorial(2)
    Factorial(2) = 2 * Factorial(1)
      Factorial(1) = 1   <- dung
    = 2 * 1 = 2
  = 3 * 2 = 6
= 4 * 6 = 24
```

**Lời thoại:**

> Kết quả là 24. Mình theo dõi từng lời gọi.
>
> Factorial của 4 cần Factorial của 3, nên nó tạm dừng lại chờ. Factorial của 3 cần Factorial của 2, cũng chờ. Factorial của 2 cần Factorial của 1. Tới đây, n bằng 1, gặp điều kiện dừng, trả về 1 ngay.
>
> Bây giờ các lời gọi đang chờ lần lượt được giải quyết, theo chiều ngược lại. Factorial của 2 bằng 2 nhân 1, bằng 2. Factorial của 3 bằng 3 nhân 2, bằng 6. Và Factorial của 4 bằng 4 nhân 6, bằng 24.
>
> Bạn có thể hình dung như một chồng đĩa: mỗi lời gọi đặt thêm một đĩa lên chồng, tới khi gặp điều kiện dừng thì lấy dần từng đĩa xuống từ trên cùng.

**Hiệu ứng:** Chồng đĩa: mỗi lời gọi là một đĩa đặt lên trên, ghi "Factorial(4)", "Factorial(3)"… Tới Factorial(1), đĩa phát sáng "dừng". Sau đó từng đĩa được lấy xuống, kết quả 1 → 2 → 6 → 24 truyền dần xuống dưới.

### Cảnh 8 · Thử thay đổi: quên điều kiện dừng (09:00 – 10:00)

**Màn hình:**

```csharp
static int Factorial(int n)
{
    return n * Factorial(n - 1);   // khong co dieu kien dung
}
```

Khung Run: `Stack overflow.`

**Lời thoại:**

> Thử xóa điều kiện dừng. Bạn đoán chuyện gì xảy ra? [dừng 3 giây] Hàm gọi Factorial 4, rồi 3, 2, 1, 0, âm 1, âm 2… mãi không dừng. Chồng đĩa cao lên mãi cho tới khi bộ nhớ dành cho nó đầy, và chương trình crash với lỗi stack overflow, nghĩa là tràn ngăn xếp. Khi viết đệ quy, việc đầu tiên luôn là viết điều kiện dừng.

**Hiệu ứng:** Chồng đĩa cao dần, vượt khỏi khung màn hình, đổ sập; dòng "Stack overflow" đỏ hiện ra.

### Cảnh 9 · Ba lỗi hay gặp (10:00 – 11:10)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| Gạch đỏ ở lời gọi hàm có ref/out | Thiếu chữ ref/out ở lời gọi |
| Gạch đỏ: out parameter must be assigned | Hàm chưa gán giá trị cho tham số out |
| Crash Stack overflow | Đệ quy thiếu điều kiện dừng, hoặc bài toán không nhỏ dần |

**Lời thoại:**

> Ba lỗi hay gặp. Thứ nhất, Rider gạch đỏ ở lời gọi hàm: bạn viết ref hoặc out trong hàm nhưng quên viết ở lời gọi. Phải có ở cả hai nơi. Thứ hai, Rider báo tham số out phải được gán: hàm chưa gán giá trị cho tham số out trên mọi đường đi. Thứ ba, chương trình crash với stack overflow: hàm đệ quy thiếu điều kiện dừng, hoặc mỗi lần gọi lại không làm bài toán nhỏ đi.

**Hiệu ứng:** Mỗi thẻ lật ra khi giọng đọc tới; thẻ đang nói có viền vàng.

### Cảnh 10 · Làm mẫu trong Rider (11:10 – 14:10)

**Màn hình:** Mô phỏng Rider, 6 bước "Bước N/6":

1. Mở Program.cs, Ctrl + A, Delete.
2. Gõ `int n = 5; GapDoi(n); Console.WriteLine(n);` và hàm `static void GapDoi(int x) { x *= 2; }`. Chạy: 5.
3. Thêm `ref` vào tham số hàm: lời gọi bị gạch đỏ. Thêm `ref` vào lời gọi: hết lỗi. Chạy: 10.
4. Viết hàm Factorial có điều kiện dừng, in `Factorial(5)`: 120.
5. Đặt breakpoint ở dòng `if (n <= 1)`, chạy Debug; mỗi lần dừng, mở khung Frames (hoặc Call Stack) thấy chồng lời gọi Factorial(5), (4), (3)… dày dần.
6. Gỡ breakpoint. Cố ý xóa dòng điều kiện dừng, chạy: khung Run báo Stack overflow. Thêm lại dòng đó.

**Lời thoại:**

> Bây giờ mình làm trong Rider.
>
> Bước một: mở Program chấm xi ét, Control cộng A rồi Delete.
>
> Bước hai: tạo n bằng 5, gọi GapDoi n, rồi in n. Viết hàm GapDoi nhận int x và nhân x với 2. Chạy: vẫn là 5, vì hàm chỉ sửa bản sao.
>
> Bước ba: thêm chữ ref trước int x trong hàm. Ngay lập tức lời gọi phía trên bị gạch đỏ, vì Rider yêu cầu lời gọi cũng phải ghi ref. Thêm ref trước n ở lời gọi. Hết lỗi, chạy: 10.
>
> Bước bốn: viết hàm Factorial như ví dụ, có điều kiện dừng. In Factorial của 5: 120.
>
> Bước năm: đặt breakpoint ở dòng điều kiện dừng, rồi chạy bằng nút Debug. Mỗi lần chương trình dừng lại, bạn nhìn khung Frames ở chế độ Debug: nó liệt kê chồng các lời gọi đang chờ. Bấm tiếp tục vài lần, bạn sẽ thấy chồng lời gọi dày dần: Factorial 5, 4, 3, 2, 1. Đây chính là chồng đĩa mình vẽ lúc nãy, nhưng do Rider hiển thị thật.
>
> Bước sáu: gỡ breakpoint. Mình cố ý xóa dòng điều kiện dừng, chạy lại: khung Run báo Stack overflow và chương trình dừng. Mình thêm lại dòng đó là xong.

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào chữ ref ở hai chỗ, khung Frames với danh sách lời gọi dày dần, dòng lỗi Stack overflow đỏ. Phím tắt hiện thành biểu tượng phím.

### Cảnh 11 · Bài tập 9.4 và 9.5 (14:10 – 15:10)

**Màn hình:**

- Bài tập 9.4 "Hoán đổi bằng ref": viết hàm `static void Swap(ref int a, ref int b)` để hoán đổi 2 biến.

```csharp
int x = 1, y = 2;
Swap(ref x, ref y);
Console.WriteLine($"x = {x}, y = {y}");
```

```text
x = 2, y = 1
```

- Bài tập 9.5 "Chia lấy thương và dư": viết hàm `static int Divide(int a, int b, out int remainder)` trả về thương và đưa số dư qua out.

```csharp
int q = Divide(17, 5, out int r);
Console.WriteLine($"17 / 5 = {q} du {r}");
```

```text
17 / 5 = 3 du 2
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải của từng bài tập trên dashboard".

**Lời thoại:**

> Giờ đến bài tập. Bài tập 9.4: viết hàm Swap nhận hai tham số ref, hoán đổi giá trị hai biến, để x thành 2 và y thành 1. Bài tập 9.5: viết hàm Divide trả về thương qua return, và đưa số dư qua tham số out tên remainder.
>
> Video không giải hai bài này. Bạn tạm dừng và tự làm. Cần xem lời giải thì bấm nút Bài giải bên cạnh từng bài tập trên dashboard.

**Hiệu ứng:** Hai đề hiện lần lượt. Cuối cảnh hiện "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết Level 9 (15:10 – 15:50)

**Màn hình:** Thẻ tóm tắt:

- Số được truyền bản sao → hàm không sửa được biến gốc
- ref: sửa biến gốc (viết ở cả hàm và lời gọi)
- out: trả thêm kết quả (hàm bắt buộc gán)
- Đệ quy: điều kiện dừng + gọi lại với bài toán nhỏ hơn

Bên dưới: "Bài về nhà: 9.6 Fibonacci đệ quy · 9.7 Tổng chữ số đệ quy · 9.8 Truyền tham trị".

**Lời thoại:**

> Tóm lại, các kiểu số được truyền bản sao, nên hàm không sửa được biến gốc, trừ khi dùng ref. out giúp hàm trả về thêm kết quả. Và đệ quy là hàm tự gọi lại chính nó, luôn cần điều kiện dừng và bài toán nhỏ dần. Sau hai bài tập, bạn làm bài về nhà 9.6, 9.7 và 9.8. Hẹn gặp bạn ở Level 10: các collection như List và Dictionary.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| out parameter must be assigned | ao pa ra mi tơ mát bi ơ xai |
| Stack overflow | Xtách âu vơ phlâu |
| Call Stack | Con Xtách |
| Frames | Phrêm |
| Factorial | Phác to ri ồ |
| MinMax | Min Mác |
| GapDoi | Gấp Đôi |
| AddTen | Át Ten |
| Divide | Đi vai |
| remainder | ri mên đơ |
| Swap | Xoáp |
| TryParse | Trai pác |
| Debug | Đi bấc |
| breakpoint | brếch poi |
| ref | rép |
| out | ao |
| Min | Min |
| Max | Mác |
| lo | lâu |
| hi | hai |
| Add | Át |
| void | voi |
| return | ri tơn |
| static | xta tích |
| int | in |
| double | đấp bồ |

## Thông tin dựng video

- The one message: "ref sua bien goc, out tra them ket qua; de quy luon can dieu kien dung."
- Thư mục: `kich-ban/Level 09 - Bai hoc 2 - ref out va de quy`
