--- THEORY t9b | ref, out và đệ quy
## Bạn sẽ học được gì
- Khi truyền một biến vào hàm, hàm nhận **bản sao** hay **bản gốc**?
- `ref`: cho hàm sửa thẳng biến gốc.
- `out`: cho hàm trả về **thêm** kết quả (bạn đã gặp ở `int.TryParse`).
- Đệ quy: hàm tự gọi lại chính nó, và vì sao luôn cần **điều kiện dừng**.

:::note Bạn cần biết trước
Khai báo và gọi hàm (bài trước).
:::

## 1. Mặc định: hàm nhận bản sao
```csharp
int m = 5;
Thu(m);
Console.WriteLine(m);   // 5  (khong doi!)

static void Thu(int x)
{
    x *= 2;             // chi sua ban sao
}
```
Khi gọi `Thu(m)`, C# **chép** giá trị 5 của `m` sang tham số `x`. Hàm nhân đôi `x` thành 10, nhưng `m` ở ngoài vẫn là 5.

Ví von: bạn **photo** một tờ giấy đưa cho bạn bè. Họ viết bậy lên bản photo thì bản gốc của bạn vẫn sạch.

:::fig Hình 1. Truyền bình thường (bản sao) và truyền ref (bản gốc)
{{saochep}}
:::

## 2. ref: đưa bản gốc
Thêm chữ `ref` (viết tắt *reference* = tham chiếu, chỉ chỗ) ở **cả hai nơi**: khi viết hàm và khi gọi hàm.
```csharp
int n = 5;
Double(ref n);
Console.WriteLine(n);   // 10

static void Double(ref int x)
{
    x *= 2;             // sua thang bien n
}
```
Bây giờ `x` không phải bản sao nữa, nó **chính là** `n` (chỉ mang tên khác). Sửa `x` là sửa `n`.

Biến truyền bằng `ref` phải **có giá trị trước** khi gọi.

:::tip Mảng thì khác
Truyền **mảng** vào hàm thì hàm sửa được phần tử của mảng gốc, dù không có `ref`. Ví dụ `static void DoiMang(int[] a) { a[0] = 99; }` sẽ đổi luôn mảng bên ngoài. Lý do (kiểu tham chiếu) bạn sẽ hiểu ở Level 11.
:::

## 3. out: trả về thêm kết quả
`return` chỉ trả **một** giá trị. Muốn hàm cho ra **hai** kết quả, ví dụ số nhỏ nhất và lớn nhất, dùng `out`:
```csharp
MinMax(new[] { 3, 9, 1 }, out int lo, out int hi);
Console.WriteLine($"{lo} {hi}");   // 1 9

static void MinMax(int[] a, out int min, out int max)
{
    min = a.Min();
    max = a.Max();
}
```
- `out int lo` khi gọi: vừa **tạo** biến `lo`, vừa nói "hàm sẽ điền giá trị vào đây".
- Trong hàm, **bắt buộc** gán giá trị cho mọi tham số `out` trước khi kết thúc.
- `a.Min()`, `a.Max()` là hàm có sẵn tìm min, max của mảng.

Bạn đã dùng `out` rồi đấy:
```csharp
bool ok = int.TryParse("12a", out int k);   // ok = False, k = 0
```
`TryParse` trả về `bool` (đổi được hay không), còn con số thì đưa ra qua `out`.

| | Trước khi gọi | Trong hàm |
|---|---|---|
| `ref` | biến **phải có** giá trị | được đọc và sửa |
| `out` | **không cần** giá trị | **phải** gán giá trị |

## 4. Đệ quy: hàm gọi chính nó
Đệ quy (recursion) là khi một hàm **tự gọi lại chính nó** với một bài toán **nhỏ hơn**.

Ví von: búp bê Nga (matryoshka). Mở con lớn ra thấy con nhỏ hơn, mở tiếp thấy con nhỏ hơn nữa… cho tới **con nhỏ nhất không mở được**. Con nhỏ nhất đó chính là **điều kiện dừng**.

Ví dụ giai thừa: `5! = 5 × 4 × 3 × 2 × 1 = 120`. Nhận ra: `5! = 5 × 4!`, `4! = 4 × 3!`… và `1! = 1`.
```csharp
Console.WriteLine(Factorial(5));   // 120

static int Factorial(int n)
{
    if (n <= 1) return 1;          // dieu kien dung
    return n * Factorial(n - 1);   // goi lai voi bai toan nho hon
}
```
:::fig Hình 2. Factorial(4): gọi xuống tới đáy, rồi nhân dần lên
{{dequy}}
:::

Mọi hàm đệ quy có **2 phần**:
1. **Điều kiện dừng**: trường hợp đơn giản nhất, trả kết quả ngay (`n <= 1` thì trả 1).
2. **Bước đệ quy**: gọi lại với đầu vào **nhỏ hơn** (`n - 1`), để dần dần chạm điều kiện dừng.

:::reveal Đoán trước: static int Tong(int n) { if (n == 0) return 0; return n + Tong(n - 1); } thì Tong(4) bằng mấy?
`4 + 3 + 2 + 1 + 0` = `10`.
:::

:::warn Thiếu điều kiện dừng
Hàm sẽ gọi mãi không ngừng cho tới khi bộ nhớ dành cho việc gọi hàm bị đầy. Chương trình sập với thông báo `Stack overflow.` (tràn ngăn xếp). Rider **không** báo lỗi trước, chỉ sập khi chạy.
:::

Đệ quy rất hợp với bài toán "lồng nhau" (thư mục trong thư mục, cây gia phả). Với việc lặp đơn giản, vòng `for` thường dễ hiểu hơn.

## Lỗi hay gặp
Kéo thanh giữa mỗi khung để so bản sai (bên trái) với bản đã sửa (bên phải).

### 1. Quên chữ ref khi gọi
:::doi Gọi hàm ref mà quên chữ ref
int n = 5;
Double([[n]]);
Console.WriteLine(n);

static void Double(ref int x) { x *= 2; }
LOI: Argument 1 must be passed with the 'ref' keyword
---
int n = 5;
Double([[ref]] n);
Console.WriteLine(n);

static void Double(ref int x) { x *= 2; }
KQ: 10
:::
`Double(n);` với hàm `Double(ref int x)` → **CS1620**: *Argument 1 must be passed with the 'ref' keyword* ("đối số 1 phải truyền kèm chữ ref"). Viết `Double(ref n);`.

### 2. Quên gán tham số out
:::doi Không gán tham số out
TimMin(new int⟦[]⟧ { 3, 1, 2 }, out int m);
Console.WriteLine(m);

static void TimMin(int⟦[]⟧ a, out int min)
{
    Console.WriteLine("Tim xong");[[ ]]
}
LOI: The out parameter 'min' must be assigned to before control leaves the current method
---
TimMin(new int⟦[]⟧ { 3, 1, 2 }, out int m);
Console.WriteLine(m);

static void TimMin(int⟦[]⟧ a, out int min)
{
    Console.WriteLine("Tim xong");
    [[min = a.Min();]]
}
KQ: Tim xong
KQ: 1
:::
Hàm có `out int min` mà không gán `min = ...` → **CS0177**: *The out parameter 'min' must be assigned to before control leaves the current method* ("phải gán out min trước khi rời hàm").

### 3. Đệ quy không bao giờ dừng
:::doi Gọi lại với n thay vì n - 1
Console.WriteLine(GiaiThua(5));

static int GiaiThua(int n)
{
    if (n <= 1) return 1;
    return n * GiaiThua([[n]]);
}
NGOAILE: Stack overflow.
---
Console.WriteLine(GiaiThua(5));

static int GiaiThua(int n)
{
    if (n <= 1) return 1;
    return n * GiaiThua([[n - 1]]);
}
KQ: 120
:::
Quên `if` dừng, hoặc gọi lại với `n` thay vì `n - 1` → `Stack overflow.` khi chạy.

### 4. Tưởng hàm đã sửa biến
:::doi Tưởng hàm đã sửa biến m
int m = 5;
[[Thu(m);]]
Console.WriteLine(m);

static void Thu(int x) { x = x * 2; }
KQ: 5
---
int m = 5;
[[m = NhanDoi(m);]]
Console.WriteLine(m);

static int NhanDoi(int x) { return x * 2; }
KQ: 10
:::
Gọi `Thu(m)` rồi thắc mắc sao `m` không đổi. Hoặc dùng `ref`, hoặc (thường tốt hơn) cho hàm `return` giá trị mới rồi gán: `m = NhanDoi(m);`.

## Tóm tắt bài học
```csharp
static void Double(ref int x) { x *= 2; }
int n = 5;
Double(ref n);   // n = 10

static void MinMax(int[] a, out int min, out int max)
{
    min = a.Min(); max = a.Max();
}
MinMax(new[] { 3, 9, 1 }, out int lo, out int hi);
```
```csharp
static int Factorial(int n)
{
    if (n <= 1) return 1;          // dieu kien dung
    return n * Factorial(n - 1);   // goi lai voi bai toan nho hon
}
```
- Mặc định hàm nhận **bản sao** của số.
- `ref`: sửa bản gốc. `out`: trả thêm kết quả.
- Đệ quy = điều kiện dừng + gọi lại với bài toán nhỏ hơn.

## Tự kiểm tra
:::reveal Câu 1. int a = 3; static void Tang(int x) { x++; } Gọi Tang(a); thì a bằng mấy? Muốn a thành 4 phải sửa gì?
`a` vẫn là 3. Sửa thành `static void Tang(ref int x)` và gọi `Tang(ref a);`.
:::

:::reveal Câu 2. Factorial(3) gọi Factorial tổng cộng mấy lần (tính cả lần đầu)?
3 lần: `Factorial(3)`, `Factorial(2)`, `Factorial(1)`. Kết quả 6.
:::

:::reveal Câu 3. Khi nào dùng out thay vì return?
Khi cần trả về **nhiều hơn một** giá trị, hoặc trả "thành công hay không" bằng `return` và kết quả thật qua `out` (như `TryParse`).
:::

## Thử thay đổi trong Rider
1. Viết hàm `static void Swap(ref int a, ref int b)` đổi chỗ hai số, kiểm tra bằng cách in trước và sau.
2. Viết hàm đệ quy `LuyThua(int a, int n)` tính `a` mũ `n` (điều kiện dừng: `n == 0` trả 1).
3. Thử xóa dòng điều kiện dừng của `Factorial` rồi chạy để thấy `Stack overflow.`
