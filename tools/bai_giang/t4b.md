--- THEORY t4b | TryParse và định dạng số
## Bạn sẽ học được gì
- Đọc số người dùng gõ mà **không làm chương trình sập** khi họ gõ sai, bằng `int.TryParse`.
- In số đẹp: giữ 2 chữ số lẻ, có dấu phân cách hàng nghìn, phần trăm, căn lề cột.

:::note Bạn cần biết trước
`Console.ReadLine()` và `int.Parse` (bài trước), kiểu `bool` (Level 2).
:::

## 1. Vấn đề: Parse làm sập chương trình
Ở bài trước, nếu người dùng gõ `abc` khi chương trình chờ một con số, `int.Parse("abc")` sẽ làm chương trình **dừng vì lỗi** (gọi là **crash**): hiện thông báo đỏ, các dòng phía sau không chạy nữa. Người dùng thật gõ sai rất thường xuyên, nên ta cần cách an toàn hơn.

## 2. TryParse: thử đổi, không được thì báo
`int.TryParse` có nghĩa "**thử** đọc hiểu". Nó làm hai việc cùng lúc:
- Trả lại `true` (được) hoặc `false` (không được).
- Nếu được, cất con số vào một biến bạn đưa cho nó. Nếu không được, biến đó nhận `0`.

```csharp
bool ok1 = int.TryParse("12", out int a);
Console.WriteLine($"{ok1} {a}");   // True 12

bool ok2 = int.TryParse("abc", out int b);
Console.WriteLine($"{ok2} {b}");   // False 0
```
:::fig Hình 1. Parse và TryParse khi gặp chữ "abc"
{{tryparse}}
:::

### Đọc từng phần của dòng TryParse
`bool ok1 = int.TryParse("12", out int a);`
- `"12"`: chuỗi cần đổi (thường là `Console.ReadLine()`).
- `out int a`: tạo luôn biến `a` kiểu `int` để **nhận** con số. Chữ `out` nghĩa là "biến này để TryParse ghi kết quả ra". Bạn chỉ cần nhớ mẫu `out int tenBien`.
- `bool ok1`: cất câu trả lời `true` / `false`.

Dùng với dữ liệu người dùng gõ:
```csharp
Console.Write("Nhap tuoi: ");
bool hopLe = int.TryParse(Console.ReadLine(), out int tuoi);
Console.WriteLine($"Hop le: {hopLe}, tuoi = {tuoi}");
```
Gõ `25` → `Hop le: True, tuoi = 25`. Gõ `abc` → `Hop le: False, tuoi = 0`, và chương trình **vẫn chạy tiếp**.

Bấm các nút để so hai lần chạy, một lần gõ đúng và một lần gõ sai:

:::chay TryParse khi gõ đúng và khi gõ sai
@@CHON: Thử gõ
@@IN: ⟦25|abc⟧
Console.Write("Nhap tuoi: ");
bool hopLe = int.TryParse(Console.ReadLine(), out int tuoi);
Console.WriteLine($"Hop le: {hopLe}, tuoi = {tuoi}");
:::

Ở Level 5 (rẽ nhánh) bạn sẽ dùng `true` / `false` này để chương trình tự chọn: hợp lệ thì tính tiếp, không hợp lệ thì báo "Ban nhap sai".

Với số lẻ, dùng `double.TryParse(..., out double x)` y như vậy.

## 3. Định dạng số khi in
Kết quả như `28.274333882308138` khó đọc. Trong chuỗi `$"..."`, sau tên biến bạn có thể thêm **dấu hai chấm và mã định dạng** để bảo máy in thế nào:
```csharp
double p = 1234567.891;
Console.WriteLine($"{p:F2}");    // 1234567.89  (2 chu so le)
Console.WriteLine($"{p:N0}");    // 1,234,568   (phan cach hang nghin)
Console.WriteLine($"{0.256:P1}");// 25.6% (tuy may: 25,6 %)
Console.WriteLine($"[{42,5}]");  // [   42]  can phai 5 o
Console.WriteLine($"[{42,-5}]"); // [42   ]  can trai
```
:::fig Hình 2. Các mã định dạng hay dùng
{{fmt}}
:::

| Mã | Ý nghĩa | Ví dụ |
|---|---|---|
| `F` + số | số chữ số sau dấu thập phân (có làm tròn) | `{12.3456:F1}` → `12.3` |
| `N` + số | như F, thêm dấu phân cách hàng nghìn | `{1500000:N0}` → `1,500,000` |
| `P` + số | nhân 100 và thêm dấu % | `{0.5:P0}` → `50%` |
| `D` + số | số nguyên, thêm số 0 phía trước cho đủ độ dài | `{3:D2}` → `03` |
| `,` + số | chiếm đủ số ô, căn phải (số âm: căn trái) | `{42,5}` → `   42` |

Định dạng **chỉ đổi cách in**, giá trị trong biến vẫn giữ nguyên đầy đủ.

:::note Máy tiếng Việt in khác một chút
Cách hiển thị số phụ thuộc cài đặt vùng (Region) của Windows: máy đặt vùng Việt Nam sẽ in `1.234.568` và `3,5` thay cho `1,234,568` và `3.5`. Cả hai đều đúng; khi so kết quả, dashboard bỏ qua khác biệt này.
:::

### Căn cột cho bảng
`{giaTri,8}` giúp các cột thẳng hàng dù số dài ngắn khác nhau:
```csharp
Console.WriteLine($"{"Mon",-10}{"Gia",8}");
Console.WriteLine($"{"Pho",-10}{45000,8}");
Console.WriteLine($"{"Banh mi",-10}{20000,8}");
```
:::reveal Xem kết quả
```text
Mon            Gia
Pho          45000
Banh mi      20000
```
Tên món chiếm 10 ô căn trái, giá chiếm 8 ô căn phải.
:::

## Lỗi hay gặp
Kéo thanh giữa mỗi khung để so bản sai (bên trái) với bản đã sửa (bên phải).

### 1. Quên chữ `out`
:::doi Thiếu chữ out
string s = "25";
int.TryParse(s, [[int so]]);
Console.WriteLine(so);
LOI: Invalid expression term 'int'
---
string s = "25";
int.TryParse(s, [[out]] int so);
Console.WriteLine(so);
KQ: 25
:::
`int.TryParse(s, int so)` → Rider báo lỗi. Phải là `out int so`.

### 2. Dùng số sau TryParse mà không xem kết quả true/false
:::doi Không xem TryParse báo true hay false
string s = "abc";
int.TryParse(s, out int so);
Console.WriteLine(so * 2);
KQ: 0
---
string s = "abc";
[[bool ok =]] int.TryParse(s, out int so);
Console.WriteLine($"Doc duoc so khong? {ok}");
KQ: Doc duoc so khong? False
:::
Nếu người dùng gõ sai, biến nhận `0`. Chương trình không sập nhưng có thể tính ra kết quả vô nghĩa. Level 5 sẽ dạy cách kiểm tra `true` / `false` trước khi dùng.

### 3. Viết mã định dạng ngoài ngoặc nhọn
:::doi Mã định dạng nằm ngoài ngoặc nhọn
double p = 1234567.891;
Console.WriteLine($"{p}[[:F2]]");
KQ: 1234567,891:F2
---
double p = 1234567.891;
Console.WriteLine($"{p[[:F2]]}");
KQ: 1234567,89
:::
`$"{p}:F2"` in ra `1234567.891:F2`. Mã phải nằm **trong** `{ }`, ngay sau tên biến: `$"{p:F2}"`.

### 4. Quên dấu `$`
:::doi Thiếu dấu $
double p = 1234567.891;
Console.WriteLine([["]]{p:F2}");
KQ: {p:F2}
---
double p = 1234567.891;
Console.WriteLine([[$]]"{p:F2}");
KQ: 1234567,89
:::
`"{p:F2}"` không có `$` thì in nguyên chữ `{p:F2}`.

## Tóm tắt bài học
```csharp
bool ok = int.TryParse(Console.ReadLine(), out int so);  // khong crash
double x = 3.14159;
Console.WriteLine($"{x:F2}");      // 3.14
Console.WriteLine($"{1500000:N0}"); // 1,500,000
Console.WriteLine($"{0.5:P0}");     // 50%
Console.WriteLine($"[{7,4}]");      // [   7]
```

## Tự kiểm tra
:::reveal Câu 1. int.TryParse("3.5", out int n) trả lại gì, n bằng mấy?
`false`, `n = 0`. `"3.5"` không phải số nguyên.
:::

:::reveal Câu 2. In double gia = 12.5; thành 12.50 thế nào?
`Console.WriteLine($"{gia:F2}");`
:::

:::reveal Câu 3. {0.075:P1} in ra gì?
`7.5%` (tùy cài đặt máy có thể là `7.5 %` hoặc `7,5%`).
:::

## Thử thay đổi trong Rider
1. Viết chương trình hỏi tuổi bằng `TryParse`, chạy và thử gõ `abc`, `25`, `2.5`.
2. In `Math.PI` với `F0`, `F2`, `F5` để thấy số chữ số thay đổi.
3. In bảng 3 món ăn và giá, căn cột bằng `,-10` và `,8`.
