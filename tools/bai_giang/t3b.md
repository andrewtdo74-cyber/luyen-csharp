--- THEORY t3b | Gán kết hợp, ++/-- và Math
VIDEO: https://youtu.be/d7XP7c9pSXE
## Bạn sẽ học được gì
Học xong bài này, bạn sẽ:
- Hiểu dấu `=` trong C# nghĩa là **gán** (cất giá trị vào biến), không phải "bằng" như trong toán.
- Viết gọn những dòng kiểu `x = x + 5;` thành `x += 5;` (gọi là **gán kết hợp**).
- Tăng hoặc giảm biến đúng 1 đơn vị bằng `++` và `--`, và biết khi nào `x++` khác `++x`.
- Dùng thư viện `Math` để tính căn bậc hai, lũy thừa, trị tuyệt đối, làm tròn, tìm số lớn nhất và nhỏ nhất.
- Nhận ra và tự sửa 8 lỗi mà người mới hay gặp nhất với các lệnh này.

:::note Bạn cần biết trước
Biến `int`, `double` và cách in biến bằng `$"...{bien}..."` (Level 2); các phép `+ - * / %` và bẫy chia hai số nguyên (bài "Toán tử số học" ngay trước bài này).
:::

## Phần 1. Dấu `=` là "gán", không phải "bằng"
Trong toán, viết `x = x + 5` là vô lý: không có số nào bằng chính nó cộng thêm 5. Nhưng trong C#, dòng này hoàn toàn đúng và rất hay gặp, vì dấu `=` ở đây **không** có nghĩa là "bằng".

Trong C#, `=` là một **lệnh gán**. Nó ra lệnh cho máy: "tính xong vế phải trước, rồi cất kết quả vào biến ở vế trái". Nên đọc dòng `x = x + 5;` thành tiếng là: **"x nhận giá trị x cộng 5"**.

Nhớ lại ở Level 2, biến giống một **chiếc hộp có tên**. Hình dưới cho thấy máy làm gì khi gặp `x = x + 5;` lúc hộp `x` đang chứa 10:

:::fig Hình 1. Ba bước máy chạy lệnh x = x + 5;
{{assign}}
:::

1. **Đọc:** mở hộp `x`, thấy số `10`.
2. **Tính vế phải:** `10 + 5` được `15`. Lúc này hộp `x` vẫn còn chứa `10`.
3. **Cất:** bỏ `15` vào hộp `x`. Số `10` cũ bị **ghi đè**, mất hẳn. Một hộp chỉ chứa được một giá trị tại một thời điểm.

Vì máy luôn tính vế phải **trước**, nên dùng chính `x` ở vế phải là hợp lệ: lúc tính, `x` vẫn là giá trị cũ.

**Đoán trước:** đoạn code sau in ra gì?
```csharp
int diem = 7;
diem = diem + 3;
diem = diem * 2;
Console.WriteLine(diem);
```
:::reveal Xem kết quả
```text
20
```
Dòng 2: `diem` nhận `7 + 3` = `10`. Dòng 3: `diem` nhận `10 * 2` = `20`. Mỗi dòng dùng giá trị **mới nhất** do dòng trước để lại.
:::

## Phần 2. Gán kết hợp: cách viết tắt
Kiểu "lấy chính biến đó, tính thêm một chút, rồi cất lại vào nó" xuất hiện rất nhiều: cộng điểm, trừ tiền, nhân đôi số lượng… Vì vậy C# có cách viết tắt: đặt dấu phép toán **ngay trước** dấu `=`.

| Viết tắt | Viết đầy đủ | Ý nghĩa | Nếu x đang là 10 thì x thành |
|---|---|---|---|
| `x += 5;` | `x = x + 5;` | cộng thêm 5 | `15` |
| `x -= 3;` | `x = x - 3;` | bớt đi 3 | `7` |
| `x *= 2;` | `x = x * 2;` | nhân lên 2 lần | `20` |
| `x /= 4;` | `x = x / 4;` | chia cho 4 | `2` (vì `x` là `int`, xem bẫy bên dưới) |
| `x %= 3;` | `x = x % 3;` | thay bằng số dư khi chia cho 3 | `1` |

Hai cách viết cho **cùng một kết quả**, máy chạy như nhau. Cách viết tắt chỉ ngắn hơn và ít gõ nhầm tên biến hơn. Mỗi dòng trong bảng tính độc lập, đều bắt đầu từ `x = 10`.

:::key Cách nhớ thứ tự hai dấu
Phép toán đứng **trước**, dấu `=` đứng **sau**: `+=`, `-=`, `*=`, `/=`, `%=`. Giữa hai dấu không có khoảng trắng. Nếu viết ngược thành `=+` thì máy hiểu thành chuyện khác hẳn (xem lỗi số 1 ở cuối bài).
:::

### Ví dụ từng bước: theo dấu giá trị của x
Đây là đoạn code tóm tắt của bài. Hãy đọc từng dòng và tự ghi giá trị của `x` ra giấy trước khi xem hình.
```csharp
int x = 10;
x += 5;   // x = x + 5  -> 15
x -= 3;   // 12
x *= 2;   // 24
x /= 4;   // 6
x++;      // 7  (tang 1)
x--;      // 6  (giam 1)
Console.WriteLine(x);
```
:::fig Hình 2. Giá trị trong hộp x thay đổi qua từng dòng
{{belt}}
:::

| Sau dòng | Lệnh | Máy tính | x bây giờ là |
|---|---|---|---|
| 1 | `int x = 10;` | tạo hộp `x`, cất `10` | `10` |
| 2 | `x += 5;` | `10 + 5` | `15` |
| 3 | `x -= 3;` | `15 - 3` | `12` |
| 4 | `x *= 2;` | `12 * 2` | `24` |
| 5 | `x /= 4;` | `24 / 4` | `6` |
| 6 | `x++;` | `6 + 1` | `7` |
| 7 | `x--;` | `7 - 1` | `6` |

Muốn tự kiểm tra bảng của bạn, bấm từng bước ở đây:

:::chay Theo dấu hộp x
int x = 10;
x += 5;
x -= 3;
x *= 2;
x /= 4;
x++;
x--;
Console.WriteLine(x);
:::

Chương trình in ra `6`. Kỹ thuật **kẻ bảng theo dấu biến** này (bạn đã gặp ở Level 2) là cách chắc chắn nhất để đọc code có nhiều phép gán. Bài tập trắc nghiệm "Theo dấu biến" bên dưới dùng đúng kỹ năng này.

### Ví dụ thực tế: ví tiền
```csharp
int tien = 100000;
tien -= 35000;   // mua com trua
tien += 50000;   // me cho them
tien -= 20000;   // do xang
Console.WriteLine($"Con lai: {tien} dong");
```
**Đoán trước:** còn lại bao nhiêu tiền?
:::reveal Xem kết quả
```text
Con lai: 95000 dong
```
100000 → 65000 → 115000 → 95000. Mỗi lần tiêu hay nhận tiền chỉ cần một dòng `-=` hoặc `+=`, đọc lên rất giống câu nói thường ngày.
:::

### `+=` cũng dùng được với chuỗi
Với `string`, dấu `+` là **nối chuỗi**, nên `+=` nghĩa là "nối thêm vào cuối".
```csharp
string loiChao = "Xin chao";
loiChao += ", An";
loiChao += "!";
Console.WriteLine(loiChao);   // Xin chao, An!
```
Chuỗi chỉ dùng được `+=`. Các dấu `-=`, `*=`, `/=` không dùng được cho `string`: Rider sẽ báo lỗi đỏ ngay.

:::warn Bẫy: /= với biến int vẫn bỏ phần lẻ
`x /= 4` chính là `x = x / 4`, nên bẫy chia hai số nguyên ở bài trước vẫn còn nguyên.
```csharp
int soKeo = 7;
soKeo /= 2;
Console.WriteLine(soKeo);   // 3, khong phai 3.5
```
Hộp kiểu `int` không chứa được `3.5`, nên phần `.5` bị bỏ đi. Muốn giữ phần lẻ, hãy khai báo biến là `double`: `double soKeo = 7; soKeo /= 2;` cho ra `3.5`.
:::

## Phần 3. `++` và `--`: tăng hoặc giảm đúng 1
Cộng thêm 1 là việc làm nhiều nhất khi lập trình: đếm số lần, đếm số học sinh, chuyển sang trang kế tiếp… (bạn sẽ dùng nó liên tục ở Level 6, vòng lặp). Ba dòng sau làm **cùng một việc**:
```csharp
dem = dem + 1;
dem += 1;
dem++;        // ngan nhat
```
Tương tự, `dem--;` giảm `dem` đi đúng 1. `++` đọc là "cộng cộng" hay "tăng một", `--` đọc là "trừ trừ" hay "giảm một".

:::note ++ và -- chỉ thay đổi đúng 1 đơn vị
Không có `x+++` hay `x++2`. Muốn tăng 2, viết `x += 2;`.
:::

### `x++` hay `++x`?
Dấu `++` có thể đứng sau tên biến (`x++`) hoặc đứng trước (`++x`). Khi nằm **một mình trên một dòng** như `x++;`, hai cách **giống hệt nhau**: `x` tăng thêm 1.

Chúng chỉ khác nhau khi được **dùng bên trong một lệnh khác**, ví dụ gán sang biến khác:
- `a++` (dấu đứng sau): **dùng giá trị cũ trước**, tăng sau.
- `++c` (dấu đứng trước): **tăng trước**, rồi dùng giá trị mới.

:::fig Hình 3. Cùng bắt đầu từ 5, nhưng b nhận 5 còn d nhận 6
{{incr}}
:::

```csharp
int a = 5;
int b = a++;   // b nhan 5 (gia tri cu), sau do a thanh 6
Console.WriteLine($"a = {a}, b = {b}");   // a = 6, b = 5

int c = 5;
int d = ++c;   // c tang len 6 truoc, roi d nhan 6
Console.WriteLine($"c = {c}, d = {d}");   // c = 6, d = 6
```

Bấm từng bước, chú ý **cả hai** hộp cùng thay đổi trong một dòng:

:::chay a++ và ++c
int a = 5;
int b = a++;   //! `a++` đưa ra giá trị **cũ** `5` để cất vào hộp `b`, rồi hộp `a` mới tăng lên `6`.
int c = 5;
int d = ++c;   //! `++c` tăng hộp `c` lên `6` **trước**, rồi hộp `d` nhận giá trị mới `6`.
Console.WriteLine($"a = {a}, b = {b}");
Console.WriteLine($"c = {c}, d = {d}");
:::

Mẹo nhớ: đọc từ trái sang phải. `a++`: thấy `a` trước (lấy giá trị), rồi mới thấy `++` (tăng). `++c`: thấy `++` trước (tăng), rồi mới thấy `c`.

:::tip Lời khuyên khi tự viết code
Hãy luôn đặt `x++;` hoặc `x--;` trên **một dòng riêng**. Đừng nhét vào giữa phép tính khác như `int y = x++ * 2;`. Code vẫn chạy, nhưng rất dễ đọc nhầm, kể cả với người có kinh nghiệm. Bạn chỉ cần hiểu sự khác nhau để **đọc** được code của người khác.
:::

## Phần 4. Thư viện Math: hộp công cụ toán có sẵn
Bàn phím không có nút √, và C# cũng không có dấu riêng cho lũy thừa. Thay vào đó, C# có sẵn `Math`: một "hộp công cụ toán" chứa các công cụ tính căn, lũy thừa, làm tròn… Bạn không cần cài thêm gì, cũng không cần viết thêm dòng `using` nào: project console tạo bằng Rider đã dùng được `Math` ngay.

### Cách đọc một lệnh gọi Math
:::fig Hình 4. Các phần của lệnh Math.Sqrt(16)
{{anatomy}}
:::

- `Math`: tên hộp công cụ. Luôn viết hoa chữ **M**.
- `.` (dấu chấm): nghĩa là "lấy trong hộp ra công cụ…".
- `Sqrt`: tên công cụ. Viết hoa chữ cái đầu. `Sqrt` là viết tắt của "square root", nghĩa là căn bậc hai. (Trong sách, công cụ kiểu này gọi là **phương thức**, Level 9 sẽ học kỹ.)
- `(16)`: số đưa vào cho công cụ tính. Có công cụ cần 1 số, có công cụ cần 2 số, khi đó cách nhau bằng dấu phẩy: `Math.Pow(2, 10)`.
- Công cụ tính xong sẽ **trả lại** một kết quả, ở đây là `4`. Bạn phải **dùng** kết quả đó: in ra, hoặc cất vào biến.

```csharp
double canHai = Math.Sqrt(16);              // cat vao bien
Console.WriteLine(canHai);                  // 4
Console.WriteLine(Math.Sqrt(16));           // in thang: 4
Console.WriteLine($"Can 16 = {Math.Sqrt(16)}");   // dat trong { }: Can 16 = 4
```
Khi gõ `Math.` trong Rider, một danh sách gợi ý hiện ra với tất cả công cụ có trong hộp. Gõ thêm vài chữ (ví dụ `Sq`) để lọc, rồi nhấn **Enter** để chọn.

### Sáu công cụ dùng nhiều nhất
| Lệnh | Làm gì | Ví dụ | Kết quả | Kiểu kết quả |
|---|---|---|---|---|
| `Math.Sqrt(x)` | căn bậc hai của x | `Math.Sqrt(16)` | `4` | `double` |
| `Math.Pow(a, b)` | a mũ b (lũy thừa) | `Math.Pow(2, 10)` | `1024` | `double` |
| `Math.Abs(x)` | trị tuyệt đối (bỏ dấu âm) | `Math.Abs(-7)` | `7` | giống kiểu của x |
| `Math.Round(x, n)` | làm tròn x, giữ n chữ số sau dấu chấm | `Math.Round(3.456, 2)` | `3.46` | `double` |
| `Math.Max(a, b)` | số lớn hơn trong hai số | `Math.Max(3, 9)` | `9` | giống kiểu của a, b |
| `Math.Min(a, b)` | số nhỏ hơn trong hai số | `Math.Min(3, 9)` | `3` | giống kiểu của a, b |

Cột **Kiểu kết quả** rất quan trọng: `Sqrt`, `Pow`, `Round` luôn trả lại kết quả kiểu `double`, nên phải cất vào biến `double` (xem lỗi số 3).

### Math.Sqrt: căn bậc hai
Căn bậc hai của 16 là 4, vì `4 × 4 = 16`.
```csharp
Console.WriteLine(Math.Sqrt(16));    // 4
Console.WriteLine(Math.Sqrt(2));     // 1.4142135623730951
Console.WriteLine(Math.Sqrt(-4));    // NaN
```
- Kết quả thường có rất nhiều chữ số lẻ. Muốn gọn, kết hợp với `Math.Round` (xem bên dưới).
- Căn của số âm không tồn tại trong số thực, nên máy trả về `NaN` (viết tắt của "Not a Number", "không phải là số"). Chương trình **không báo lỗi**, chỉ in ra chữ `NaN`. Thấy `NaN` thì kiểm tra lại xem có đang lấy căn số âm không.

### Math.Pow: lũy thừa
`Math.Pow(coSo, soMu)`: cơ số đứng trước, số mũ đứng sau.
```csharp
Console.WriteLine(Math.Pow(2, 10));   // 1024  (2 nhan voi chinh no 10 lan)
Console.WriteLine(Math.Pow(5, 2));    // 25    (5 binh phuong)
Console.WriteLine(Math.Pow(3, 3));    // 27    (3 lap phuong)
Console.WriteLine(Math.Pow(9, 0.5));  // 3     (mu 0.5 chinh la can bac hai)
```
- Bình phương (mũ 2) một biến nhỏ, viết `a * a` cũng được, kết quả giống `Math.Pow(a, 2)`.
- **Cẩn thận:** trong C#, `2 ^ 3` **không** phải 2 mũ 3. Dấu `^` là một phép toán khác hẳn (thao tác trên bit), và `2 ^ 3` ra `1`. Muốn lũy thừa, luôn dùng `Math.Pow`.

### Math.Abs: trị tuyệt đối
Trị tuyệt đối là **khoảng cách từ một số đến số 0**, nên không bao giờ âm.

:::fig Hình 5. -7 và 7 cùng cách 0 bảy bước
{{abs}}
:::

```csharp
Console.WriteLine(Math.Abs(-7));   // 7
Console.WriteLine(Math.Abs(7));    // 7
Console.WriteLine(Math.Abs(0));    // 0
```
Ứng dụng hay gặp: tính **chênh lệch** giữa hai số mà không cần biết số nào lớn hơn.
```csharp
int sangNay = 18;
int truaNay = 31;
int chenhLech = Math.Abs(sangNay - truaNay);
Console.WriteLine($"Chenh lech {chenhLech} do");   // Chenh lech 13 do
```
Dù viết `sangNay - truaNay` (ra `-13`) hay `truaNay - sangNay` (ra `13`), `Math.Abs` đều cho `13`.

### Math.Round: làm tròn
`Math.Round` có hai cách gọi:
```csharp
Console.WriteLine(Math.Round(3.7));        // 4     (lam tron ve so nguyen)
Console.WriteLine(Math.Round(3.2));        // 3
Console.WriteLine(Math.Round(3.456, 2));   // 3.46  (giu 2 chu so sau dau cham)
Console.WriteLine(Math.Round(3.456, 1));   // 3.5
```
Đối số thứ hai là **số chữ số muốn giữ lại** sau dấu chấm. Bỏ trống thì làm tròn về số nguyên.

:::fig Hình 6. Math.Round trên trục số, chú ý trường hợp đúng giữa .5
{{round}}
:::

:::warn Bẫy: Math.Round(2.5) ra 2, không phải 3
Khi số nằm **đúng giữa** hai số nguyên (đuôi `.5`), C# không làm tròn lên như ở trường, mà chọn **số chẵn** gần nhất: `Math.Round(2.5)` ra `2`, còn `Math.Round(3.5)` ra `4`. Cách này giúp tổng của rất nhiều lần làm tròn không bị lệch lên. Muốn làm tròn kiểu ở trường (đúng giữa thì lên), thêm `MidpointRounding.AwayFromZero`:
```csharp
Console.WriteLine(Math.Round(2.5));                                  // 2
Console.WriteLine(Math.Round(2.5, MidpointRounding.AwayFromZero));   // 3
```
:::

**Thêm ba công cụ có ích** (không bắt buộc nhớ ngay):
| Lệnh | Làm gì | Ví dụ | Kết quả |
|---|---|---|---|
| `Math.Floor(x)` | luôn làm tròn **xuống** | `Math.Floor(3.9)` | `3` |
| `Math.Ceiling(x)` | luôn làm tròn **lên** | `Math.Ceiling(3.1)` | `4` |
| `Math.PI` | số π có sẵn (không có ngoặc) | `Math.PI` | `3.141592653589793` |

Ví dụ `Math.Ceiling`: lớp có 45 học sinh, mỗi xe chở 16 người, cần bao nhiêu xe? `Math.Ceiling(45 / 16.0)` ra `3`, vì 2.8 xe thì vẫn phải đi 3 xe. (Viết `16.0` để tránh bẫy chia số nguyên.)

### Math.Max và Math.Min
```csharp
Console.WriteLine(Math.Max(3, 9));   // 9
Console.WriteLine(Math.Min(3, 9));   // 3
```
- Mỗi lần chỉ so được **hai** số. Muốn tìm số lớn nhất trong ba số, lồng vào nhau: `Math.Max(a, Math.Max(b, c))`.
- Ứng dụng hay: **chặn giới hạn**. `diem = Math.Min(diem, 100);` đảm bảo điểm không vượt quá 100. `tien = Math.Max(tien, 0);` đảm bảo tiền không bị âm.

### Lồng nhiều lệnh Math: ví dụ diện tích hình tròn
Kết quả của một lệnh `Math` có thể làm số đưa vào cho lệnh khác. Khi đó máy chạy **từ trong ra ngoài**: cặp ngoặc trong cùng chạy trước, giống như phép tính có ngoặc trong toán.
```csharp
double r = 3;
double dienTich = Math.Round(Math.PI * Math.Pow(r, 2), 2);
Console.WriteLine($"Dien tich = {dienTich}");   // Dien tich = 28.27
```
:::fig Hình 7. Máy chạy lệnh lồng nhau từ trong ra ngoài
{{nest}}
:::

Nếu dòng lồng quá dài, khó đọc, hãy tách thành nhiều dòng với biến trung gian. Kết quả y hệt mà dễ hiểu hơn nhiều:
```csharp
double r = 3;
double binhPhuong = Math.Pow(r, 2);       // 9
double dienTich = Math.PI * binhPhuong;   // 28.274333882308138
dienTich = Math.Round(dienTich, 2);       // 28.27
Console.WriteLine($"Dien tich = {dienTich}");
```

:::tip Máy in 28,27 thay vì 28.27?
Như đã nói ở Level 2, Windows đặt vùng Việt Nam dùng dấu phẩy cho phần thập phân, nên kết quả có thể in ra `28,27`. Không phải lỗi. Trong code, bạn vẫn luôn viết số thập phân bằng dấu chấm: `3.456`.
:::

## Lỗi hay gặp
Kéo thanh giữa mỗi khung để so bản sai (bên trái) với bản đã sửa (bên phải).

Đọc kỹ phần này: phần lớn lỗi của người mới với bài này nằm ở đây.

### 1. Viết `=+` thay vì `+=`: không báo lỗi nhưng sai kết quả
:::doi =+ và +=
int x = 10;
x [[=+]] 5;
Console.WriteLine(x);
KQ: 5
---
int x = 10;
x [[+=]] 5;
Console.WriteLine(x);
KQ: 15
:::
`=+ 5` được hiểu là "gán số dương 5". Rider không gạch đỏ, nên lỗi này rất khó thấy. Sửa: `x += 5;`.

### 2. Dùng `^` để tính lũy thừa
:::doi ^ không phải lũy thừa
Console.WriteLine(2 [[^]] 3);
KQ: 1
---
Console.WriteLine([[Math.Pow(2, 3)]]);
KQ: 8
:::
`Console.WriteLine(2 ^ 3);` in ra `1`, không phải `8`. Sửa: `Math.Pow(2, 3)`.

### 3. Cất kết quả `double` vào biến `int`
:::doi Kết quả Math.Pow cất vào int
[[int]] p = Math.Pow(2, 3);
Console.WriteLine(p);
LOI: Cannot implicitly convert type 'double' to 'int'
---
[[double]] p = Math.Pow(2, 3);
Console.WriteLine(p);
KQ: 8
:::
Rider báo: `Cannot implicitly convert type 'double' to 'int'`. Nghĩa là: "không tự đổi được kiểu `double` sang `int`" (vì đổi sẽ mất phần lẻ, máy không dám tự làm). Có hai cách sửa:
- Khai báo biến là `double`: `double p = Math.Pow(2, 3);` (nên dùng).
- Hoặc ép kiểu, nếu chắc chắn chỉ cần phần nguyên: `int p = (int)Math.Pow(2, 3);`.

Lỗi y hệt xảy ra với `int x = 5; x += 2.5;` vì kết quả `7.5` không cất được vào hộp `int`.

### 4. Viết thường `math` hoặc `sqrt`
:::doi math viết thường
Console.WriteLine([[math.sqrt]](16));
LOI: The name 'math' does not exist in the current context
---
Console.WriteLine([[Math.Sqrt]](16));
KQ: 4
:::
`math.sqrt(16)` báo lỗi `The name 'math' does not exist in the current context` ("không có cái tên 'math' ở đây"). C# phân biệt chữ hoa và chữ thường: phải là `Math.Sqrt`.

### 5. Gọi Math nhưng quên dùng kết quả
:::doi Tính xong nhưng không cất kết quả
int nhietDo = -5;
[[Math.Abs(nhietDo);]]
Console.WriteLine(nhietDo);
KQ: -5
---
int nhietDo = -5;
[[nhietDo =]] Math.Abs(nhietDo);
Console.WriteLine(nhietDo);
KQ: 5
:::
`Math.Abs` **không** sửa biến của bạn, nó chỉ trả lại một giá trị mới. Rider sẽ gạch chân để cảnh báo kết quả không được dùng. Sửa: `nhietDo = Math.Abs(nhietDo);`.

### 6. Bất ngờ vì `Math.Round(2.5)` ra `2`
:::doi Làm tròn 2.5
Console.WriteLine(Math.Round(2.5));
KQ: 2
---
Console.WriteLine(Math.Round(2.5[[, MidpointRounding.AwayFromZero]]));
KQ: 3
:::
Xem lại phần bẫy làm tròn ở trên. Dùng `MidpointRounding.AwayFromZero` nếu cần làm tròn kiểu ở trường.

### 7. `/=` với biến `int` làm mất phần lẻ
:::doi /= với biến int
[[int]] x = 7;
x /= 2;
Console.WriteLine(x);
KQ: 3
---
[[double]] x = 7;
x /= 2;
Console.WriteLine(x);
KQ: 3,5
:::
`int x = 7; x /= 2;` cho `3`. Cần phần lẻ thì dùng biến `double`.

### 8. Dùng `++` hoặc `+=` với biến chưa có giá trị
:::doi ++ với biến chưa có giá trị
int dem;
[[dem]]++;
Console.WriteLine(dem);
LOI: Use of unassigned local variable 'dem'
---
int dem[[ = 0]];
dem++;
Console.WriteLine(dem);
KQ: 1
:::
Rider báo: `Use of unassigned local variable 'dem'` ("dùng biến chưa được gán giá trị"). Hộp `dem` đang trống, máy không biết cộng 1 vào cái gì. Sửa: `int dem = 0;`.

## Tóm tắt bài học
```csharp
// Gan ket hop: phep toan dung TRUOC dau =
x += 5;   // x = x + 5
x -= 3;   // x = x - 3
x *= 2;   // x = x * 2
x /= 4;   // x = x / 4   (int thi bo phan le)
x %= 3;   // x = x % 3
x++;      // tang 1
x--;      // giam 1

// Thu vien Math (Sqrt, Pow, Round tra ve double)
Math.Sqrt(16)          // 4      can bac hai
Math.Pow(2, 10)        // 1024   luy thua
Math.Abs(-7)           // 7      tri tuyet doi
Math.Round(3.456, 2)   // 3.46   lam tron (2.5 -> 2!)
Math.Max(3, 9)         // 9
Math.Min(3, 9)         // 3
```
- `=` là **gán**: tính vế phải trước, cất vào vế trái, giá trị cũ mất.
- `x++` dùng giá trị cũ rồi mới tăng; `++x` tăng rồi mới dùng. Đứng một mình trên một dòng thì như nhau.
- Lệnh `Math` lồng nhau chạy từ trong ra ngoài. Kết quả phải được in ra hoặc cất vào biến.

## Tự kiểm tra
Tự trả lời ra giấy trước, rồi mới mở đáp án.

:::reveal Câu 1. Sau đoạn code `int y = 8; y -= 2; y *= 3; y %= 5;` thì y bằng bao nhiêu?
`8` → `6` → `18` → `18 % 5` = `3`. Vậy `y = 3`.
:::

:::reveal Câu 2. Sau `int k = 4; int m = k++;` thì k và m bằng bao nhiêu?
`k = 5`, `m = 4`. Dấu `++` đứng sau nên `m` nhận giá trị **cũ** của `k` (4), sau đó `k` mới tăng lên 5.
:::

:::reveal Câu 3. Dòng `int canh = Math.Sqrt(25);` có lỗi gì? Sửa thế nào?
`Math.Sqrt` trả lại kết quả kiểu `double`, không cất thẳng vào `int` được (lỗi `Cannot implicitly convert type 'double' to 'int'`). Sửa thành `double canh = Math.Sqrt(25);`, in ra `5`.
:::

:::reveal Câu 4. `Math.Round(4.5)` và `Math.Round(5.5)` ra bao nhiêu?
`4` và `6`. Cả hai đều nằm đúng giữa, nên C# chọn số **chẵn** gần nhất.
:::

:::reveal Câu 5. Viết 1 dòng tính khoảng cách giữa hai số a và b (luôn dương).
`int khoangCach = Math.Abs(a - b);`
:::

## Thử thay đổi trong Rider
1. Gõ đoạn code "ví tiền" ở Phần 2 vào Rider, chạy thử. Sau đó đổi một dòng `-=` thành `=-` và chạy lại: kết quả thay đổi thế nào? Vì sao Rider không báo lỗi?
2. Gõ `Console.WriteLine(Math.` rồi dừng lại, xem danh sách gợi ý của Rider. Tìm thử `Math.Floor` và `Math.Ceiling`, gọi với `3.5` và `-3.5`.
3. Viết `int z = Math.Pow(2, 5);`, đọc thông báo lỗi Rider hiện ra khi rê chuột vào chỗ gạch đỏ, rồi sửa theo hai cách ở lỗi số 3.
4. Thử `Console.WriteLine(Math.Sqrt(-9));` và xem chữ gì in ra.
