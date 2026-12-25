--- THEORY t6a | for và while
## Bạn sẽ học được gì
- Cho máy **lặp lại** một việc nhiều lần mà chỉ viết code một lần.
- Dùng `for` khi biết trước số lần lặp, `while` khi lặp tới lúc điều kiện thay đổi, `do-while` khi cần chạy ít nhất một lần.
- Dùng mẫu **cộng dồn** và **đếm** rất hay gặp.
- Tránh vòng lặp vô tận và lỗi lệch một lần.

:::note Bạn cần biết trước
Điều kiện và so sánh (Level 5), `++` và `+=` (Level 3).
:::

## 1. Vì sao cần vòng lặp?
Muốn in `Lan 1` tới `Lan 5`, bạn có thể viết 5 dòng `Console.WriteLine`. Nhưng nếu cần 1000 lần thì sao? **Vòng lặp** cho phép viết việc cần làm **một lần**, rồi bảo máy lặp lại bao nhiêu lần tùy ý.

## 2. Vòng for: khi biết trước số lần
```csharp
for (int i = 1; i <= 5; i++)
{
    Console.WriteLine($"Lan {i}");
}
```
:::reveal Xem kết quả
```text
Lan 1
Lan 2
Lan 3
Lan 4
Lan 5
```
:::

:::fig Hình 1. Ba phần trong ngoặc của for, và thân vòng lặp
{{parts}}
:::

Trong ngoặc của `for` có ba phần, cách nhau bằng dấu **chấm phẩy**:
1. **Bắt đầu** `int i = 1`: tạo biến đếm `i`, chạy **một lần** lúc đầu.
2. **Điều kiện** `i <= 5`: kiểm tra **trước mỗi vòng**. Đúng thì làm thân vòng lặp, sai thì thoát.
3. **Bước nhảy** `i++`: chạy **sau mỗi vòng**, tăng `i` thêm 1.

Thứ tự máy chạy: ① → ② → ③ → ④ → ② → ③ → ④ → … cho tới khi ② sai.

:::fig Hình 2. Theo dõi i qua từng vòng
{{trace}}
:::

Bấm từng bước để thấy máy nhảy qua lại giữa dòng `for` và thân vòng lặp:

:::chay Vòng for chạy theo thứ tự nào?
for (int i = 1; i <= 5; i++)
{
    Console.WriteLine($"Lan {i}");
}
Console.WriteLine("Het");
:::

Chú ý dòng cuối: `i` tăng tới `6`, điều kiện `6 <= 5` sai nên vòng lặp kết thúc. Thân vòng lặp chạy đúng **5 lần**.

Tên `i` là thói quen của người lập trình (viết tắt "index", chỉ số). Bạn có thể đặt tên khác như `lan`, `so`.

### Biến thể hay dùng
```csharp
for (int i = 0; i < 5; i++) { }     // 0,1,2,3,4: van 5 lan
for (int i = 10; i >= 1; i--) { }   // dem nguoc 10 -> 1
for (int i = 0; i <= 20; i += 5) { } // 0,5,10,15,20: buoc nhay 5
```

## 3. Mẫu cộng dồn và đếm
Tính tổng 1 + 2 + … + 100:
```csharp
int sum = 0;
for (int i = 1; i <= 100; i++)
{
    sum += i;
}
Console.WriteLine(sum);   // 5050
```
Biến `sum` giống một **cái giỏ** ban đầu rỗng (`0`). Mỗi vòng bỏ thêm `i` vào giỏ. Hết vòng lặp, giỏ chứa tổng.

| Sau vòng | i | sum |
|---|---|---|
| (trước khi lặp) | | 0 |
| 1 | 1 | 1 |
| 2 | 2 | 3 |
| 3 | 3 | 6 |
| … | … | … |
| 100 | 100 | 5050 |

Bản thu nhỏ, cộng từ 1 tới 4, để bạn bấm từng bước và nhìn cái giỏ `sum` đầy dần:

:::chay Cộng dồn vào giỏ sum
int sum = 0;
for (int i = 1; i <= 4; i++)
{
    sum += i;
}
Console.WriteLine(sum);
:::

Mẫu **đếm** cũng vậy, nhưng chỉ cộng 1 khi gặp thứ cần đếm:
```csharp
int dem = 0;
for (int i = 1; i <= 20; i++)
{
    if (i % 3 == 0) { dem++; }
}
Console.WriteLine(dem);   // 6 so chia het cho 3
```
**Quan trọng:** biến giỏ (`sum`, `dem`) phải tạo **trước** vòng lặp, với giá trị `0`. Tạo bên trong thì mỗi vòng nó bị đặt lại về 0.

## 4. Vòng while: lặp khi điều kiện còn đúng
Khi **không biết trước** phải lặp bao nhiêu lần, chỉ biết "lặp tới khi nào", dùng `while` ("trong khi"):
```csharp
int n = 1234, count = 0;
while (n > 0)
{
    n /= 10;
    count++;
}
Console.WriteLine(count); // 4 chu so
```
:::fig Hình 3. Đếm chữ số: mỗi vòng bỏ một chữ số cuối
{{whileloop}}
:::

:::chay Đếm số chữ số
@@CHON: Thử với n
int n = ⟦1234|50|0⟧;
int count = 0;
while (n > 0)
{
    n /= 10;   //? Chia số nguyên cho 10 là bỏ đi chữ số cuối.
    count++;
}
Console.WriteLine(count);
:::

`while (dieu_kien) { ... }`: kiểm tra điều kiện, đúng thì làm thân, rồi quay lại kiểm tra tiếp. Bên trong thân **phải có gì đó làm điều kiện thay đổi** (ở đây là `n /= 10`), nếu không vòng lặp chạy mãi.

Mọi vòng `for` đều viết lại được bằng `while`:
```csharp
int i = 1;            // bat dau
while (i <= 5)        // dieu kien
{
    Console.WriteLine($"Lan {i}");
    i++;              // buoc nhay
}
```

## 5. Vòng do-while: làm trước, hỏi sau
```csharp
int x;
do
{
    Console.Write("Nhap so duong: ");
    x = int.Parse(Console.ReadLine());
} while (x <= 0);
```
:::fig Hình 4. while kiểm tra trước, do-while kiểm tra sau
{{dowhile}}
:::

Giả sử người dùng gõ `-3`, rồi `7`:

:::chay Hỏi cho tới khi nhập đúng
@@IN: -3
@@IN: 7
int x;
do
{
    Console.Write("Nhap so duong: ");
    x = int.Parse(Console.ReadLine());
} while (x <= 0);
Console.WriteLine($"Ban nhap {x}");
:::

`do-while` chạy thân **ít nhất một lần**, rồi mới kiểm tra điều kiện. Rất hợp với việc "hỏi người dùng cho tới khi họ nhập đúng": phải hỏi ít nhất một lần rồi mới biết đúng hay sai. Chú ý có dấu `;` sau `while (...)` ở cuối.

## Lỗi hay gặp
Kéo thanh giữa mỗi khung để so bản sai (bên trái) với bản đã sửa (bên phải).

### 1. Vòng lặp vô tận
:::doi Quên i++ trong while
int i = 1;
while (i <= 5)
{
    Console.WriteLine(i);[[ ]]
}
@@LAP
KQ: 1
KQ: 1
KQ: 1
KQ: ... (in số 1 mãi không dừng)
---
int i = 1;
while (i <= 5)
{
    Console.WriteLine(i);
    [[i++;]]
}
KQ: 1
KQ: 2
KQ: 3
KQ: 4
KQ: 5
:::
Chương trình in số 1 không ngừng. Trong Rider, bấm nút **Stop** (hình vuông đỏ) ở khung Run để dừng. Sửa: thêm `i++;` vào thân.

### 2. Lệch một lần
:::doi Muốn 5 lần nhưng chỉ chạy 4
for (int i = 1; [[i < 5]]; i++)
{
    Console.Write(i + " ");
}
KQ: 1 2 3 4
---
for (int i = 1; [[i <= 5]]; i++)
{
    Console.Write(i + " ");
}
KQ: 1 2 3 4 5
:::
`for (int i = 1; i < 5; i++)` chỉ chạy **4** lần (1, 2, 3, 4). Muốn có 5 phải là `i <= 5`. Khi không chắc, kẻ bảng như Hình 2 cho vòng đầu và vòng cuối.

### 3. Dấu `;` ngay sau for / while
:::doi Dấu ; ngay sau for (...)
for (int i = 0; i < 3; i++)[[;]]
{
    Console.WriteLine("Xin chao");
}
KQ: Xin chao
---
for (int i = 0; i < 3; i++)
{
    Console.WriteLine("Xin chao");
}
KQ: Xin chao
KQ: Xin chao
KQ: Xin chao
:::
`for (int i = 0; i < 5; i++);` → vòng lặp có thân **rỗng**, khối `{ }` phía sau chỉ chạy một lần. Không đặt `;` sau `for (...)` hay `while (...)` (chỉ `do-while` mới có `;` ở cuối).

### 4. Tạo biến cộng dồn bên trong vòng lặp
:::doi Biến cộng dồn tạo bên trong vòng lặp
for (int i = 1; i <= 3; i++)
{
    [[int sum = 0;]]
    sum += i;
}
Console.WriteLine([[sum]]);
LOI: The name 'sum' does not exist in the current context
---
[[int sum = 0;]]
for (int i = 1; i <= 3; i++)
{
    sum += i;
}
Console.WriteLine(sum);
KQ: 6
:::
`for (...) { int sum = 0; sum += i; }` → mỗi vòng `sum` lại về 0, và ra khỏi vòng lặp thì không dùng được `sum`. Tạo `sum` **trước** vòng lặp.

### 5. Dùng dấu phẩy thay chấm phẩy trong for
:::doi Dấu phẩy thay dấu chấm phẩy trong for
for (int i = 1[[,]] i <= 5[[,]] i++)
{
    Console.Write(i);
}
LOI: Invalid expression term ','
---
for (int i = 1[[;]] i <= 5[[;]] i++)
{
    Console.Write(i);
}
KQ: 12345
:::
`for (int i = 1, i <= 5, i++)` là sai. Ba phần cách nhau bằng **dấu chấm phẩy** `;`.

## Tóm tắt bài học
```csharp
for (int i = 1; i <= n; i++) { /* lap n lan */ }

while (dieuKien) { /* nho thay doi dieuKien ben trong */ }

do { /* chay it nhat 1 lan */ } while (dieuKien);

int sum = 0;                       // gio tao TRUOC vong lap
for (int i = 1; i <= 100; i++) sum += i;
```
- Biết số lần → `for`. Lặp tới khi điều kiện đổi → `while`. Cần chạy ít nhất 1 lần → `do-while`.

## Tự kiểm tra
:::reveal Câu 1. for (int i = 0; i < 3; i++) chạy mấy lần, i nhận những giá trị nào?
3 lần, `i` = 0, 1, 2.
:::

:::reveal Câu 2. Tổng sau vòng lặp: int s = 0; for (int i = 2; i <= 8; i += 2) s += i;
`2 + 4 + 6 + 8` = `20`.
:::

:::reveal Câu 3. Đoạn int k = 10; while (k > 0) { k -= 3; } chạy mấy vòng, k cuối cùng bằng mấy?
4 vòng: 10 → 7 → 4 → 1 → -2. `k = -2`.
:::

## Thử thay đổi trong Rider
1. In bảng cửu chương 7 (`7 x 1 = 7` … `7 x 10 = 70`) bằng `for`.
2. Tính tổng các số lẻ từ 1 tới 99.
3. Cố ý bỏ `i++` trong vòng `while` để thấy vòng lặp vô tận, rồi bấm Stop.
