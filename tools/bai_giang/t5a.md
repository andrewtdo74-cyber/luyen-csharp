--- THEORY t5a | if / else và toán tử so sánh
## Bạn sẽ học được gì
- Cho chương trình **tự quyết định** làm việc này hay việc kia bằng `if` / `else`.
- So sánh hai giá trị bằng `==  !=  >  <  >=  <=`.
- Ghép nhiều điều kiện bằng `&&` (VÀ), `||` (HOẶC), `!` (KHÔNG).
- Tránh các lỗi kinh điển: nhầm `=` với `==`, đặt `;` sau `if`.

:::note Bạn cần biết trước
Kiểu `bool` (`true` / `false`, Level 2), phép `%` (Level 3), đọc số người dùng gõ (Level 4).
:::

## 1. Chương trình biết rẽ nhánh
Đến giờ, chương trình luôn chạy **mọi dòng** từ trên xuống. Nhưng thực tế ta hay cần: "**nếu** điểm từ 80 trở lên **thì** in Gioi, **ngược lại** thì in Chua gioi". Đây gọi là **rẽ nhánh**: tùy tình huống mà chương trình đi đường này hay đường kia.

```csharp
int score = 75;
if (score >= 80)
{
    Console.WriteLine("Gioi");
}
else
{
    Console.WriteLine("Chua gioi");
}
```
:::fig Hình 1. Các phần của if / else
{{parts}}
:::

- `if` nghĩa là "nếu". Sau `if` là **điều kiện** đặt trong ngoặc tròn `( )`. Điều kiện là một câu hỏi có câu trả lời `true` (đúng) hoặc `false` (sai).
- Cặp ngoặc nhọn `{ }` ngay sau là **khối lệnh**: những dòng chỉ chạy khi điều kiện **đúng**.
- `else` nghĩa là "ngược lại": khối lệnh sau `else` chỉ chạy khi điều kiện **sai**. `else` có thể bỏ đi nếu khi sai không cần làm gì.

Với `score = 75`: `75 >= 80` là sai, nên máy bỏ qua khối đầu và chạy khối `else`, in `Chua gioi`.

:::tip Thụt lề
Các dòng bên trong `{ }` được thụt vào 4 ô (Rider tự làm khi bạn nhấn Enter). Máy không cần thụt lề, nhưng người đọc cần: nhìn vào là biết dòng nào thuộc nhánh nào.
:::

## 2. Sáu phép so sánh
| Viết | Nghĩa | Ví dụ đúng |
|---|---|---|
| `==` | bằng | `5 == 5` |
| `!=` | khác | `5 != 3` |
| `>` | lớn hơn | `7 > 3` |
| `<` | nhỏ hơn | `3 < 7` |
| `>=` | lớn hơn hoặc bằng | `5 >= 5` |
| `<=` | nhỏ hơn hoặc bằng | `4 <= 5` |

Kết quả của phép so sánh là một giá trị `bool`. Bạn có thể in thử: `Console.WriteLine(7 > 3);` in ra `True`.

:::fig Hình 2. Một dấu = và hai dấu == khác nhau hoàn toàn
{{eq}}
:::

So sánh chuỗi cũng dùng `==`: `if (mon == "Toan")`. Chú ý chuỗi phân biệt hoa thường: `"toan" == "Toan"` là `false`.

## 3. Nhiều nhánh: else if
Muốn phân loại nhiều mức, nối thêm `else if` ("ngược lại, nếu…"):
```csharp
int score = 75;
if (score >= 80)
{
    Console.WriteLine("Gioi");
}
else if (score >= 65)
{
    Console.WriteLine("Kha");
}
else
{
    Console.WriteLine("Trung binh");
}
```
:::fig Hình 3. Máy xét lần lượt từ trên xuống, dừng ở điều kiện đúng đầu tiên
{{flow}}
:::

Đổi điểm bằng các nút bên dưới, **đoán trước** máy sẽ đi vào nhánh nào, rồi bấm từng bước:

:::chay Máy rẽ vào nhánh nào?
@@CHON: Thử với score
int score = ⟦75|90|40⟧;
if (score >= 80)
{
    Console.WriteLine("Gioi");
}
else if (score >= 65)
{
    Console.WriteLine("Kha");
}
else
{
    Console.WriteLine("Trung binh");
}
Console.WriteLine("Xong");   //? Dòng này nằm ngoài các nhánh nên lúc nào cũng chạy.
:::

Quy tắc quan trọng: các nhánh được xét **từ trên xuống**. Gặp điều kiện **đúng đầu tiên** thì làm nhánh đó và **bỏ qua** tất cả các nhánh còn lại. Vì vậy với 75, dù `75 >= 50` cũng đúng, chương trình chỉ in `Kha`.

Hệ quả: thứ tự các nhánh rất quan trọng. Nếu đặt `score >= 65` **trước** `score >= 80`, thì điểm 90 sẽ rơi vào nhánh `Kha` (vì `90 >= 65` đúng trước). Luôn xếp điều kiện **chặt nhất** lên trước.

## 4. Ghép điều kiện: && (VÀ), || (HOẶC), ! (KHÔNG)
| Viết | Đọc là | Đúng khi |
|---|---|---|
| `a && b` | a **và** b | **cả hai** đều đúng |
| `a \|\| b` | a **hoặc** b | **ít nhất một** đúng |
| `!a` | **không** a | a sai |

:::fig Hình 4. && giống hai công tắc nối tiếp, || giống hai công tắc song song
{{logic}}
:::

```csharp
int tuoi = 20;
bool coCmnd = true;
if (tuoi >= 18 && coCmnd)
{
    Console.WriteLine("Duoc vao");
}

string ngay = "Sat";
if (ngay == "Sat" || ngay == "Sun")
{
    Console.WriteLine("Cuoi tuan");
}
```

:::chay Hai điều kiện ghép lại
@@CHON: Thử với tuổi
int tuoi = ⟦20|15⟧;
bool coVe = true;
if (tuoi >= 18 && coVe)   //? Với `&&`, cả hai vế phải đúng thì cả câu mới đúng.
{
    Console.WriteLine("Duoc vao");
}
if (tuoi < 18 || !coVe)   //? Với `||`, chỉ cần một vế đúng là đủ. `!` đổi đúng thành sai.
{
    Console.WriteLine("Khong duoc vao");
}
:::

Dấu `&&` gõ bằng **Shift + 7** hai lần. Dấu `||` là phím `\` (trên phím Enter) giữ **Shift**, gõ hai lần.

Kiểm tra một số nằm **trong khoảng**: `x >= 1 && x <= 10`. Không viết được `1 <= x <= 10` như trong toán.

## Lỗi hay gặp
Kéo thanh giữa mỗi khung để so bản sai (bên trái) với bản đã sửa (bên phải).

### 1. Viết `=` thay cho `==`
:::doi = (gán) thay cho == (so sánh)
int x = 5;
if (x [[=]] 5)
{
    Console.WriteLine("Bang 5");
}
LOI: Cannot implicitly convert type 'int' to 'bool'
---
int x = 5;
if (x [[==]] 5)
{
    Console.WriteLine("Bang 5");
}
KQ: Bang 5
:::
`if (x = 5)` → Rider báo `Cannot implicitly convert type 'int' to 'bool'`: điều kiện phải là câu hỏi đúng/sai, mà `x = 5` là lệnh gán. Sửa: `if (x == 5)`.

### 2. Đặt dấu `;` ngay sau `if (...)`
:::doi Dấu ; ngay sau if (...)
int x = 2;
if (x > 5)[[;]]
{
    Console.WriteLine("Lon");
}
Console.WriteLine("Xong");
VANG: Possible mistaken empty statement
KQ: Lon
KQ: Xong
---
int x = 2;
if (x > 5)
{
    Console.WriteLine("Lon");
}
Console.WriteLine("Xong");
KQ: Xong
:::
Dấu `;` làm `if` kết thúc ngay, khối `{ }` phía sau thành khối thường, luôn chạy. Rider chỉ gạch vàng cảnh báo `Possible mistaken empty statement`. Không bao giờ đặt `;` sau `if (...)`.

### 3. Viết khoảng như trong toán
:::doi Viết khoảng như trong toán
int x = 5;
if ([[1 < x < 10]])
{
    Console.WriteLine("Trong khoang");
}
LOI: Operator '<' cannot be applied to operands of type 'bool' and 'int'
---
int x = 5;
if ([[x > 1 && x < 10]])
{
    Console.WriteLine("Trong khoang");
}
KQ: Trong khoang
:::
`if (1 < x < 10)` → Rider báo `Operator '<' cannot be applied to operands of type 'bool' and 'int'`. Sửa: `if (x > 1 && x < 10)`.

### 4. Sai thứ tự else if
:::doi Điều kiện rộng đứng trước
int diem = 95;
if (diem [[>= 50]])
    Console.WriteLine("Dat");
else if (diem [[>= 90]])
    Console.WriteLine("Gioi");
KQ: Dat
---
int diem = 95;
if (diem [[>= 90]])
    Console.WriteLine("Gioi");
else if (diem [[>= 50]])
    Console.WriteLine("Dat");
KQ: Gioi
:::
Điều kiện rộng đặt trước điều kiện hẹp thì nhánh sau không bao giờ chạy tới. Xếp từ chặt tới lỏng.

### 5. Bỏ `{ }` khi khối có nhiều dòng
:::doi if không có { } quản hai dòng
int x = 2;
if (x > 5)
    Console.WriteLine("Lon");
    [[Console.WriteLine("Rat lon");]]
Console.WriteLine("Het");
KQ: Rat lon
KQ: Het
---
int x = 2;
if (x > 5)
[[{]]
    Console.WriteLine("Lon");
    Console.WriteLine("Rat lon");
[[}]]
Console.WriteLine("Het");
KQ: Het
:::
Nếu không có `{ }`, `if` chỉ quản **một dòng** ngay sau nó. Dòng thứ hai luôn chạy, dù thụt lề trông như thuộc `if`. Thói quen an toàn: **luôn** viết `{ }`.

## Tóm tắt bài học
```csharp
if (dieuKien1)
{
    // chay khi dieuKien1 dung
}
else if (dieuKien2)
{
    // chay khi dieuKien1 sai va dieuKien2 dung
}
else
{
    // chay khi tat ca deu sai
}
```
- So sánh: `==  !=  >  <  >=  <=`. Gán là `=`, so sánh là `==`.
- `&&` cả hai đúng; `||` một trong hai đúng; `!` đảo ngược.
- Xét từ trên xuống, dừng ở nhánh đúng đầu tiên.

## Tự kiểm tra
:::reveal Câu 1. Với n = 0, đoạn if (n > 0) {...} else if (n < 0) {...} else {...} chạy nhánh nào?
Nhánh `else` cuối cùng, vì `0 > 0` và `0 < 0` đều sai.
:::

:::reveal Câu 2. Viết điều kiện "n là số chẵn và lớn hơn 10".
`n % 2 == 0 && n > 10`
:::

:::reveal Câu 3. Với tuoi = 16, biểu thức tuoi >= 18 || tuoi == 16 đúng hay sai?
Đúng (`true`): vế sau `tuoi == 16` đúng, với `||` một vế đúng là đủ.
:::

## Thử thay đổi trong Rider
1. Gõ ví dụ ở phần 3, đổi `score` thành 90, 65, 64, 0 và đoán kết quả trước khi chạy.
2. Đổi chỗ hai nhánh `>= 80` và `>= 65`, chạy với 90: kết quả sai thế nào?
3. Viết chương trình hỏi một số, in `Chan` hoặc `Le` (dùng `%` và `if`).
