--- THEORY t8a | Phương thức của string
## Bạn sẽ học được gì
- Chuỗi (string) thực ra là một **dãy ký tự** có chỉ số, giống mảng.
- Các "công cụ" có sẵn để xử lý chuỗi: cắt khoảng trắng, đổi hoa thường, tìm, thay, cắt đoạn, tách.
- Điều quan trọng nhất: chuỗi **không bao giờ bị sửa**, mọi công cụ đều **trả về chuỗi mới**.
- So sánh hai chuỗi, có và không phân biệt hoa thường.

:::note Bạn cần biết trước
Biến `string` (Level 2), mảng và `foreach` (Level 7).
:::

## 1. Chuỗi là một dãy ký tự
Chuỗi `"Hello"` giống một mảng 5 ngăn, mỗi ngăn chứa **một ký tự** (`char`):

:::fig Hình 1. Chuỗi cũng có chỉ số từ 0 và có Length
{{day}}
:::

```csharp
string s = "Hello";
Console.WriteLine(s.Length);   // 5
Console.WriteLine(s[0]);       // H
Console.WriteLine(s[4]);       // o
```
Bạn cũng duyệt được từng ký tự bằng `foreach (char c in s)`. Khoảng trắng cũng là một ký tự và cũng được đếm.

## 2. Phương thức là gì?
**Phương thức** (method) là một "nút bấm" có sẵn gắn với chuỗi. Viết: tên chuỗi, **dấu chấm**, tên phương thức, **cặp ngoặc** `()`:
```csharp
s.ToUpper()
```
Đọc là: "lấy chuỗi `s`, bấm nút **ToUpper** (viết hoa)". Trong ngoặc có thể có thông tin thêm, ví dụ `s.Contains("ell")`.

Sau dấu chấm, Rider hiện danh sách mọi phương thức. Gõ vài chữ đầu rồi nhấn **Enter** để chọn.

## 3. Quy tắc vàng: chuỗi không bị sửa
```csharp
string t = "Hello";
t.ToUpper();
Console.WriteLine(t);   // Hello  (khong doi!)
```
Tại sao? Chuỗi trong C# là **bất biến** (immutable = không thay đổi được). `ToUpper()` **không sửa** `t`, nó tạo ra một chuỗi **mới** `"HELLO"` rồi trả về. Dòng trên không cất chuỗi mới vào đâu, nên nó bị bỏ đi.

Muốn giữ kết quả, phải **gán lại**:
```csharp
t = t.ToUpper();
Console.WriteLine(t);   // HELLO
```

:::fig Hình 2. ToUpper tạo chuỗi mới; chuỗi cũ giữ nguyên
{{batbien}}
:::

:::key Nhớ câu này
Mọi phương thức của string đều **trả về chuỗi mới**. Không gán thì coi như chưa làm gì.
:::

## 4. Các phương thức hay dùng
Dùng chuỗi mẫu `s = "  Hello CSharp  "` (có 2 khoảng trắng ở đầu và 2 ở cuối, `Length` là 16).

| Viết | Kết quả | Ý nghĩa |
|---|---|---|
| `s.Trim()` | `"Hello CSharp"` | bỏ khoảng trắng **hai đầu** (trim = cắt tỉa) |
| `s.ToUpper()` | `"  HELLO CSHARP  "` | viết **hoa** hết |
| `s.ToLower()` | `"  hello csharp  "` | viết **thường** hết |
| `s.Contains("CSharp")` | `True` | có chứa đoạn này không? |
| `s.StartsWith("  He")` | `True` | có **bắt đầu** bằng…? |
| `s.EndsWith("p  ")` | `True` | có **kết thúc** bằng…? |
| `s.IndexOf("C")` | `8` | vị trí xuất hiện đầu tiên, `-1` nếu không có |
| `s.Replace("Hello", "Hi")` | `"  Hi CSharp  "` | thay đoạn này bằng đoạn kia |
| `s.Substring(2, 5)` | `"Hello"` | cắt **5** ký tự, bắt đầu từ vị trí **2** |

Ghi chú:
- `Contains`, `IndexOf`, `Replace`, `StartsWith` đều **phân biệt hoa thường**: `s.Contains("csharp")` là `False`.
- `Substring(vị trí)` chỉ có một số thì cắt từ vị trí đó **đến hết**: `"Xin chao".Substring(4)` là `"chao"`.
- Các phương thức trả về `True/False` rất hợp để đặt trong `if`.

:::fig Hình 3. Substring(2, 5): bắt đầu ở ô 2, lấy 5 ô
{{sub}}
:::

:::reveal Đoán trước: "Xin chao".IndexOf("chao") bằng bao nhiêu?
`4`. Đếm từ 0: X=0, i=1, n=2, khoảng trắng=3, c=4.
:::

## 5. Nối nhiều phương thức
Vì mỗi phương thức trả về chuỗi mới, bạn có thể bấm tiếp nút khác ngay sau:
```csharp
string ten = "  nguyen AN  ";
string sach = ten.Trim().ToLower();
Console.WriteLine(sach);   // nguyen an
```
Đọc từ trái sang phải: cắt khoảng trắng, **rồi** viết thường.

## 6. Tách và ghép: Split, Join
`Split` (tách) cắt một chuỗi thành **mảng** các chuỗi nhỏ, tại ký tự bạn chỉ định:
```csharp
string csv = "an,binh,chi";
string[] parts = csv.Split(',');
Console.WriteLine(parts.Length);   // 3
Console.WriteLine(parts[1]);       // binh
```
Chú ý `','` dùng **nháy đơn**, vì đó là một ký tự `char`.

`string.Join` làm ngược lại: ghép mảng thành một chuỗi:
```csharp
string joined = string.Join(" - ", parts);   // "an - binh - chi"
```

## 7. So sánh hai chuỗi
```csharp
Console.WriteLine("abc" == "abc");   // True
Console.WriteLine("Abc" == "abc");   // False (khac hoa thuong)
```
`==` so sánh **nội dung**, và phân biệt hoa thường. Muốn **không** phân biệt (ví dụ người dùng gõ "YES" hay "yes" đều được):
```csharp
bool giong = string.Equals(a, b, StringComparison.OrdinalIgnoreCase);
```
*ignore case* = bỏ qua hoa thường. Cách đơn giản hơn: `a.ToLower() == b.ToLower()`.

## Lỗi hay gặp
Kéo thanh giữa mỗi khung để so bản sai (bên trái) với bản đã sửa (bên phải).

### 1. Gọi phương thức mà không gán lại
:::doi Trim() mà không gán lại
string ten = "   An   ";
[[ten.Trim();]]
Console.WriteLine($"({ten})");
KQ: (   An   )
---
string ten = "   An   ";
[[ten = ]]ten.Trim();
Console.WriteLine($"({ten})");
KQ: (An)
:::
`ten.Trim();` rồi in `ten` → vẫn còn khoảng trắng. Phải viết `ten = ten.Trim();`.

### 2. Sửa một ký tự bằng s[0] = ...
:::doi Sửa một ký tự của chuỗi
string s = "abc";
[[s⟧⟦[0] = 'X';]]
Console.WriteLine(s);
LOI: Property or indexer 'string.this[int]' cannot be assigned to -- it is read only
---
string s = "abc";
[[s = "X" + s.Substring(1);]]
Console.WriteLine(s);
KQ: Xbc
:::
Rider báo **CS0200**: *Property or indexer 'string.this[int]' cannot be assigned to — it is read only* ("chỉ đọc, không gán được"). Chuỗi bất biến. Muốn đổi, tạo chuỗi mới, ví dụ `s = "X" + s.Substring(1);`.

### 3. Substring vượt quá độ dài
:::doi Substring lấy quá độ dài
Console.WriteLine("abc".Substring(1, [[5]]));
NGOAILE: ArgumentOutOfRangeException: Index and length must refer to a location within the string.
---
Console.WriteLine("abc".Substring(1, [[2]]));
KQ: bc
:::
`"abc".Substring(1, 5)` → khi chạy báo:
Dịch: "Vị trí và độ dài phải nằm trong chuỗi". Từ vị trí 1 chỉ còn 2 ký tự, không lấy được 5.

### 4. Nhầm nháy đơn và nháy kép
:::doi char dùng nháy kép
char c = [["a"]];
Console.WriteLine(c);
LOI: Cannot implicitly convert type 'string' to 'char'
---
char c = [['a']];
Console.WriteLine(c);
KQ: a
:::
`char c = "a";` → **CS0029**: *Cannot implicitly convert type 'string' to 'char'*. Một ký tự `char` dùng `'a'`, chuỗi dùng `"a"`.

### 5. Quên ngoặc ()
:::doi Quên () sau ToUpper
string s = "abc";
Console.WriteLine(s.ToUpper[[ ]]);
LOI: Argument 1: cannot convert from 'method group' to 'bool'
---
string s = "abc";
Console.WriteLine(s.ToUpper[[()]]);
KQ: ABC
:::
`s.ToUpper` không có `()` thì chưa "bấm nút", Rider báo lỗi. Riêng `Length` **không** có ngoặc.

## Tóm tắt bài học
```csharp
string s = "  Hello CSharp  ";
s.Length              // 16
s.Trim()              // "Hello CSharp"
s.ToUpper()           // "  HELLO CSHARP  "
s.Contains("CSharp")  // true
s.Replace("Hello", "Hi")
s.IndexOf("C")        // 8
s.Substring(2, 5)     // "Hello"  (tu vi tri 2, lay 5 ky tu)
s.StartsWith("  He")  // true

string csv = "an,binh,chi";
string[] parts = csv.Split(',');     // ["an","binh","chi"]
string joined = string.Join(" - ", parts); // "an - binh - chi"

char c = s[2];        // 'H' - truy cap tung ky tu
```
- Chuỗi **bất biến**: luôn gán lại kết quả.
- `==` so sánh nội dung, có phân biệt hoa thường.

## Tự kiểm tra
:::reveal Câu 1. string a = "Rider"; a.ToLower(); Console.WriteLine(a); in ra gì?
`Rider`. Không gán lại nên `a` không đổi.
:::

:::reveal Câu 2. "Hoc CSharp".Substring(4, 1) là gì?
`"C"` (vị trí 4, lấy 1 ký tự).
:::

:::reveal Câu 3. "1/2/2025".Split('/') cho mảng có mấy phần tử? Phần tử cuối là gì?
3 phần tử: `"1"`, `"2"`, `"2025"`. Phần tử cuối là `"2025"` (vẫn là chuỗi, muốn số thì `int.Parse`).
:::

## Thử thay đổi trong Rider
1. Nhập tên bằng `Console.ReadLine()`, in ra tên đã `Trim()` và viết hoa.
2. Đếm xem chuỗi có bao nhiêu chữ `a` bằng `foreach (char c in s)`.
3. Hỏi "Ban co muon tiep tuc?" và chấp nhận cả `yes`, `YES`, `Yes`.
