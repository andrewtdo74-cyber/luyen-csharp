--- THEORY t8b | char và StringBuilder
## Bạn sẽ học được gì
- Kiểu `char`: **một** ký tự, viết trong nháy đơn.
- Hỏi một ký tự: có phải chữ số? chữ cái? chữ hoa? khoảng trắng?
- Ký tự thực chất là **một con số** (mã ký tự).
- `StringBuilder`: cách ghép chuỗi nhiều lần cho nhanh.

:::note Bạn cần biết trước
Phương thức của string (bài trước), vòng lặp `for` và `foreach`.
:::

## 1. char là gì?
`char` (viết tắt của *character* = ký tự) chứa **đúng một** ký tự: một chữ, một số, một dấu câu, hay khoảng trắng.
```csharp
char ch = 'a';
char so = '5';
char cach = ' ';
```
Luôn dùng **nháy đơn** `' '`. Phím nháy đơn nằm bên trái phím **Enter** (không giữ Shift).

:::fig Hình 1. 'a' là một char; "a" là một string chỉ có một ký tự
{{charstr}}
:::

Khi duyệt một chuỗi bằng `foreach`, mỗi phần tử là một `char`:
```csharp
foreach (char c in "Hi!")
    Console.WriteLine(c);
```

## 2. Hỏi về một ký tự
Lớp `char` có sẵn các câu hỏi, trả lời `True` hoặc `False`:

| Viết | Hỏi gì | Ví dụ → kết quả |
|---|---|---|
| `char.IsDigit(c)` | có phải chữ số 0–9? | `'5'` → `True` |
| `char.IsLetter(c)` | có phải chữ cái? | `'a'` → `True` |
| `char.IsUpper(c)` | có phải chữ **hoa**? | `'A'` → `True` |
| `char.IsLower(c)` | có phải chữ **thường**? | `'A'` → `False` |
| `char.IsWhiteSpace(c)` | có phải khoảng trắng? | `' '` → `True` |
| `char.ToUpper(c)` | đổi sang hoa | `'a'` → `'A'` |
| `char.ToLower(c)` | đổi sang thường | `'B'` → `'b'` |

Chú ý cách viết: `char.IsDigit(c)`, **không phải** `c.IsDigit()`.

Ví dụ: đếm chữ số trong một câu.
```csharp
int dem = 0;
foreach (char c in "Hoc C# 2024")
{
    if (char.IsDigit(c)) dem++;
}
Console.WriteLine(dem);   // 4
```

## 3. Ký tự là một con số
Máy tính chỉ hiểu số. Mỗi ký tự được gán một **mã số**: `'A'` là 65, `'B'` là 66, `'a'` là 97, `'0'` là 48.
```csharp
int code = (int)'A';          // 65
char next = (char)('A' + 1);  // 'B'
```
- `(int)'A'` đổi ký tự sang mã số.
- `(char)66` đổi mã số về ký tự.

:::fig Hình 2. Các chữ cái có mã liên tiếp nhau
{{ma}}
:::

Nhờ vậy bạn có thể "cộng" ký tự để đi tới chữ kế tiếp, ví dụ in A đến E:
```csharp
for (char c = 'A'; c <= 'E'; c++)
    Console.Write(c);   // ABCDE
```

:::warn Bẫy: 'A' + 1 không phải 'B'
`Console.WriteLine('A' + 1);` in ra **66**, không phải `B`. Cộng char với số cho ra `int`. Muốn ký tự thì ép lại: `(char)('A' + 1)`.
:::

## 4. Vì sao cần StringBuilder?
Nhớ bài trước: chuỗi **bất biến**. Mỗi lần `s = s + "x"`, máy tạo một chuỗi **mới** và chép toàn bộ chuỗi cũ sang. Ghép 10 lần thì không sao, ghép 100 000 lần trong vòng lặp thì rất chậm.

Ví von: chuỗi giống **tờ giấy đã in**. Muốn thêm chữ phải in lại tờ mới. `StringBuilder` giống **tờ nháp viết bút chì**: cứ viết thêm vào, xong mới in ra bản chính một lần.

:::fig Hình 3. Ghép bằng + tạo chuỗi mới mỗi lần; StringBuilder ghi thêm vào một chỗ
{{sb}}
:::

## 5. Dùng StringBuilder
```csharp
using System.Text;   // dong dau file

var sb = new StringBuilder();
for (int i = 0; i < 5; i++)
{
    sb.Append(i);
    sb.Append(',');
}
sb.Length--;                     // bo dau phay cuoi
string result = sb.ToString();   // "0,1,2,3,4"
Console.WriteLine(result);
```
Từng bước:
1. `using System.Text;` ở **đầu file**: báo cho C# biết bạn dùng đồ trong "ngăn" `System.Text`. Thiếu dòng này sẽ lỗi.
2. `new StringBuilder()`: tạo tờ nháp trống. `var` để C# tự đoán kiểu.
3. `sb.Append(...)`: *append* = nối thêm vào cuối. Nhận số, chữ, ký tự đều được. Có thể viết nối: `sb.Append(i).Append(',');`.
4. `sb.Length--`: bớt 1 ký tự cuối (dấu phẩy thừa). Khác với string, `Length` của StringBuilder **sửa được**.
5. `sb.ToString()`: "in ra bản chính", lấy về một `string`.

Vài thao tác khác: `sb.Insert(0, "x")` chèn vào vị trí 0, `sb.Replace("a", "b")` thay thế, `sb.AppendLine("...")` nối thêm rồi xuống dòng.

:::tip Khi nào dùng?
Ghép vài lần: dùng `+` hoặc `$"..."` cho dễ đọc. Ghép **trong vòng lặp** nhiều lần: dùng `StringBuilder`.
:::

## Lỗi hay gặp
Kéo thanh giữa mỗi khung để so bản sai (bên trái) với bản đã sửa (bên phải).

### 1. Dùng nháy kép cho char
:::doi Nháy kép cho char
char dau = [["x"]];
Console.WriteLine(dau);
LOI: Cannot implicitly convert type 'string' to 'char'
---
char dau = [['x']];
Console.WriteLine(dau);
KQ: x
:::
`char c = "a";` → **CS0029**: *Cannot implicitly convert type 'string' to 'char'* ("không tự đổi string sang char được"). Dùng `'a'`.

### 2. Quên using System.Text
:::doi Thiếu using System.Text
[[ ]]
var sb = new StringBuilder();
sb.Append("Xin chao");
Console.WriteLine(sb);
LOI: The type or namespace name 'StringBuilder' could not be found
---
[[using System.Text;]]
var sb = new StringBuilder();
sb.Append("Xin chao");
Console.WriteLine(sb);
KQ: Xin chao
:::
Rider gạch đỏ `StringBuilder` và báo **CS0246**: *The type or namespace name 'StringBuilder' could not be found* ("không tìm thấy kiểu StringBuilder"). Thêm `using System.Text;` ở đầu file, hoặc đặt con trỏ vào chữ đỏ, nhấn **Alt + Enter** để Rider tự thêm.

### 3. In StringBuilder quên ToString khi cần string
:::doi Cất StringBuilder vào biến string
@@ using System.Text;
var sb = new StringBuilder("abc");
string r = [[sb]];
Console.WriteLine(r);
LOI: Cannot implicitly convert type 'System.Text.StringBuilder' to 'string'
---
@@ using System.Text;
var sb = new StringBuilder("abc");
string r = [[sb.ToString()]];
Console.WriteLine(r);
KQ: abc
:::
`string r = sb;` → lỗi **CS0029**. Viết `string r = sb.ToString();`. (In thẳng `Console.WriteLine(sb)` thì vẫn được.)

### 4. Cộng char ra số
:::doi Cộng hai char
Console.WriteLine([['b' + 'c']]);
KQ: 197
---
Console.WriteLine([["" +]] 'b' + 'c');
KQ: bc
:::
`'b' + 'c'` là **197** (98 + 99), không phải `"bc"`. Muốn ghép thành chữ, có ít nhất một bên là string: `"" + 'b' + 'c'`.

## Tóm tắt bài học
```csharp
char ch = 'a';
char.IsDigit('5')     // true
char.IsLetter(ch)     // true
char.IsUpper('A')     // true
char.ToUpper(ch)      // 'A'
char.IsWhiteSpace(' ')// true
int code = (int)'A';  // 65
char next = (char)('A' + 1); // 'B'
```
```csharp
using System.Text;

var sb = new StringBuilder();
for (int i = 0; i < 5; i++)
    sb.Append(i).Append(',');
sb.Length--;              // bo dau phay cuoi
string result = sb.ToString(); // "0,1,2,3,4"
```

## Tự kiểm tra
:::reveal Câu 1. char.IsLetter('7') và char.IsDigit('7') lần lượt là gì?
`False` và `True`.
:::

:::reveal Câu 2. (int)'C' bằng bao nhiêu, biết 'A' là 65?
`67`.
:::

:::reveal Câu 3. Đảo ngược chuỗi bằng vòng lặp: string r = ""; foreach (char c in "Hello") r = c + r; cho ra gì?
`"olleH"`. Mỗi ký tự mới được đặt lên **đầu**.
:::

## Thử thay đổi trong Rider
1. Đếm số chữ hoa, chữ thường và chữ số trong câu bạn nhập.
2. In bảng chữ cái từ `'a'` tới `'z'` bằng vòng `for` với biến `char`.
3. Dùng `StringBuilder` tạo chuỗi `"1-2-3-...-10"`, rồi bỏ dấu `-` thừa ở cuối.
