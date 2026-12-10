# Kịch bản video – Level 14 · Bài học 1: Func, Action và lambda

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 14 · Func, Action và lambda (mã `t14a`) |
| Người xem | Đã biết phương thức, tham số, kiểu trả về, void |
| Mục tiêu sau video | Viết lambda x => ...; lưu hàm vào biến Func<vao, ra> và Action<vao>; truyền hàm làm tham số cho hàm khác |
| Thời lượng ước tính | khoảng 15 phút |
| Bài tập cuối video | Bài tập 14.1 "Lambda cơ bản", 14.2 "Hàm Map tự viết"; bài về nhà 14.3 |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 14 · Bài 1", tiêu đề "Func, Action và lambda". Mục tiêu:

- Viết hàm gọn không cần tên
- Cất một hàm vào biến
- Truyền hàm vào hàm khác

**Lời thoại:**

> Chào bạn, chào mừng đến Level 14. Đến giờ, biến của bạn chứa số, chữ, danh sách, đối tượng. Hôm nay mình làm một điều thú vị: cất chính một hàm vào biến, và truyền hàm đó cho một hàm khác. Đây là nền tảng của LINQ, công cụ xử lý dữ liệu mạnh nhất của C Sharp mà bạn sẽ học ở bài sau.

**Hiệu ứng:** Logo mờ vào; một chiếc máy nhỏ (hàm) được bỏ vào một chiếc hộp có nhãn tên (biến).

### Cảnh 2 · Nhắc lại Level 9 (00:35 – 01:15)

**Màn hình:**

```csharp
static int DoubleIt(int x)
{
    return x * 2;
}
static bool IsEven(int n) => n % 2 == 0;
```

**Lời thoại:**

> Nhắc lại Level 9: một hàm có kiểu trả về, tên, tham số và thân hàm. Khi thân hàm chỉ có một biểu thức, bạn đã biết cách viết gọn bằng dấu mũi tên, như hàm IsEven. Hôm nay mình đi thêm một bước: bỏ luôn cả tên hàm.

**Hiệu ứng:** Hàm DoubleIt dạng đầy đủ co lại thành dạng mũi tên.

### Cảnh 3 · Đặt vấn đề (01:15 – 02:05)

**Màn hình:** Ba hàm gần giống nhau:

```csharp
static int[] NhanDoi(int[] a)  { /* moi phan tu * 2 */ }
static int[] BinhPhuong(int[] a) { /* moi phan tu * phan tu */ }
static int[] CongMuoi(int[] a)  { /* moi phan tu + 10 */ }
```

**Lời thoại:**

> Giả sử bạn cần ba hàm: nhân đôi mọi phần tử của mảng, bình phương mọi phần tử, và cộng 10 vào mọi phần tử. Cả ba đều có cùng một khung: tạo mảng mới, duyệt từng phần tử, áp một phép biến đổi. Chỉ có phép biến đổi là khác nhau. Sẽ thật gọn nếu viết khung một lần, rồi "cắm" phép biến đổi vào như cắm một đầu tuốc nơ vít vào cán.

**Hiệu ứng:** Ba hàm có phần khung trùng tô đỏ, phần khác nhau tô vàng. Sau đó hiện một cán tuốc nơ vít và ba đầu vít khác nhau.

### Cảnh 4 · Lambda (02:05 – 03:50)

**Màn hình:**

```csharp
x => x * 2
(a, b) => a + b
name => Console.WriteLine($"Chao {name}")
```

**Lời thoại:**

> Lambda là một hàm viết gọn, không cần tên. x mũi tên x nhân 2, đọc là: "x thành x nhân 2". Bên trái mũi tên là tham số, bên phải là kết quả.
>
> Nếu có nhiều tham số, đặt chúng trong ngoặc tròn, cách nhau dấu phẩy: a phẩy b, mũi tên, a cộng b.
>
> Lambda cũng có thể không trả về gì, chỉ làm một việc, như in lời chào.
>
> So với hàm thông thường, lambda bỏ đi kiểu trả về, tên hàm, kiểu tham số, và chữ return. C Sharp tự suy ra những thứ đó từ ngữ cảnh.

**Hiệu ứng:** Hàm DoubleIt đầy đủ "rơi rụng" dần: mất static int, mất tên, mất kiểu tham số, mất return, cuối cùng còn lại "x => x * 2". Mũi tên => có nhãn "thành".

### Cảnh 5 · Func và Action (03:50 – 05:40)

**Màn hình:**

```csharp
Func<int, int> doubleIt = x => x * 2;
Func<int, int, bool> lonHon = (a, b) => a > b;
Action<string> hello = name => Console.WriteLine($"Chao {name}");

Console.WriteLine(doubleIt(5));   // 10
hello("Binh");                     // Chao Binh
```

**Lời thoại:**

> Để cất lambda vào biến, biến cần có kiểu. C Sharp có hai kiểu chính.
>
> Func dùng cho hàm có trả về. Trong cặp dấu nhỏ hơn lớn hơn, các kiểu đầu là tham số đầu vào, kiểu cuối cùng luôn là kiểu trả về. Func int int nhận một int và trả về một int. Func int int bool nhận hai int và trả về bool.
>
> Action dùng cho hàm không trả về gì, giống void. Action string nhận một chuỗi và không trả về.
>
> Sau khi cất vào biến, bạn gọi biến đó y như gọi hàm: doubleIt ngoặc 5 trả về 10; hello ngoặc "Bình" in "Chào Bình".

**Hiệu ứng:** Nhãn Func<int, int>: ô đầu "vào: int", ô cuối "ra: int" (tô vàng "luôn là kiểu trả về"). Action<string>: chỉ có ô "vào", không có ô "ra".

### Cảnh 6 · Đoán trước: truyền hàm vào hàm (05:40 – 06:30)

**Màn hình:**

```csharp
Console.WriteLine(Apply(doubleIt, 7));
Console.WriteLine(Apply(x => x + 100, 7));

static int Apply(Func<int, int> f, int value) => f(value);
```

Đếm ngược 5 giây.

**Lời thoại:**

> Giờ đến phần quan trọng nhất. Hàm Apply nhận hai tham số: một hàm f kiểu Func int int, và một số value. Nó trả về f của value. Bạn thử đoán: hai dòng trên in ra gì? [dừng 5 giây]

**Hiệu ứng:** Tham số f của Apply hiện như một ổ cắm trống chờ cắm hàm vào.

### Cảnh 7 · Giải thích (06:30 – 08:10)

**Màn hình:** Kết quả:

```text
14
107
```

**Lời thoại:**

> Kết quả là 14 và 107.
>
> Lời gọi thứ nhất truyền biến doubleIt vào làm f. Bên trong Apply, f của 7 chính là doubleIt của 7, bằng 14.
>
> Lời gọi thứ hai truyền thẳng một lambda x mũi tên x cộng 100, không cần đặt tên trước. f của 7 là 7 cộng 100, bằng 107.
>
> Hàm Apply không cần biết phép biến đổi là gì. Ai gọi Apply thì người đó quyết định cắm hành vi nào vào. Đây chính là cái cán tuốc nơ vít ở đầu bài: viết khung một lần, thay đầu vít tùy ý. Và đây cũng chính là cách LINQ hoạt động: bạn sẽ viết những dòng như Where, ngoặc, s mũi tên s lớn hơn hoặc bằng 7.

**Hiệu ứng:** Lambda "doubleIt" được cắm vào ổ cắm f, số 7 đi vào, 14 đi ra. Sau đó rút ra, cắm lambda "x + 100", 7 vào, 107 ra.

### Cảnh 8 · Thử thay đổi (08:10 – 09:10)

**Màn hình:**

```csharp
Console.WriteLine(Apply(x => x * x, 7));
```

**Lời thoại:**

> Thử cắm một lambda khác: x mũi tên x nhân x, tức bình phương. Bạn đoán Apply của nó với 7 bằng bao nhiêu? [dừng 3 giây] Bằng 49. Bạn không sửa hàm Apply một chữ nào, chỉ đổi lambda truyền vào.

**Hiệu ứng:** Đầu vít mới được cắm vào ổ cắm f; kết quả 49.

### Cảnh 9 · Ba lỗi hay gặp (09:10 – 10:20)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| Gạch đỏ khi gán lambda vào Func | Thứ tự kiểu: các kiểu vào trước, kiểu ra cuối cùng |
| Gạch đỏ khi gán lambda in chữ vào Func | Lambda không trả về → dùng Action |
| Gạch đỏ: the delegate type could not be inferred | Không dùng var cho lambda; ghi rõ Func<...> / Action<...> |

**Lời thoại:**

> Ba lỗi hay gặp. Thứ nhất, gán lambda vào Func bị gạch đỏ: kiểm tra thứ tự kiểu, các kiểu đầu vào đứng trước, kiểu trả về luôn đứng cuối. Thứ hai, lambda chỉ in chữ, không trả về gì, mà bạn gán vào Func: phải dùng Action. Thứ ba, viết var cho biến chứa lambda và Rider báo không suy ra được kiểu: ở mức bạn đang học, hãy ghi rõ kiểu Func hoặc Action để Rider biết tham số là kiểu gì.

**Hiệu ứng:** Mỗi thẻ lật ra khi giọng đọc tới; thẻ đang nói có viền vàng.

### Cảnh 10 · Làm mẫu trong Rider (10:20 – 13:20)

**Màn hình:** Mô phỏng Rider, 6 bước "Bước N/6":

1. Mở Program.cs, Ctrl + A, Delete.
2. Gõ `Func<int, int> doubleIt = x => x * 2;` và in `doubleIt(5)`: 10.
3. Cố ý gõ `Func<string> hello = name => Console.WriteLine(name);`: gạch đỏ. Sửa thành `Action<string> hello = ...`. Gọi `hello("Binh");`.
4. Viết hàm `static int Apply(Func<int, int> f, int value) => f(value);` bên dưới.
5. In `Apply(doubleIt, 7)` và `Apply(x => x + 100, 7)`. Chạy: 14, 107.
6. Rê chuột lên chữ `x` trong lambda `x => x + 100`: Rider hiện `int x`, cho thấy kiểu được tự suy ra từ Func<int, int>.

**Lời thoại:**

> Bây giờ mình làm trong Rider.
>
> Bước một: mở Program chấm xi ét, Control cộng A rồi Delete.
>
> Bước hai: tạo biến doubleIt kiểu Func int int, gán lambda x mũi tên x nhân 2. In doubleIt của 5: 10.
>
> Bước ba: mình cố ý tạo biến hello kiểu Func string, gán lambda in tên. Rider gạch đỏ, vì Func string nghĩa là không nhận gì và trả về string, hoàn toàn không khớp. Lambda này nhận một chuỗi và không trả về gì, nên phải là Action string. Sửa lại, rồi gọi hello với "Bình".
>
> Bước bốn: bên dưới, viết hàm static int Apply, nhận Func int int f và int value, trả về f của value.
>
> Bước năm: in Apply của doubleIt và 7, rồi Apply của lambda x cộng 100 và 7. Chạy: 14 và 107.
>
> Bước sáu: rê chuột lên chữ x trong lambda x mũi tên x cộng 100. Rider hiện int x: dù bạn không ghi kiểu, C Sharp tự biết x là int, vì Apply yêu cầu một Func int int.

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào kiểu Func/Action, đường gạch đỏ ở bước 3, khung Run, chú thích nổi "int x" khi rê chuột. Phím tắt hiện thành biểu tượng phím.

### Cảnh 11 · Bài tập 14.1 và 14.2 (13:20 – 14:20)

**Màn hình:**

- Bài tập 14.1 "Lambda cơ bản": in ra gì?

```csharp
Func<int, int> f = x => x * 3 + 1;
Console.WriteLine(f(4));
```

- Bài tập 14.2 "Hàm Map tự viết": tạo biến `square` kiểu `Func<int, int>` (bình phương) và `greet` kiểu `Action<string>` (in lời chào). Viết hàm `Map(int[] a, Func<int, int> f)` trả về mảng mới, mỗi phần tử đã qua `f`.

```text
Xin chao An
1 4 9 16
11 12 13 14
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải của từng bài tập trên dashboard".

**Lời thoại:**

> Giờ đến bài tập. Bài tập 14.1: đọc hai dòng code và chọn kết quả in ra. Bài tập 14.2: tạo biến square bình phương một số, biến greet in lời chào, và viết hàm Map nhận một mảng cùng một Func, trả về mảng mới mà mỗi phần tử đã đi qua Func đó. Code chính trên dashboard sẽ gọi Map hai lần với hai lambda khác nhau.
>
> Video không giải hai bài này. Bạn tạm dừng và tự làm. Cần xem lời giải thì bấm nút Bài giải bên cạnh từng bài tập trên dashboard.

**Hiệu ứng:** Hai đề hiện lần lượt. Cuối cảnh hiện "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết (14:20 – 15:00)

**Màn hình:** Thẻ tóm tắt:

- Lambda: x => bieu_thuc · (a, b) => ...
- Func<vào..., ra>: có trả về (kiểu cuối là kiểu ra)
- Action<vào...>: không trả về
- Hàm nhận Func → người gọi cắm hành vi vào

Bên dưới: "Bài về nhà: 14.3 Áp dụng hai lần".

**Lời thoại:**

> Tóm lại, lambda là hàm viết gọn không cần tên. Func chứa hàm có trả về, với kiểu cuối cùng là kiểu trả về. Action chứa hàm không trả về. Và khi một hàm nhận Func làm tham số, người gọi có thể cắm bất kỳ hành vi nào vào. Sau hai bài tập, bạn làm bài về nhà 14.3. Hẹn gặp bạn ở bài sau: LINQ, lọc, biến đổi, sắp xếp và thống kê dữ liệu.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| the delegate type could not be inferred | đơ đe li gịt tai cút nót bi in phơ |
| Func<int, int, bool> | Phăng in in bun |
| Func<int, int> | Phăng in in |
| Func<string> | Phăng x trinh |
| Action<string> | Ác sần x trinh |
| Func | Phăng |
| Action | Ác sần |
| lambda | lam đa |
| LINQ | lin |
| Where | Que |
| Apply | Ơ plai |
| Map | Máp |
| doubleIt | đấp bồ ít |
| DoubleIt | Đấp bồ ít |
| IsEven | Ít I vần |
| hello | hé lô |
| greet | grít |
| square | xqua |
| lonHon | lớn hơn |
| value | va liu |
| name | nêm |
| static | xta tích |
| return | ri tơn |
| void | voi |
| var | va |
| bool | bun |
| int | in |
| string | x trinh |

## Thông tin dựng video

- The one message: "Lambda la ham khong ten; Func co tra ve, Action khong tra ve; truyen ham vao ham de cam hanh vi."
- Thư mục: `kich-ban/Level 14 - Bai hoc 1 - Func Action va lambda`
