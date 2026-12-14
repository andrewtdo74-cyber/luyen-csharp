--- THEORY t9a | Khai báo và gọi phương thức
## Bạn sẽ học được gì
- Phương thức (method, hay gọi là "hàm") là gì và vì sao cần nó.
- Viết một hàm: kiểu trả về, tên, tham số, thân hàm.
- Gọi hàm, truyền **đối số** vào, nhận kết quả bằng `return`.
- Hàm `void` (không trả về gì), tham số mặc định, gọi theo tên tham số.
- Nạp chồng (overload): nhiều hàm cùng tên.

:::note Bạn cần biết trước
Biến, `if`, vòng lặp, mảng (Level 2–7). Bạn đã **dùng** nhiều hàm có sẵn rồi: `Console.WriteLine(...)`, `Math.Max(...)`, `s.ToUpper()`. Bài này dạy bạn **tự viết** hàm của mình.
:::

## 1. Vì sao cần hàm?
Hãy nghĩ tới **công thức nấu ăn**. Bạn viết công thức "pha cà phê sữa" **một lần**. Lần sau muốn pha, chỉ cần nói "pha cà phê sữa", không phải kể lại từng bước.

Hàm cũng vậy: gom một đoạn code thành một khối **có tên**. Viết một lần, **gọi** bao nhiêu lần cũng được.

Lợi ích:
- **Không lặp code**: sửa một chỗ, mọi nơi gọi đều được sửa theo.
- **Dễ đọc**: `TinhDiemTrungBinh(diem)` dễ hiểu hơn 10 dòng tính toán.
- **Chia nhỏ** bài toán lớn thành nhiều việc nhỏ.

## 2. Cấu tạo một hàm
```csharp
static int Add(int a, int b)
{
    return a + b;
}
```
:::fig Hình 1. Các phần của một hàm
{{cautao}}
:::

Đọc từ trái sang phải:
- `static`: tạm thời cứ viết chữ này ở đầu (ý nghĩa sẽ rõ ở Level 11).
- `int`: **kiểu trả về**, hàm này trả lại một số nguyên.
- `Add`: **tên hàm**. Quy ước C#: viết hoa chữ cái đầu mỗi từ, ví dụ `TinhTong`, `InBangCuuChuong`.
- `(int a, int b)`: **tham số** (parameter), là những "nguyên liệu" hàm cần. Mỗi tham số có kiểu và tên, cách nhau dấu phẩy.
- `{ ... }`: **thân hàm**, code chạy khi hàm được gọi.
- `return a + b;`: **trả về** kết quả cho nơi gọi. *return* = trả lại.

## 3. Gọi hàm
```csharp
int kq = Add(3, 4);
Console.WriteLine(kq);          // 7
Console.WriteLine(Add(10, 20)); // 30
```
Khi gặp `Add(3, 4)`:
1. Máy nhảy vào hàm `Add`, gán `a = 3`, `b = 4`.
2. Chạy thân hàm, gặp `return 7`.
3. Quay về chỗ gọi, `Add(3, 4)` được **thay bằng** `7`.

:::fig Hình 2. Gọi hàm: đưa 3, 4 vào, nhận 7 về
{{goi}}
:::

Hai giá trị `3`, `4` bạn đưa vào gọi là **đối số** (argument). Tham số là "chỗ trống" trong định nghĩa, đối số là "giá trị thật" khi gọi.

:::reveal Đoán trước: Add(Add(1, 2), 5) bằng bao nhiêu?
Tính trong ra ngoài: `Add(1, 2)` là 3, rồi `Add(3, 5)` là `8`.
:::

## 4. Viết hàm ở đâu trong Program.cs?
Project của bạn dùng kiểu "code chính viết thẳng" (top-level statements). Hàm viết **bên dưới** phần code chính:
```csharp
// ---- code chinh ----
Console.WriteLine(Add(3, 4));
Greet("An");

// ---- cac ham ----
static int Add(int a, int b)
{
    return a + b;
}

static void Greet(string name)
{
    Console.WriteLine($"Chao {name}");
}
```
Gọi hàm trước rồi mới viết hàm ở dưới vẫn chạy bình thường.

## 5. Hàm void: làm việc, không trả về
*void* = trống rỗng. Hàm `void` chỉ **làm một việc** (in ra, vẽ hình…), không đưa lại kết quả nào.
```csharp
static void Greet(string name)
{
    Console.WriteLine($"Chao {name}");
}
```
Gọi: `Greet("An");` in ra `Chao An`. Hàm void không cần `return`.

| | Hàm có kiểu trả về (`int`, `bool`…) | Hàm `void` |
|---|---|---|
| Có `return giá_trị;` | **bắt buộc** | không |
| Gán vào biến được? | `int x = Add(1, 2);` | không |
| Ví dụ đời thường | máy tính: bấm xong cho ra con số | cái loa: bấm là phát, không đưa lại gì |

## 6. Hàm một dòng với =>
Hàm chỉ có một lệnh `return` thì viết gọn bằng mũi tên `=>`:
```csharp
static bool IsEven(int n) => n % 2 == 0;
```
Giống hệt:
```csharp
static bool IsEven(int n)
{
    return n % 2 == 0;
}
```
Cách gõ `=>`: dấu bằng rồi dấu lớn hơn (Shift + phím dấu chấm).

## 7. Tham số mặc định và gọi theo tên
Cho tham số một **giá trị sẵn**. Khi gọi mà không đưa giá trị đó, hàm dùng giá trị sẵn:
```csharp
static int Price(int gia, int thue = 10)   // thue mac dinh 10%
{
    return gia + gia * thue / 100;
}

Console.WriteLine(Price(100));           // 110 (dung thue = 10)
Console.WriteLine(Price(100, 5));        // 105
Console.WriteLine(Price(100, thue: 5));  // 105, ghi ro ten tham so
```
`thue: 5` là **gọi theo tên**: ghi rõ giá trị này dành cho tham số nào, đọc dễ hiểu hơn. Tham số mặc định phải đứng **cuối** danh sách.

## 8. Nạp chồng (overload): cùng tên, khác tham số
Đôi khi muốn hai hàm cùng tên `Max`: một hàm nhận 2 số, một hàm nhận 3 số. Đó là **nạp chồng**. C# phân biệt chúng qua **số lượng hoặc kiểu** tham số.

Lưu ý: các hàm viết thẳng dưới code chính **không** nạp chồng được (Rider sẽ báo trùng tên). Muốn overload, đặt hàm vào một `static class`, rồi gọi qua tên class:
```csharp
Console.WriteLine(Calc.Max(3, 9));     // 9
Console.WriteLine(Calc.Max(3, 9, 5));  // 9

static class Calc
{
    public static int Max(int a, int b) => a > b ? a : b;
    public static int Max(int a, int b, int c) => Max(Max(a, b), c);
}
```
Tạm hiểu `static class` là một "hộp chứa các hàm", còn `public` là "cho phép bên ngoài gọi". Level 11 sẽ giải thích kỹ.

## Lỗi hay gặp
Kéo thanh giữa mỗi khung để so bản sai (bên trái) với bản đã sửa (bên phải).

### 1. Quên return ở một nhánh
:::doi Một nhánh không có return
Console.WriteLine(Add(2, 3));

static int Add(int a, int b)
{
    if (a > 0) return a + b;
[[ ]]}
LOI: not all code paths return a value
---
Console.WriteLine(Add(2, 3));

static int Add(int a, int b)
{
    if (a > 0) return a + b;
    [[return 0;]]
}
KQ: 5
:::
Lỗi **CS0161**: *not all code paths return a value* ("không phải đường đi nào cũng trả về giá trị"). Nếu `a <= 0` thì hàm không biết trả gì. Mọi nhánh đều phải có `return`.

### 2. Gọi thiếu đối số
:::doi Gọi thiếu đối số
Console.WriteLine(Add([[1]]));

static int Add(int a, int b)
{
    return a + b;
}
LOI: There is no argument given that corresponds to the required parameter 'b'
---
Console.WriteLine(Add(1, [[2]]));

static int Add(int a, int b)
{
    return a + b;
}
KQ: 3
:::
`Add(1)` → **CS7036**: *There is no argument given that corresponds to the required parameter 'b'* ("chưa đưa giá trị cho tham số b"). Đếm lại số tham số.

### 3. Dùng kết quả của hàm void
:::doi In kết quả của hàm void
[[Console.WriteLine(Greet("An"));]]

static void Greet(string ten)
{
    Console.WriteLine($"Chao {ten}");
}
LOI: Argument 1: cannot convert from 'void' to 'bool'
---
[[Greet("An");]]

static void Greet(string ten)
{
    Console.WriteLine($"Chao {ten}");
}
KQ: Chao An
:::
`Console.WriteLine(Greet("An"));` → **CS1503**: *cannot convert from 'void'*. Hàm void không có gì để in. Chỉ gọi `Greet("An");`.

### 4. Hai hàm cùng tên ngay dưới code chính
:::doi Hai hàm cùng tên Add
Console.WriteLine(Add(1, 2));
Console.WriteLine(Add(1, 2, 3));

static int Add(int a, int b) { return a + b; }
static int [[Add]](int a, int b, int c) { return a + b + c; }
LOI: A local variable or function named 'Add' is already defined in this scope
---
Console.WriteLine(Add(1, 2));
Console.WriteLine([[Add3]](1, 2, 3));

static int Add(int a, int b) { return a + b; }
static int [[Add3]](int a, int b, int c) { return a + b + c; }
KQ: 3
KQ: 6
:::
→ **CS0128**: *A local variable or function named 'Add' is already defined in this scope* ("tên Add đã có rồi"). Đổi tên, hoặc đưa vào `static class` như phần 8.

### 5. Viết hàm vào giữa code chính, hoặc lồng hàm trong hàm
Giữ thói quen: code chính ở trên, các hàm ở dưới cùng, mỗi hàm tách riêng.

## Tóm tắt bài học
```csharp
// kieu_tra_ve TenPhuongThuc(tham so)
static int Add(int a, int b)
{
    return a + b;
}

static void Greet(string name)   // void = khong tra ve gi
{
    Console.WriteLine($"Chao {name}");
}

static bool IsEven(int n) => n % 2 == 0;  // ham mot dong

Console.WriteLine(Add(3, 4));  // 7
Greet("An");
```
- Tham số = chỗ trống khi viết hàm. Đối số = giá trị thật khi gọi.
- Hàm có kiểu trả về phải `return` ở mọi nhánh. Hàm `void` thì không.

## Tự kiểm tra
:::reveal Câu 1. Viết dòng đầu (khai báo) của hàm nhận một string tên và một int tuổi, trả về true/false.
`static bool TenHam(string ten, int tuoi)`.
:::

:::reveal Câu 2. static int Binh(int x) => x * x; thì Binh(Binh(2)) bằng mấy?
`Binh(2)` là 4, `Binh(4)` là `16`.
:::

:::reveal Câu 3. Với hàm Price ở phần 7, Price(200) bằng mấy?
`200 + 200 * 10 / 100` = `220`.
:::

## Thử thay đổi trong Rider
1. Viết hàm `static double DienTichTron(double r)` trả về `Math.PI * r * r`, gọi với r = 2.
2. Viết hàm `static void InDong(char c, int n)` in `n` ký tự `c` trên một dòng.
3. Thêm vào `Calc` một hàm `Max` nhận **mảng** `int[]` và trả về số lớn nhất.
