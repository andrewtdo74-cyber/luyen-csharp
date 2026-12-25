--- THEORY t3a | Toán tử số học
VIDEO: https://youtu.be/e1osn4t3gCA
## Bạn sẽ học được gì
- Dùng 5 phép tính `+ - * / %` trong C#.
- Hiểu vì sao `17 / 5` ra `3` chứ không phải `3.4`, và cách lấy kết quả có phần lẻ.
- Biết máy tính phép nào trước, phép nào sau.
- Dùng `%` (chia lấy dư) để kiểm tra số chẵn lẻ và tách chữ số.

:::note Bạn cần biết trước
Biến `int`, `double` và cách in biến bằng `$"...{bien}..."` (Level 2).
:::

## 1. Năm phép tính cơ bản
**Toán tử** là ký hiệu phép tính. C# có 5 toán tử số học:

| Toán tử | Phép tính | Ví dụ | Kết quả |
|---|---|---|---|
| `+` | cộng | `17 + 5` | `22` |
| `-` | trừ | `17 - 5` | `12` |
| `*` | nhân (dấu sao, **Shift + 8**) | `17 * 5` | `85` |
| `/` | chia | `17 / 5` | `3` (!) |
| `%` | chia lấy dư (**Shift + 5**) | `17 % 5` | `2` |

Trên máy tính không dùng dấu `×` và `÷` như trong vở. Nhân là `*`, chia là `/`.

```csharp
int a = 17, b = 5;
Console.WriteLine(a + b);   // 22
Console.WriteLine(a - b);   // 12
Console.WriteLine(a * b);   // 85
Console.WriteLine(a / b);   // 3   <- chia 2 so nguyen thi bo phan le!
Console.WriteLine(a % b);   // 2   <- chia lay du
```
Dòng đầu `int a = 17, b = 5;` tạo hai biến cùng kiểu trên một dòng, cách nhau bằng dấu phẩy. Nó giống hệt viết `int a = 17;` và `int b = 5;` trên hai dòng.

## 2. Phép chia `/` và chia lấy dư `%`
Đây là chỗ người mới hay bất ngờ nhất. Khi **cả hai số đều là số nguyên** (`int`), phép chia `/` cho ra số nguyên: phần lẻ bị **bỏ đi** (không làm tròn).

Hãy nghĩ tới việc chia kẹo: kẹo không cắt đôi được.

:::fig Hình 1. 17 / 5 và 17 % 5 qua ví dụ chia kẹo
{{candy}}
:::

- `17 / 5` = `3`: mỗi bạn được 3 viên.
- `17 % 5` = `2`: còn dư 2 viên. `%` đọc là "chia lấy dư" (tiếng Anh: modulo).

Thêm vài ví dụ để quen: `10 / 3` = `3`, `10 % 3` = `1`; `20 / 4` = `5`, `20 % 4` = `0` (chia hết thì dư 0); `4 / 7` = `0`, `4 % 7` = `4` (số bị chia nhỏ hơn thì chia được 0, dư chính nó).

## 3. Muốn kết quả có phần lẻ
Chỉ cần **ít nhất một** trong hai số là `double`, kết quả sẽ là `double`:
```csharp
Console.WriteLine(17.0 / 5);          // 3.4  (17.0 la double)
Console.WriteLine((double)17 / 5);    // 3.4  (doi 17 thanh double)

int tong = 17, soNguoi = 5;
double trungBinh = (double)tong / soNguoi;
Console.WriteLine(trungBinh);         // 3.4
```
`(double)` đặt trước một giá trị nghĩa là "**đổi giá trị này sang kiểu double**". Cách viết này gọi là **ép kiểu** (bạn sẽ học kỹ ở Level 4).

:::fig Hình 2. Bốn cách viết, chỉ hai cách cho ra 3.5
{{trap}}
:::

:::warn Bẫy kinh điển: cất vào double vẫn chưa đủ
```csharp
int tong = 7, soNguoi = 2;
double tb = tong / soNguoi;
Console.WriteLine(tb);   // 3, khong phai 3.5
```
Máy tính `tong / soNguoi` trước (hai `int` → `3`), **rồi** mới cất `3` vào hộp `double`. Lúc cất vào thì phần lẻ đã mất rồi. Phải đổi kiểu **trước khi chia**: `(double)tong / soNguoi`.
:::

Chạy từng dòng để thấy phần lẻ mất ở **đúng dòng nào**:

:::chay Phần lẻ mất lúc nào?
int tong = 7, soNguoi = 2;
double sai = tong / soNguoi;   //? Hai số đều là `int` nên phần lẻ đã mất **trước khi** cất vào hộp `double`.
double dung = (double)tong / soNguoi;   //? `tong` được đổi sang `double` trước, nên phép chia giữ phần lẻ.
Console.WriteLine(sai);
Console.WriteLine(dung);   //? Máy đặt vùng Việt Nam in số lẻ bằng dấu phẩy.
:::

## 4. Thứ tự tính
Giống như trong toán ở trường: `*`, `/`, `%` làm **trước**, `+`, `-` làm **sau**. Các phép cùng mức thì làm từ **trái sang phải**. Ngoặc `( )` làm trước tất cả.

:::fig Hình 3. Ngoặc thay đổi thứ tự tính
{{order}}
:::

Ví dụ hay gặp: tính trung bình hai số. `a + b / 2` là **sai** (máy chia `b` cho 2 trước rồi mới cộng `a`). Đúng phải là `(a + b) / 2`.

Mẹo: khi không chắc, **cứ thêm ngoặc**. Ngoặc thừa không làm sai gì cả, mà còn giúp người đọc dễ hiểu.

## 5. Ba cách dùng `%` rất hữu ích
### Kiểm tra chẵn lẻ
Số chẵn chia 2 dư 0, số lẻ chia 2 dư 1:
- `8 % 2` = `0` → 8 chẵn.
- `7 % 2` = `1` → 7 lẻ.

Ở Level 5 bạn sẽ viết `if (n % 2 == 0)` để chương trình tự quyết định "chẵn thì làm gì, lẻ thì làm gì".

### Tách chữ số
:::fig Hình 4. % 10 lấy chữ số cuối, / 10 bỏ chữ số cuối
{{digits}}
:::

- `n % 10` → chữ số **cuối** (hàng đơn vị). `472 % 10` = `2`.
- `n / 10` → **bỏ** chữ số cuối. `472 / 10` = `47`.
- Ghép lại: `n / 10 % 10` → chữ số hàng chục. `472 / 10 % 10` = `47 % 10` = `7`.
- `n / 100` → chữ số hàng trăm (với số có 3 chữ số). `472 / 100` = `4`.

### Đổi đơn vị
```csharp
int tongPhut = 135;
int gio = tongPhut / 60;    // 2
int phut = tongPhut % 60;   // 15
Console.WriteLine($"{gio} gio {phut} phut");   // 2 gio 15 phut
```
Chia lấy phần nguyên ra đơn vị lớn, chia lấy dư ra phần còn lại.

:::chay Đổi phút thành giờ và phút
@@CHON: Thử với số phút
int tongPhut = ⟦135|200|45⟧;
int gio = tongPhut / 60;   //? Phần lẻ bị bỏ, còn lại số giờ tròn.
int phut = tongPhut % 60;   //? Phần dư chính là số phút lẻ.
Console.WriteLine($"{gio} gio {phut} phut");
:::

## Lỗi hay gặp
Kéo thanh giữa mỗi khung để so bản sai (bên trái) với bản đã sửa (bên phải).

### 1. Quên rằng int / int bỏ phần lẻ
:::doi int chia int
Console.WriteLine([[7]] / 2);
KQ: 3
---
Console.WriteLine([[7.0]] / 2);
KQ: 3,5
:::
`7 / 2` ra `3`. Cần `3.5` thì dùng `7.0 / 2` hoặc `(double)a / b`.

### 2. Ép kiểu sau khi chia
:::doi Ép kiểu sau khi đã chia
int a = 7, b = 2;
double tb = [[(double)(a / b)]];
Console.WriteLine(tb);
KQ: 3
---
int a = 7, b = 2;
double tb = [[(double)a]] / b;
Console.WriteLine(tb);
KQ: 3,5
:::
`(double)(7 / 2)` vẫn ra `3`, vì phép chia trong ngoặc làm trước. Đặt `(double)` ngay trước **một số**, không phải trước cả phép chia.

### 3. Quên ngoặc khi tính trung bình
:::doi Trung bình cộng thiếu ngoặc
int a = 4, b = 6;
Console.WriteLine([[a + b]] / 2);
KQ: 7
---
int a = 4, b = 6;
Console.WriteLine([[(a + b)]] / 2);
KQ: 5
:::
`a + b / 2` khác `(a + b) / 2`. Luôn đặt ngoặc quanh phần cần cộng trước.

### 4. Chia cho 0
:::doi Số chia bằng 0
NHAN: Sai | Số chia khác 0
int a = [[0]];
Console.WriteLine(5 / a);
NGOAILE: DivideByZeroException: Attempted to divide by zero.
---
int a = [[2]];
Console.WriteLine(5 / a);
KQ: 2
:::
Chương trình **dừng giữa chừng** và báo `DivideByZeroException: Attempted to divide by zero.` ("chia cho 0"). Nếu viết thẳng `5 / 0`, Rider báo đỏ ngay: `Division by constant zero`. Trước khi chia, phải chắc số chia khác 0 (Level 5 dạy cách kiểm tra).

### 5. Dùng dấu `x` hoặc `:` thay `*` và `/`
:::doi Dấu x thay cho dấu *
Console.WriteLine(3 [[x]] 4);
LOI: Syntax error, ',' expected
---
Console.WriteLine(3 [[*]] 4);
KQ: 12
:::
`3 x 4` hay `8 : 2` không phải phép tính trong C#, Rider sẽ báo lỗi đỏ. Nhân là `*`, chia là `/`.

## Tóm tắt bài học
| Viết | Kết quả | Ghi nhớ |
|---|---|---|
| `17 / 5` | `3` | int / int → bỏ phần lẻ |
| `17 % 5` | `2` | phần dư |
| `17.0 / 5` | `3.4` | có double → kết quả double |
| `(double)a / b` | có phần lẻ | ép kiểu **trước** khi chia |
| `2 + 3 * 4` | `14` | `* / %` trước, `+ -` sau |
| `n % 2 == 0` | | n chẵn |
| `n % 10`, `n / 10` | | chữ số cuối, bỏ chữ số cuối |

## Tự kiểm tra
:::reveal Câu 1. 23 / 4 và 23 % 4 bằng bao nhiêu?
`5` và `3` (vì 4 × 5 = 20, dư 3).
:::

:::reveal Câu 2. 10 - 2 * 3 + 1 bằng bao nhiêu?
`5`. Nhân trước: `2 * 3` = 6. Rồi từ trái sang phải: `10 - 6` = 4, `4 + 1` = 5.
:::

:::reveal Câu 3. Có int diem = 17, soBai = 2. Viết dòng tính điểm trung bình có phần lẻ.
`double tb = (double)diem / soBai;` → `8.5`.
:::

:::reveal Câu 4. Lấy chữ số hàng chục của 5832 thế nào?
`5832 / 10 % 10` = `583 % 10` = `3`.
:::

## Thử thay đổi trong Rider
1. Gõ đoạn code ở phần 1, đổi `a` thành `20` và `b` thành `6`, đoán trước kết quả 5 dòng rồi chạy.
2. Viết `double tb = 7 / 2;` rồi in ra. Sửa để ra `3.5`.
3. In `135` phút thành `2 gio 15 phut`, rồi thử với `200` phút.
