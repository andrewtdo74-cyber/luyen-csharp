# Kịch bản video – Level 9 · Bài học 1: Khai báo và gọi phương thức

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 9 · Khai báo và gọi phương thức (mã `t9a`) |
| Người xem | Đã biết biến, if, vòng lặp, mảng, chuỗi |
| Mục tiêu sau video | Tự viết hàm static: kiểu trả về, tên, tham số, return; dùng void; viết gọn bằng =>; tham số mặc định và gọi theo tên; nạp chồng (overload) trong static class |
| Thời lượng ước tính | khoảng 16 phút |
| Bài tập cuối video | Bài tập 9.1 "Hàm tính diện tích"; bài về nhà 9.2 (nhiệm vụ bắt buộc), 9.3 |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 9 · Bài 1", tiêu đề "Khai báo và gọi phương thức". Mục tiêu:

- Gom code thành khối có tên
- Truyền dữ liệu vào, nhận kết quả ra
- Viết nhiều phiên bản cùng tên

**Lời thoại:**

> Chào bạn, chào mừng đến Level 9. Từ đầu khóa, bạn đã dùng rất nhiều phương thức có sẵn: Console chấm WriteLine, Math chấm Sqrt, chấm Trim. Hôm nay bạn sẽ tự tạo phương thức của riêng mình. Đây là bước giúp chương trình dài vẫn gọn gàng và dễ hiểu.

**Hiệu ứng:** Logo mờ vào; một đoạn code dài được gói lại thành một chiếc hộp có nhãn tên.

### Cảnh 2 · Nhắc lại (00:35 – 01:15)

**Màn hình:**

```csharp
double c = Math.Sqrt(16);
string t = "  an  ".Trim();
```

**Lời thoại:**

> Nhớ lại cách bạn dùng Math chấm Sqrt: đưa số 16 vào trong ngoặc, nhận về kết quả 4. Bạn không cần biết bên trong nó tính căn bậc hai thế nào; bạn chỉ cần biết tên, đưa gì vào, và nhận được gì. Đó chính là sức mạnh của phương thức.

**Hiệu ứng:** Math.Sqrt hiện như một chiếc máy: 16 đi vào, 4 đi ra; nắp máy đóng kín.

### Cảnh 3 · Đặt vấn đề (01:15 – 02:00)

**Màn hình:** Cùng một đoạn kiểm tra số nguyên tố được chép ở ba chỗ trong chương trình; một chỗ có lỗi được sửa, hai chỗ còn lại vẫn lỗi.

**Lời thoại:**

> Giả sử chương trình của bạn cần kiểm tra số nguyên tố ở ba chỗ khác nhau. Bạn chép đoạn code kiểm tra ba lần. Rồi bạn phát hiện một lỗi, sửa ở một chỗ, nhưng quên hai chỗ còn lại. Chép code là nguồn gốc của rất nhiều lỗi. Tốt hơn là viết đoạn đó một lần, đặt cho nó một cái tên, và gọi tên đó ở bất cứ đâu cần.

**Hiệu ứng:** Ba bản sao code; một bản được sửa (xanh), hai bản kia vẫn đỏ. Sau đó ba bản gom về một chiếc hộp "IsPrime", ba chỗ gọi nối mũi tên tới hộp.

### Cảnh 4 · Cấu trúc một phương thức (02:00 – 04:10)

**Màn hình:**

```csharp
Console.WriteLine(Add(3, 4));   // 7

static int Add(int a, int b)
{
    return a + b;
}
```

Nhãn: `static` · `int` (kiểu trả về) · `Add` (tên) · `(int a, int b)` (tham số) · `return` (trả kết quả).

**Lời thoại:**

> Một phương thức, còn gọi là hàm, gồm các phần sau.
>
> Chữ static, tạm hiểu là cách viết hàm dùng trực tiếp được trong Program chấm xi ét; Level 11 sẽ giải thích kỹ.
>
> Tiếp theo là kiểu trả về: int, nghĩa là hàm này trả về một số nguyên.
>
> Rồi đến tên hàm: Add. Tên hàm thường viết hoa chữ cái đầu mỗi từ, và nên là một động từ mô tả việc nó làm.
>
> Trong ngoặc tròn là danh sách tham số: int a, int b. Tham số là những biến nhận dữ liệu từ bên ngoài đưa vào.
>
> Cuối cùng là thân hàm trong ngoặc nhọn. Lệnh return trả kết quả về cho nơi đã gọi, và kết thúc hàm ngay tại đó.
>
> Khi bạn viết Add, ngoặc, 3 phẩy 4, máy nhảy vào hàm, gán a bằng 3, b bằng 4, tính a cộng b bằng 7, rồi mang số 7 quay về đúng chỗ đã gọi. Để ý vị trí: các hàm viết bên dưới phần code chính trong file.

**Hiệu ứng:** Các phần được gắn nhãn lần lượt. Mô phỏng lời gọi: số 3 và 4 bay vào ô a và b trong hàm, phép cộng diễn ra, số 7 bay ngược về chỗ `Add(3, 4)` trong lệnh WriteLine.

### Cảnh 5 · Đoán trước (04:10 – 04:50)

**Màn hình:**

```csharp
Console.WriteLine(Add(Add(1, 2), 10));
```

Đếm ngược 5 giây.

**Lời thoại:**

> Bạn thử đoán: dòng này in ra số nào? Để ý có một lời gọi Add nằm bên trong một lời gọi Add khác. [dừng 5 giây]

**Hiệu ứng:** Hai lớp ngoặc tô hai màu khác nhau.

### Cảnh 6 · Giải thích và hàm void (04:50 – 06:40)

**Màn hình:** Kết quả: `13`. Sau đó:

```csharp
Greet("An");

static void Greet(string name)
{
    Console.WriteLine($"Chao {name}");
}
```

**Lời thoại:**

> Kết quả là 13. Máy làm lời gọi bên trong trước: Add 1 phẩy 2 trả về 3. Sau đó lời gọi bên ngoài trở thành Add 3 phẩy 10, trả về 13. Giống như ngoặc trong toán học: tính bên trong trước.
>
> Không phải hàm nào cũng cần trả về kết quả. Hàm Greet chỉ in lời chào, không có gì để trả về. Khi đó, kiểu trả về được viết là void, nghĩa là "trống". Hàm void không cần lệnh return, và bạn gọi nó như một lệnh riêng, không đặt vào trong WriteLine hay gán cho biến.

**Hiệu ứng:** Lời gọi trong được thay bằng số 3, rồi lời gọi ngoài được thay bằng 13. Hàm Greet: chiếc máy chỉ có cửa vào, không có cửa ra; nhãn "void".

### Cảnh 7 · Viết gọn bằng => và tham số mặc định (06:40 – 08:30)

**Màn hình:**

```csharp
static bool IsEven(int n) => n % 2 == 0;

static double Price(double p, double tax = 0.1) => p * (1 + tax);
Console.WriteLine(Price(100));             // 110
Console.WriteLine(Price(100, tax: 0.05));  // 105
```

**Lời thoại:**

> Khi thân hàm chỉ có một lệnh return, bạn có thể viết gọn trên một dòng bằng dấu mũi tên: bỏ ngoặc nhọn và chữ return, viết dấu bằng, dấu lớn hơn, rồi biểu thức. Hàm IsEven trả về true nếu n chẵn.
>
> Tham số có thể có giá trị mặc định. Trong hàm Price, tham số tax có bằng 0 chấm 1 ngay trong danh sách tham số. Khi gọi Price 100 mà không đưa tax, máy dùng giá trị mặc định 0 chấm 1, tức thuế 10 phần trăm, ra 110.
>
> Bạn cũng có thể gọi theo tên tham số: tax, hai chấm, 0 chấm 05. Cách này giúp người đọc hiểu ngay con số đó là gì. Kết quả 105.

**Hiệu ứng:** Hàm dài co lại thành một dòng với =>. Tham số tax có nhãn "mặc định 0.1"; lời gọi thứ hai, nhãn "tax:" sáng lên.

### Cảnh 8 · Nạp chồng (overload) (08:30 – 10:00)

**Màn hình:**

```csharp
Console.WriteLine(Calc.Max(3, 9));     // 9
Console.WriteLine(Calc.Max(3, 9, 5));  // 9

static class Calc
{
    public static int Max(int a, int b) => a > b ? a : b;
    public static int Max(int a, int b, int c) => Max(Max(a, b), c);
}
```

**Lời thoại:**

> Nạp chồng, tiếng Anh là overload, nghĩa là nhiều hàm cùng tên nhưng khác danh sách tham số. Máy nhìn vào số lượng và kiểu dữ liệu bạn đưa vào để chọn đúng phiên bản.
>
> Có một lưu ý: các hàm viết thẳng bên dưới code chính không nạp chồng được. Muốn nạp chồng, bạn đặt các hàm vào trong một static class, tạm hiểu là một cái hộp chứa hàm, và gọi qua tên hộp: Calc chấm Max. Các hàm bên trong có thêm chữ public, nghĩa là cho phép bên ngoài gọi.
>
> Khi gọi Calc chấm Max với hai số, máy chọn phiên bản hai tham số. Bạn đoán: với ba số 3, 9, 5 thì kết quả bao nhiêu? [dừng 3 giây] Là 9. Phiên bản ba tham số tự gọi lại phiên bản hai tham số hai lần: tìm số lớn hơn giữa 3 và 9, rồi so với 5.

**Hiệu ứng:** Hộp "Calc" chứa hai hàm Max; lời gọi với 2 số đi vào cửa "2 tham số", với 3 số đi vào cửa "3 tham số".

### Cảnh 9 · Ba lỗi hay gặp (10:00 – 11:10)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| Gạch đỏ: not all code paths return a value | Hàm có kiểu trả về nhưng có nhánh thiếu return |
| Gọi hàm mà không thấy kết quả | Hàm trả về giá trị nhưng không in hoặc không gán |
| Lỗi khi viết hai hàm cùng tên bên dưới code chính | Đặt vào static class để overload |

**Lời thoại:**

> Ba lỗi hay gặp. Thứ nhất, Rider báo not all code paths return a value: hàm có kiểu trả về như int hay bool, nhưng có một nhánh if nào đó không có return. Mọi đường đi trong hàm đều phải trả về một giá trị. Thứ hai, gọi hàm mà không thấy gì: hàm trả về kết quả, nhưng bạn không in nó ra hoặc không cất vào biến. Thứ ba, viết hai hàm cùng tên bên dưới code chính và bị báo lỗi: hãy đặt chúng vào một static class.

**Hiệu ứng:** Mỗi thẻ lật ra khi giọng đọc tới; thẻ đang nói có viền vàng.

### Cảnh 10 · Làm mẫu trong Rider (11:10 – 14:10)

**Màn hình:** Mô phỏng Rider, 6 bước "Bước N/6":

1. Mở Program.cs, Ctrl + A, Delete.
2. Gõ dòng gọi `Console.WriteLine(IsEven(7));` trước; Rider gạch đỏ IsEven vì chưa có hàm.
3. Xuống dưới, viết hàm có thân đầy đủ: `static bool IsEven(int n) { if (n % 2 == 0) return true; }`. Rider gạch đỏ tên hàm: not all code paths return a value.
4. Thêm `return false;` cuối hàm: hết lỗi. Chạy: False.
5. Đặt con trỏ vào tên hàm, bấm Alt + Enter, chọn chuyển sang expression body: Rider đổi thành `static bool IsEven(int n) => n % 2 == 0;`.
6. Thêm `Console.WriteLine(IsEven(10));`. Đặt con trỏ vào lời gọi IsEven, bấm Ctrl + B để nhảy tới định nghĩa hàm. Chạy: False, True.

**Lời thoại:**

> Bây giờ mình làm trong Rider.
>
> Bước một: mở Program chấm xi ét, Control cộng A rồi Delete.
>
> Bước hai: mình viết dòng gọi hàm trước: in IsEven của 7. Rider gạch đỏ chữ IsEven, vì hàm này chưa tồn tại. Cách làm này giúp bạn nghĩ trước: mình cần hàm tên gì, nhận gì, trả về gì.
>
> Bước ba: bên dưới, mình viết hàm static bool IsEven, nhận int n. Trong thân hàm: nếu n phần trăm 2 bằng bằng 0 thì return true. Rider gạch đỏ ngay tên hàm, báo not all code paths return a value: nếu n lẻ thì hàm không trả về gì cả.
>
> Bước bốn: thêm return false ở cuối hàm. Lỗi biến mất. Chạy: False, vì 7 là số lẻ.
>
> Bước năm: đặt con trỏ vào tên hàm và bấm Alt cộng Enter. Rider gợi ý chuyển sang dạng viết gọn. Chọn nó, Rider tự đổi cả hàm thành một dòng với dấu mũi tên.
>
> Bước sáu: thêm dòng in IsEven của 10. Một mẹo khi chương trình dài: đặt con trỏ vào lời gọi IsEven rồi bấm Control cộng B, Rider nhảy thẳng tới chỗ định nghĩa hàm. Chạy: False, rồi True.

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào đường gạch đỏ dưới lời gọi (bước 2) và dưới tên hàm (bước 3), menu Alt + Enter, hàm biến thành một dòng, con trỏ nhảy tới định nghĩa khi bấm Ctrl + B. Phím tắt hiện thành biểu tượng phím.

### Cảnh 11 · Bài tập 9.1 (14:10 – 14:55)

**Màn hình:** Đề bài tập 9.1 "Hàm tính diện tích": viết hàm `static double RectArea(double w, double h)` trả về diện tích hình chữ nhật. Dòng gọi có sẵn:

```csharp
Console.WriteLine($"Dien tich: {RectArea(4, 2.5)}");

// Viet ham RectArea ben duoi
```

```text
Dien tich: 10
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải của bài tập 9.1 trên dashboard".

**Lời thoại:**

> Giờ đến bài tập 9.1. Dashboard đã có sẵn dòng gọi hàm RectArea với chiều rộng 4 và chiều cao 2 chấm 5. Bạn viết hàm RectArea bên dưới, nhận hai tham số double và trả về diện tích hình chữ nhật, để chương trình in ra "Diện tích 10".
>
> Video không giải bài này. Bạn tạm dừng và tự làm. Cần xem lời giải thì bấm nút Bài giải bên cạnh bài tập trên dashboard.

**Hiệu ứng:** Đề bài giữ yên. Cuối cảnh hiện "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết (14:55 – 15:35)

**Màn hình:** Thẻ tóm tắt:

- static kieu_tra_ve Ten(tham so) { ... return ...; }
- void: không trả về
- => khi chỉ có một biểu thức
- Tham số mặc định, gọi theo tên
- Overload: cùng tên, khác tham số, đặt trong static class

Bên dưới: "Bài về nhà: 9.2 Hàm kiểm tra số nguyên tố (nhiệm vụ bắt buộc) · 9.3 Nạp chồng hàm".

**Lời thoại:**

> Tóm lại, một phương thức gồm kiểu trả về, tên, tham số, và thân hàm có return. void dùng khi không trả về gì. Dấu mũi tên giúp viết gọn hàm một biểu thức. Tham số có thể có giá trị mặc định, và overload cho phép nhiều hàm cùng tên khác tham số trong một static class. Bài về nhà gồm 9.2 và 9.3, trong đó 9.2 là nhiệm vụ bắt buộc. Hẹn gặp bạn ở bài sau: ref, out và đệ quy.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| not all code paths return a value | nót o cốt pát ri tơn ơ va liu |
| static class | xta tích clát |
| expression body | ích xprét sần bo đi |
| static | xta tích |
| void | voi |
| return | ri tơn |
| public | pắp lích |
| overload | âu vơ lốt |
| Add | Át |
| Greet | Grít |
| IsEven | Ít I vần |
| IsPrime | Ít Praim |
| Price | Prai |
| tax | tách |
| Calc.Max | Can chấm Mác |
| Calc | Can |
| Max | Mác |
| RectArea | Réc E ri a |
| Math.Sqrt | Mát chấm Squa rút |
| Trim | Trim |
| name | nêm |
| bool | bun |
| True | Tru |
| False | Phôn |
| true | tru |
| false | phôn |
| Ctrl + B | Con trôn cộng Bi |
| Alt + Enter | An cộng En tơ |
| int | in |
| double | đấp bồ |
| string | x trinh |

## Thông tin dựng video

- The one message: "Phuong thuc gom code thanh khoi co ten: nhan tham so, return ket qua."
- Thư mục: `kich-ban/Level 09 - Bai hoc 1 - Khai bao va goi phuong thuc`
