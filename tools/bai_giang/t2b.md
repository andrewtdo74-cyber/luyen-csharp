--- LESSON t2b | Ghép biến vào câu, var và const
VIDEO: https://youtu.be/dp57TF9fg_M
## Bạn sẽ học được gì
- In câu có chứa giá trị biến, ví dụ `Sach: Clean Code - con 3 ban`.
- Dùng cách viết `$"...{bien}..."` (string interpolation) và cách nối bằng dấu `+`.
- Tránh bẫy nối chuỗi với số.
- Dùng `var` (máy tự đoán kiểu) và `const` (hằng số không đổi).

:::note Bạn cần biết trước
Biến, kiểu `int` / `string` / `double`, và cách in biến (bài "Biến — chiếc hộp có tên").
:::

## 1. Vấn đề: muốn in chữ và biến trên cùng một câu
Bạn có hai biến:
```csharp
string tenSach = "Clean Code";
int soBan = 3;
```
và muốn in ra câu `Sach: Clean Code - con 3 ban`. Nếu viết `Console.WriteLine("Sach: tenSach - con soBan ban");` thì máy in **y nguyên** chữ `tenSach` và `soBan`, vì chúng nằm trong nháy kép. Cần một cách để nói với máy: "chỗ này hãy thay bằng giá trị của biến".

## 2. Cách 1 (nên dùng): `$"...{bien}..."`
```csharp
string tenSach = "Clean Code";
int soBan = 3;
Console.WriteLine($"Sach: {tenSach} - con {soBan} ban");
```
:::reveal Xem kết quả
```text
Sach: Clean Code - con 3 ban
```
:::

Hai quy tắc:
- Đặt dấu `$` **ngay trước** dấu nháy mở, không có khoảng trắng: `$"`.
- Viết tên biến trong cặp ngoặc nhọn `{ }`. Máy sẽ thay `{tenSach}` bằng giá trị của `tenSach`.

:::fig Hình 1. Chuỗi có $ là một "mẫu câu" có lỗ trống, máy điền giá trị biến vào
{{fill}}
:::

Bấm từng bước để xem máy điền giá trị vào từng chỗ trống:

:::chay Điền biến vào câu
string tenSach = "Clean Code";
int soBan = 3;
Console.WriteLine($"Sach: {tenSach} - con {soBan} ban");
Console.WriteLine($"Gap doi: {soBan * 2}");
Console.WriteLine($"Van con {soBan}");   //? Phép nhân ở dòng trên chỉ dùng để in, hộp `soBan` không đổi.
:::

Cách viết này gọi là **string interpolation** (tạm dịch: chèn biến vào chuỗi). Dấu ngoặc nhọn `{` `}` gõ bằng **Shift + [** và **Shift + ]** (hai phím bên phải chữ P).

### Trong `{ }` viết được cả phép tính
```csharp
int soBan = 3;
Console.WriteLine($"Gap doi: {soBan * 2}");    // Gap doi: 6
Console.WriteLine($"Them 1 cuon: {soBan + 1}"); // Them 1 cuon: 4
```
Máy tính phần trong `{ }` trước, rồi mới điền kết quả vào câu. Biến `soBan` vẫn giữ nguyên là 3, phép tính chỉ dùng để in.

## 3. Cách 2: nối chuỗi bằng dấu `+`
Với chuỗi, dấu `+` có nghĩa là **nối** (dán liền hai đoạn chữ):
```csharp
Console.WriteLine("Sach: " + tenSach + " - con " + soBan + " ban");
```
Kết quả giống hệt cách 1, nhưng nhiều dấu nháy và dấu `+` nên khó đọc, dễ quên dấu cách. Bạn sẽ gặp cách này trong code của người khác, nên cần đọc hiểu được. Khi tự viết, hãy ưu tiên `$"..."`.

:::warn Bẫy: chữ + số + số
`Console.WriteLine("Tuoi: " + 20 + 5);` không in `Tuoi: 25` mà in `Tuoi: 205`.
:::

:::fig Hình 2. Máy nối từ trái sang phải, nên 20 và 5 không được cộng với nhau
{{plus}}
:::

Khi gặp `"Tuoi: " + 20`, máy thấy một bên là chữ nên **nối** thành chữ `"Tuoi: 20"`. Rồi `"Tuoi: 20" + 5` lại là chữ + số, nên nối tiếp thành `"Tuoi: 205"`. Muốn cộng số trước, dùng `$"Tuoi: {20 + 5}"`, hoặc đặt phép cộng trong ngoặc: `"Tuoi: " + (20 + 5)`.

## 4. `var`: để máy tự đoán kiểu
```csharp
var thanhPho = "Ha Noi";  // may doan: string
var soLuong = 10;         // may doan: int
var gia = 19.5;           // may doan: double
```
Thay vì ghi kiểu, bạn viết `var`. Máy nhìn giá trị bên phải dấu `=` để đoán kiểu. Sau khi đoán, biến vẫn có kiểu cố định như bình thường: `soLuong` là `int`, không cất chữ vào được.

`var` bắt buộc phải có giá trị ngay lúc tạo. Viết `var x;` thì máy không có gì để đoán, Rider báo lỗi `Implicitly-typed variables must be initialized` ("biến dùng var phải được gán giá trị ngay").

Khi mới học, ghi rõ kiểu (`int`, `string`...) giúp bạn nhớ kiểu tốt hơn. Nhưng bạn sẽ gặp `var` rất nhiều trong code thật.

## 5. `const`: hằng số, không bao giờ đổi
```csharp
const double Pi = 3.14;
const int SoNgayTrongTuan = 7;
// Pi = 3;   -> loi, khong chay duoc
```
`const` đặt trước kiểu biến biến nó thành **hằng số**: tạo xong là khóa lại, không gán lại được. Thử gán lại, Rider báo `The left-hand side of an assignment must be a variable...` ("bên trái dấu = phải là biến", vì hằng số không còn là biến).

:::fig Hình 3. var và const
{{varconst}}
:::

Dùng `const` cho những giá trị biết chắc không đổi: số ngày trong tuần, giá vé cố định, số π. Tên hằng số thường viết hoa chữ đầu mỗi từ: `Pi`, `SoNgayTrongTuan`.

## Lỗi hay gặp
Kéo thanh giữa mỗi khung để so bản sai (bên trái) với bản đã sửa (bên phải).

### 1. Quên dấu `$`
:::doi Thiếu dấu $
string tenSach = "Clean Code";
Console.WriteLine([["]]Sach: {tenSach}");
KQ: Sach: {tenSach}
---
string tenSach = "Clean Code";
Console.WriteLine([[$]]"Sach: {tenSach}");
KQ: Sach: Clean Code
:::
`Console.WriteLine("Sach: {tenSach}");` → không báo lỗi, nhưng in ra đúng chữ `Sach: {tenSach}`. Thêm `$` trước dấu nháy mở.

### 2. Đặt `$` sai chỗ
:::doi $ nằm bên trong dấu nháy
string tenSach = "Clean Code";
Console.WriteLine("[[$]]Sach: {tenSach}");
KQ: $Sach: {tenSach}
---
string tenSach = "Clean Code";
Console.WriteLine([[$]]"Sach: {tenSach}");
KQ: Sach: Clean Code
:::
`$` phải đứng **sát** dấu nháy mở: `$"..."`. Viết `"$..."` thì `$` chỉ là một ký tự bình thường trong chuỗi, máy in ra dấu `$` và không thay biến.

### 3. Dùng ngoặc tròn thay ngoặc nhọn
:::doi Ngoặc tròn thay vì ngoặc nhọn
string tenSach = "Clean Code";
Console.WriteLine($"Sach: [[(]]tenSach[[)]]");
KQ: Sach: (tenSach)
---
string tenSach = "Clean Code";
Console.WriteLine($"Sach: [[{]]tenSach[[}]]");
KQ: Sach: Clean Code
:::
`$"Sach: (tenSach)"` in ra `Sach: (tenSach)`. Biến phải nằm trong ngoặc **nhọn** `{ }`.

### 4. Quên dấu cách khi nối bằng `+`
:::doi Thiếu dấu cách trong chuỗi
string tenSach = "Clean Code";
Console.WriteLine("Sach:[[]]" + tenSach);
KQ: Sach:Clean Code
---
string tenSach = "Clean Code";
Console.WriteLine("Sach:[[ ]]" + tenSach);
KQ: Sach: Clean Code
:::
`"Sach:" + tenSach` in ra `Sach:Clean Code` (dính nhau). Dấu cách phải nằm trong chuỗi: `"Sach: " + tenSach`.

### 5. Gõ sai tên biến trong `{ }`
:::doi Sai chữ hoa trong ngoặc nhọn
string tenSach = "Clean Code";
Console.WriteLine($"{[[tensach]]}");
LOI: The name 'tensach' does not exist in the current context
---
string tenSach = "Clean Code";
Console.WriteLine($"{[[tenSach]]}");
KQ: Clean Code
:::
`$"{tensach}"` (chữ s thường) → Rider gạch đỏ: `The name 'tensach' does not exist...`. Tên trong `{ }` phải viết đúng y như lúc tạo biến.

## Tóm tắt bài học
```csharp
string ten = "An";
int tuoi = 20;
Console.WriteLine($"{ten} nam nay {tuoi} tuoi");   // An nam nay 20 tuoi
Console.WriteLine($"Sang nam: {tuoi + 1}");        // Sang nam: 21
Console.WriteLine(ten + " - " + tuoi);              // An - 20
var thanhPho = "Hue";       // may tu doan string
const int SoThang = 12;     // khong doi duoc
```
- `$` sát dấu nháy mở, biến trong `{ }`.
- Chữ `+` số là **nối**, không phải cộng.
- `var` cần giá trị ngay; `const` không gán lại được.

## Tự kiểm tra
:::reveal Câu 1. Với int a = 4; dòng Console.WriteLine($"a x 3 = {a * 3}"); in ra gì?
`a x 3 = 12`. Chữ `a x 3` ngoài ngoặc in y nguyên; phần trong `{ }` được tính.
:::

:::reveal Câu 2. Console.WriteLine("Tong: " + 1 + 2); in ra gì? Sửa thế nào để in "Tong: 3"?
In `Tong: 12`. Sửa: `Console.WriteLine($"Tong: {1 + 2}");` hoặc `"Tong: " + (1 + 2)`.
:::

:::reveal Câu 3. Dòng var ketQua; sai ở đâu?
`var` phải có giá trị ngay lúc tạo để máy đoán kiểu, ví dụ `var ketQua = 0;`.
:::

## Thử thay đổi trong Rider
1. Xóa dấu `$` rồi chạy: chuyện gì xảy ra với `{tenSach}`?
2. Đổi `soBan` thành 10 và chạy lại: câu in ra đổi theo mà không phải sửa dòng in.
3. Tạo `const double GiaVe = 50000;` rồi thử thêm dòng `GiaVe = 60000;`: đọc lỗi Rider báo.
