--- THEORY t6b | break, continue và vòng lặp lồng
## Bạn sẽ học được gì
- Thoát khỏi vòng lặp sớm bằng `break`.
- Bỏ qua một vòng bằng `continue`.
- Đặt vòng lặp **bên trong** vòng lặp khác để làm bảng, vẽ hình.

:::note Bạn cần biết trước
Vòng `for`, `while` (bài trước) và `if` (Level 5).
:::

## 1. break: thoát hẳn vòng lặp
`break` nghĩa là "**dừng vòng lặp ngay, đi ra ngoài**". Bạn đã gặp nó trong `switch`. Trong vòng lặp, nó thường đi kèm `if`:
```csharp
for (int i = 1; i <= 100; i++)
{
    if (i * i > 50) break;
    Console.Write(i + " ");
}
// 1 2 3 4 5 6 7
```
Ý nghĩa: "in các số mà bình phương không vượt 50". Khi `i = 8`, `64 > 50`, gặp `break`, vòng lặp kết thúc dù còn tới 100.

Ứng dụng hay: **tìm** thứ gì đó, thấy rồi thì không cần tìm tiếp.

## 2. continue: bỏ qua vòng này
`continue` nghĩa là "**bỏ phần còn lại của vòng này, sang vòng kế tiếp**". Vòng lặp **không** kết thúc.
```csharp
for (int i = 1; i <= 10; i++)
{
    if (i % 3 == 0) continue; // bo qua phan con lai, sang vong ke
    if (i > 8) break;         // thoat han vong lap
    Console.Write(i + " ");
}
// 1 2 4 5 7 8
```
:::fig Hình 1. continue nhảy qua 3, 6, 9; break dừng hẳn ở 10
{{bc}}
:::

Theo từng vòng:
- `i` = 1, 2: không chia hết cho 3, không lớn hơn 8 → in.
- `i` = 3: chia hết cho 3 → `continue`, **không in**, sang `i = 4`.
- … tương tự với 6 và 9.
- `i` = 10: không chia hết cho 3, nhưng `10 > 8` → `break`, thoát.

:::tip Hai câu để nhớ
`break` = "nghỉ hẳn". `continue` = "bỏ lượt này, chơi tiếp lượt sau".
:::

## 3. Vòng lặp lồng nhau
Đặt một vòng lặp bên trong vòng lặp khác. Quy tắc: **vòng ngoài chạy 1 lần thì vòng trong chạy hết**.
```csharp
for (int row = 1; row <= 3; row++)
{
    for (int col = 1; col <= row; col++)
    {
        Console.Write("*");
    }
    Console.WriteLine();
}
```
:::reveal Xem kết quả
```text
*
**
***
```
:::

:::fig Hình 2. Mỗi hàng (row) chạy vòng trong (col) một lượt
{{nested}}
:::

- Vòng ngoài `row` quyết định **đang ở hàng nào**.
- Vòng trong `col` in các dấu `*` trên **hàng đó**. Vì điều kiện là `col <= row`, hàng 1 in 1 dấu, hàng 2 in 2 dấu…
- `Console.WriteLine()` nằm **ngoài** vòng trong nhưng **trong** vòng ngoài: in xong một hàng thì xuống dòng.

Ví dụ bảng cửu chương thu nhỏ:
```csharp
for (int a = 1; a <= 3; a++)
{
    for (int b = 1; b <= 3; b++)
    {
        Console.Write($"{a * b,4}");
    }
    Console.WriteLine();
}
```
:::reveal Xem kết quả
```text
   1   2   3
   2   4   6
   3   6   9
```
`{a * b,4}` (Level 4) cho mỗi số chiếm 4 ô để cột thẳng hàng.
:::

Số lần thân vòng trong chạy = số vòng ngoài × số vòng trong. Ở đây 3 × 3 = 9 lần.

:::warn break chỉ thoát vòng gần nhất
Trong vòng lặp lồng, `break` đặt ở vòng trong chỉ thoát **vòng trong**. Vòng ngoài vẫn chạy tiếp sang hàng kế.
:::

## Lỗi hay gặp
### 1. Đặt WriteLine() nhầm chỗ
Đặt `Console.WriteLine();` **bên trong** vòng trong thì mỗi dấu `*` nằm một dòng. Đặt **ngoài cả hai** vòng thì mọi dấu `*` nằm trên một dòng. Nó phải nằm sau vòng trong, trong vòng ngoài.

### 2. Dùng cùng tên biến cho hai vòng
`for (int i...)` lồng trong `for (int i...)` → Rider báo lỗi vì `i` đã có. Đặt tên khác: `row` / `col`, hoặc `i` / `j`.

### 3. Nhầm break với continue
Muốn bỏ qua một số nhưng dùng `break` → vòng lặp dừng luôn, các số sau không được xét. Kiểm tra lại: "dừng hẳn" hay "bỏ lượt này"?

### 4. continue trong while làm vòng lặp vô tận
```csharp
int i = 0;
while (i < 10)
{
    if (i == 5) continue;   // nhay ve dau, bo qua i++ ben duoi
    i++;
}
```
Khi `i = 5`, `continue` nhảy về đầu mà **chưa** chạy `i++`, nên `i` mãi là 5. Với `while`, hãy đặt lệnh thay đổi biến **trước** `continue`.

## Tóm tắt bài học
| Lệnh | Tác dụng |
|---|---|
| `break;` | thoát hẳn vòng lặp gần nhất |
| `continue;` | bỏ phần còn lại của vòng này, sang vòng kế |
| vòng lồng | ngoài 1 lần, trong chạy hết; thường ngoài = hàng, trong = cột |

## Tự kiểm tra
:::reveal Câu 1. for (int i = 1; i <= 6; i++) { if (i == 4) continue; Console.Write(i); } in ra gì?
`12356`.
:::

:::reveal Câu 2. Đổi continue ở câu 1 thành break thì in ra gì?
`123`.
:::

:::reveal Câu 3. Vòng ngoài chạy 4 lần, vòng trong chạy 5 lần. Thân vòng trong chạy tổng cộng mấy lần?
4 × 5 = 20 lần.
:::

## Thử thay đổi trong Rider
1. Sửa ví dụ tam giác sao để in 5 hàng.
2. In hình chữ nhật 3 hàng × 6 cột toàn dấu `#`.
3. In các số từ 1 tới 30, bỏ qua số chia hết cho 5, dừng khi gặp số lớn hơn 25.
