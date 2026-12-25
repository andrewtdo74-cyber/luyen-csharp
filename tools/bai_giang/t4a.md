--- THEORY t4a | Console.ReadLine và Parse
## Bạn sẽ học được gì
- Cho người dùng **gõ dữ liệu** vào chương trình bằng `Console.ReadLine()`.
- Hiểu vì sao dữ liệu gõ vào luôn là **chữ**, và cách đổi sang số bằng `int.Parse`, `double.Parse`.
- Đổi qua lại giữa các kiểu: ép kiểu `(int)`, `Convert.ToInt32`, `ToString()`.

:::note Bạn cần biết trước
`Console.Write` (in không xuống dòng, Level 1), biến và kiểu (Level 2), phép tính (Level 3).
:::

## 1. Chương trình biết hỏi
Đến giờ, mọi giá trị đều viết sẵn trong code. Muốn đổi tên hay tuổi, bạn phải sửa code rồi chạy lại. Chương trình thật thì **hỏi** người dùng và dùng câu trả lời. Lệnh để đọc câu trả lời là:
```csharp
string ten = Console.ReadLine();
```
`ReadLine` nghĩa là "đọc một dòng". Khi máy chạy tới lệnh này, chương trình **dừng lại chờ** người dùng gõ chữ và nhấn **Enter**. Chữ vừa gõ được cất vào biến `ten`.

Thường ta in câu hỏi bằng `Write` ngay trước, để người dùng gõ trên cùng dòng với câu hỏi:
```csharp
Console.Write("Nhap ten: ");
string ten = Console.ReadLine();
Console.WriteLine($"Chao {ten}!");
```
:::fig Hình 1. Ba bước khi chương trình hỏi và đọc câu trả lời
{{read}}
:::

:::reveal Chạy thử: nếu bạn gõ An rồi Enter
```text
Nhap ten: An
Chao An!
```
Chữ `An` ở dòng 1 là chữ **bạn gõ**, không phải chương trình in ra.
:::

:::note Gõ ở đâu trong Rider?
Khi chương trình đang chờ, bấm chuột vào **khung Run** (ở dưới cùng), gõ câu trả lời rồi nhấn **Enter**. Nếu chương trình "chạy mãi không xong", rất có thể nó đang chờ bạn gõ.
:::

## 2. ReadLine luôn trả lại chữ
Dù bạn gõ `25`, thứ `ReadLine` đưa lại vẫn là **chuỗi** `"25"`: hai ký tự `2` và `5`, giống chữ viết trên giấy. Máy chưa coi nó là con số, nên chưa tính toán được.

Muốn tính, phải **đổi chuỗi sang số** bằng `int.Parse` (số nguyên) hoặc `double.Parse` (số có phần lẻ). "Parse" nghĩa là "đọc hiểu":
```csharp
Console.Write("Nhap tuoi: ");
int tuoi = int.Parse(Console.ReadLine());
Console.WriteLine($"Nam sau ban {tuoi + 1} tuoi");
```
:::fig Hình 2. Chuỗi "25" và số 25 khác nhau thế nào
{{parse}}
:::

Đọc dòng `int tuoi = int.Parse(Console.ReadLine());` từ **trong ra ngoài**: `Console.ReadLine()` chạy trước, lấy chữ người dùng gõ; `int.Parse(...)` đổi chữ đó thành số; cuối cùng số được cất vào `tuoi`.

Bấm từng bước để thấy lúc nào máy chờ bạn gõ, và chữ `"20"` thành số `20` lúc nào:

:::chay Hỏi tên, hỏi tuổi rồi tính
@@IN: An
@@IN: 20
Console.Write("Nhap ten: ");
string ten = Console.ReadLine();
Console.Write("Nhap tuoi: ");
int tuoi = int.Parse(Console.ReadLine());
Console.WriteLine($"Chao {ten}, nam sau ban {tuoi + 1} tuoi");
:::

Ví dụ đầy đủ:
```csharp
Console.Write("Nhap ten: ");
string name = Console.ReadLine();

Console.Write("Nhap tuoi: ");
int age = int.Parse(Console.ReadLine());

Console.Write("Nhap chieu cao: ");
double h = double.Parse(Console.ReadLine());

Console.WriteLine($"Chao {name}, nam sau ban {age + 1} tuoi");
```

:::warn Máy Windows tiếng Việt: gõ số lẻ bằng dấu phẩy
Trên máy đặt vùng Việt Nam, `double.Parse` hiểu **dấu phẩy** là dấu thập phân. Gõ `1,72` sẽ ra 1.72 đúng ý. Còn gõ `1.72` thì máy hiểu dấu chấm là phân cách hàng nghìn, ra **172**! Khi chạy chương trình trên máy bạn, hãy gõ số lẻ bằng dấu phẩy. (Trong **code** thì vẫn luôn viết dấu chấm: `1.72`.)
:::

:::tip Rider gạch vàng dưới Console.ReadLine()?
Rider có thể gạch chân vàng và nói "Possible null reference" (có thể không có giá trị). Đây chỉ là **cảnh báo**, không phải lỗi, chương trình vẫn chạy. Bạn có thể bỏ qua ở giai đoạn này.
:::

## 3. Ép kiểu và đổi kiểu
Đôi khi bạn có số `double` mà cần `int`, hoặc có số mà cần chuỗi. Có vài cách đổi:

:::fig Hình 3. Các cách đổi kiểu hay dùng
{{cast}}
:::

```csharp
double d = 9.8;
int i = (int)d;               // 9   (cat bo phan le)
int j = Convert.ToInt32(d);   // 10  (lam tron)
string s = i.ToString();      // "9" (so thanh chuoi)
```

:::chay Ba cách đổi kiểu
double d = 9.8;
int i = (int)d;   //? `(int)` **cắt bỏ** phần lẻ.
int j = Convert.ToInt32(d);   //? `Convert.ToInt32` thì **làm tròn**.
string s = i.ToString();   //? Giờ đây là chữ, nên có nháy kép.
Console.WriteLine(s + 1);   //? `s` là chữ nên dấu `+` là nối, không phải cộng.
:::

- **`(int)`** đặt trước giá trị gọi là **ép kiểu**: "tôi biết sẽ mất phần lẻ, cứ đổi đi". Nó **cắt** phần lẻ, không làm tròn: `(int)9.8` = `9`.
- **`Convert.ToInt32`** đổi và **làm tròn**: `Convert.ToInt32(9.8)` = `10`.
- **`.ToString()`** đổi bất kỳ giá trị nào thành chuỗi.
- **`int.Parse`** làm chiều ngược lại: chuỗi thành số.

Tại sao `int x = 9.8;` báo lỗi mà `double y = 9;` thì không? Vì cất `9` vào hộp `double` không mất gì (thành `9.0`), máy tự làm. Còn cất `9.8` vào hộp `int` sẽ **mất** phần `.8`, nên máy bắt bạn tự viết `(int)` để chắc là bạn biết điều đó.

## Lỗi hay gặp
Kéo thanh giữa mỗi khung để so bản sai (bên trái) với bản đã sửa (bên phải).

### 1. Cộng thẳng chữ vừa đọc
:::doi Cộng chữ với số
NHAN: Sai (gõ 25) | Đúng (gõ 25)
string s = Console.ReadLine();
Console.WriteLine([[s]] + 1);
@@IN: 25
KQ: 251
---
string s = Console.ReadLine();
Console.WriteLine([[int.Parse(s)]] + 1);
@@IN: 25
KQ: 26
:::
Chuỗi + số là **nối**. Phải `int.Parse` trước rồi mới cộng.

### 2. Cất thẳng ReadLine vào biến int
:::doi ReadLine cất thẳng vào int
int tuoi = [[Console.ReadLine()]];
Console.WriteLine(tuoi);
LOI: Cannot implicitly convert type 'string' to 'int'
---
int tuoi = [[int.Parse(]]Console.ReadLine()[[)]];
Console.WriteLine(tuoi);
@@IN: 25
KQ: 25
:::
`int tuoi = Console.ReadLine();` → Rider báo `Cannot implicitly convert type 'string' to 'int'`. Thêm `int.Parse( ... )` bao ngoài.

### 3. Người dùng gõ chữ khi cần số
:::doi Gõ chữ khi máy chờ số
NHAN: Gõ "hai muoi" | Gõ "20"
int tuoi = int.Parse(Console.ReadLine());
Console.WriteLine(tuoi + 1);
@@IN: hai muoi
NGOAILE: FormatException: The input string 'hai muoi' was not in a correct format.
---
int tuoi = int.Parse(Console.ReadLine());
Console.WriteLine(tuoi + 1);
@@IN: 20
KQ: 21
:::
Gõ `hai muoi` hoặc `2.5` khi chương trình dùng `int.Parse` → chương trình **dừng** và báo `FormatException: The input string '...' was not in a correct format.` ("chuỗi không đúng dạng số"). Bài sau (TryParse) sẽ dạy cách chống lỗi này.

### 4. Gõ số lẻ bằng dấu chấm trên máy tiếng Việt
:::doi Số lẻ gõ bằng dấu chấm (máy tiếng Việt)
NHAN: Gõ 1.72 | Gõ 1,72
double h = double.Parse(Console.ReadLine());
Console.WriteLine(h);
@@IN: 1.72
KQ: 172
---
double h = double.Parse(Console.ReadLine());
Console.WriteLine(h);
@@IN: 1,72
KQ: 1,72
:::
Gõ `1.72` → ra `172`. Gõ `1,72`. (Xem khung cảnh báo ở phần 2.)

### 5. Quên dấu `()` cuối ReadLine
:::doi Thiếu () sau ReadLine
string ten = Console.ReadLine[[;]]
Console.WriteLine(ten);
LOI: Cannot convert method group 'ReadLine' to non-delegate type 'string'
---
string ten = Console.ReadLine[[()]];
Console.WriteLine(ten);
@@IN: Andrew
KQ: Andrew
:::
`Console.ReadLine;` là sai. Phải có cặp ngoặc rỗng: `Console.ReadLine()`.

## Tóm tắt bài học
```csharp
Console.Write("Nhap so: ");
string chu = Console.ReadLine();        // luon la chuoi
int so = int.Parse(chu);                // chuoi -> int
double thuc = double.Parse("2,5");      // chuoi -> double (may tieng Viet dung dau phay)
int catBo = (int)9.8;                   // 9
int lamTron = Convert.ToInt32(9.8);     // 10
string lai = so.ToString();             // so -> chuoi
```
- `ReadLine` dừng chờ người dùng gõ + Enter, và luôn trả lại **chuỗi**.
- Muốn tính toán thì `Parse` trước.
- `(int)` cắt bỏ, `Convert.ToInt32` làm tròn.

## Tự kiểm tra
:::reveal Câu 1. Người dùng gõ 7. string s = Console.ReadLine(); Console.WriteLine(s + s); in ra gì?
`77`. Hai chuỗi nối với nhau. Muốn ra 14 thì `int.Parse(s) + int.Parse(s)`.
:::

:::reveal Câu 2. (int)3.99 và Convert.ToInt32(3.99) bằng bao nhiêu?
`3` và `4`.
:::

:::reveal Câu 3. Viết 2 dòng hỏi "Nhap can nang: " và đọc vào biến double canNang.
```csharp
Console.Write("Nhap can nang: ");
double canNang = double.Parse(Console.ReadLine());
```
:::

## Thử thay đổi trong Rider
1. Gõ ví dụ đầy đủ ở phần 2, chạy và trả lời 3 câu hỏi trong khung Run.
2. Chạy lại, khi hỏi tuổi thì gõ `abc`: đọc thông báo lỗi, rồi chạy lại cho đúng.
3. Khi hỏi chiều cao, thử gõ `1.72` rồi `1,72`, in `h` ra để thấy khác nhau.
