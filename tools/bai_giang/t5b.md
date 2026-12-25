--- THEORY t5b | switch và toán tử ba ngôi
## Bạn sẽ học được gì
- Dùng `switch` khi cần so **một** giá trị với **nhiều** khả năng cụ thể.
- Viết gọn bằng **switch expression** (`=>`).
- Dùng **toán tử ba ngôi** `dieu_kien ? a : b` để chọn một trong hai giá trị trên một dòng.

:::note Bạn cần biết trước
`if` / `else if` / `else` và phép so sánh `==` (bài trước).
:::

## 1. Khi if / else if quá dài
Muốn đổi số thứ tự ngày thành tên ngày bằng `if`, bạn sẽ phải viết:
```csharp
if (day == 1) { Console.WriteLine("Thu Hai"); }
else if (day == 2) { Console.WriteLine("Thu Ba"); }
else if (day == 3) { Console.WriteLine("Thu Tu"); }
// ... con dai nua
```
Cứ lặp lại `day ==` mãi. Khi chỉ so **một biến** với **các giá trị cụ thể**, `switch` gọn và dễ đọc hơn.

## 2. Câu lệnh switch
```csharp
int day = 6;
switch (day)
{
    case 1: Console.WriteLine("Thu Hai"); break;
    case 2: Console.WriteLine("Thu Ba"); break;
    case 6:
    case 7: Console.WriteLine("Cuoi tuan"); break;
    default: Console.WriteLine("Ngay khac"); break;
}
```
:::fig Hình 1. switch giống bộ chuyển hướng: giá trị khớp case nào thì đi vào case đó
{{switch}}
:::

Bấm từng bước để thấy máy nhảy thẳng tới `case` khớp, bỏ qua các dòng khác:

:::chay Máy nhảy tới case nào?
@@CHON: Thử với day
int day = ⟦6|2|4⟧;
switch (day)
{
    case 1:
        Console.WriteLine("Thu Hai");
        break;
    case 2:
        Console.WriteLine("Thu Ba");
        break;
    case 6:   //? `case 6` không có lệnh riêng nên dùng chung lệnh với `case 7`.
    case 7:
        Console.WriteLine("Cuoi tuan");
        break;
    default:
        Console.WriteLine("Ngay khac");
        break;
}
:::

- `switch (day)`: lấy giá trị của `day` ra để so.
- `case 1:` nghĩa là "trường hợp `day` bằng 1". Sau dấu hai chấm là việc cần làm.
- `break;` nghĩa là "xong, thoát khỏi switch". **Mỗi case phải kết thúc bằng `break`**.
- Hai case viết liền nhau (`case 6:` `case 7:`) dùng chung một việc: ngày 6 hoặc 7 đều in `Cuoi tuan`.
- `default:` là "mọi trường hợp còn lại", giống `else` cuối cùng.

`switch` dùng được với số, chuỗi, ký tự: `case "Toan":`, `case 'A':`.

## 3. Switch expression: gọn hơn nữa
Khi mục đích chỉ là **chọn ra một giá trị** (không phải làm nhiều việc), dùng dạng rút gọn:
```csharp
string name = day switch
{
    1 => "Thu Hai",
    2 => "Thu Ba",
    6 or 7 => "Cuoi tuan",
    _ => "Ngay khac"
};
Console.WriteLine(name);
```
- Tên biến đứng **trước** chữ `switch`.
- Mỗi dòng có dạng `gia_tri => ket_qua`, cách nhau bằng dấu phẩy. Dấu `=>` đọc là "thì cho ra".
- `6 or 7` nghĩa là 6 hoặc 7.
- `_` (dấu gạch dưới) là "mọi trường hợp còn lại", giống `default`.
- Cả khối kết thúc bằng `};` (có dấu chấm phẩy vì đây là một lệnh gán).

## 4. Toán tử ba ngôi `? :`
Khi chỉ có **hai** lựa chọn, có cách viết trên một dòng:
```csharp
int n = 7;
string kq = n % 2 == 0 ? "Chan" : "Le";
Console.WriteLine(kq);   // Le
```
:::fig Hình 2. Các phần của toán tử ba ngôi
{{ternary}}
:::

:::chay Chọn một trong hai giá trị
@@CHON: Thử với n
int n = ⟦7|8⟧;
int du = n % 2;
string kq = du == 0 ? "Chan" : "Le";   //? Câu hỏi trước dấu `?` đúng thì lấy giá trị đứng trước dấu `:`, sai thì lấy giá trị đứng sau.
Console.WriteLine(kq);
:::

Nó tương đương với:
```csharp
string kq;
if (n % 2 == 0) { kq = "Chan"; }
else { kq = "Le"; }
```
Gọi là "ba ngôi" vì có ba phần: điều kiện, giá trị khi đúng, giá trị khi sai. Dùng được ngay trong chuỗi `$`:
```csharp
Console.WriteLine($"{n} la so {(n % 2 == 0 ? "chan" : "le")}");
```
(Bọc cả biểu thức trong ngoặc tròn khi đặt trong `{ }`.)

:::tip Khi nào dùng cái nào?
- Hai lựa chọn, chỉ cần một giá trị: `? :`.
- So một biến với nhiều giá trị cụ thể: `switch`.
- Điều kiện là khoảng (`>= 80`, `< 50`...) hoặc phức tạp: `if / else if`.
:::

## Lỗi hay gặp
Kéo thanh giữa mỗi khung để so bản sai (bên trái) với bản đã sửa (bên phải).

### 1. Quên `break`
:::doi Thiếu break
int thu = 1;
switch (thu)
{
    case 1: Console.WriteLine("Thu Hai");[[ ]]
    case 2: Console.WriteLine("Thu Ba"); break;
}
LOI: Control cannot fall through from one case label ('case 1:') to another
---
int thu = 1;
switch (thu)
{
    case 1: Console.WriteLine("Thu Hai"); [[break;]]
    case 2: Console.WriteLine("Thu Ba"); break;
}
KQ: Thu Hai
:::
Rider báo `Control cannot fall through from one case label ('case 1:') to another` ("không được trôi từ case này sang case khác"). Thêm `break;`.

### 2. Thiếu default / `_`
:::doi Switch expression thiếu _
int thu = 9;
string ten = thu switch
{
    1 => "Thu Hai",
    2 => "Thu Ba"[[ ]]
};
Console.WriteLine(ten);
VANG: The switch expression does not handle all possible values
NGOAILE: SwitchExpressionException
---
int thu = 9;
string ten = thu switch
{
    1 => "Thu Hai",
    2 => "Thu Ba",
    [[_ => "Khong ro"]]
};
Console.WriteLine(ten);
KQ: Khong ro
:::
Câu lệnh `switch` không có `default` vẫn chạy, chỉ là giá trị không khớp sẽ không làm gì. Còn switch expression thiếu `_` thì Rider cảnh báo "không xử lý hết mọi giá trị", và nếu gặp giá trị lạ chương trình sẽ dừng vì lỗi. Luôn thêm `_ => ...`.

### 3. Hai giá trị khác kiểu trong `? :`
:::doi Hai giá trị khác kiểu trong ? :
int x = 3;
string k = x > 2 ? "lon" : [[0]];
Console.WriteLine(k);
LOI: Cannot implicitly convert type 'int' to 'string'
---
int x = 3;
string k = x > 2 ? "lon" : [["nho"]];
Console.WriteLine(k);
KQ: lon
:::
`string k = x > 2 ? "lon" : 0;` báo lỗi, vì một bên là chuỗi, một bên là số. Hai giá trị phải cùng kiểu: `"lon" : "nho"`.

### 4. Dùng switch cho khoảng giá trị
`case >= 80:` thì C# bản mới viết được, nhưng khi mới học, điều kiện dạng khoảng hãy dùng `if / else if` cho rõ ràng.

## Tóm tắt bài học
```csharp
switch (x)
{
    case 1: /* ... */ break;
    case 2:
    case 3: /* ... */ break;
    default: /* ... */ break;
}

string ten = x switch { 1 => "Mot", 2 or 3 => "Hai/Ba", _ => "Khac" };

string kq = dieuKien ? "khi dung" : "khi sai";
```

## Tự kiểm tra
:::reveal Câu 1. Với day = 9, đoạn switch ở phần 2 in ra gì?
`Ngay khac` (rơi vào `default`).
:::

:::reveal Câu 2. Viết một dòng: diem >= 5 thì kq là "Dat", ngược lại "Truot".
`string kq = diem >= 5 ? "Dat" : "Truot";`
:::

:::reveal Câu 3. Trong switch expression, dấu _ có nghĩa gì?
Mọi trường hợp còn lại (giống `default`).
:::

## Thử thay đổi trong Rider
1. Viết switch đổi số tháng (1–12) thành số ngày trong tháng (bỏ qua năm nhuận). Gợi ý: gộp các case cùng 31 ngày.
2. Viết lại bằng switch expression.
3. Xóa một chữ `break` và đọc lỗi Rider báo.
