--- THEORY t7b | Mảng hai chiều
## Bạn sẽ học được gì
- Mảng hai chiều là gì: một **bảng** có hàng và cột.
- Tạo bảng, đọc và sửa một ô bằng `m[hàng, cột]`.
- Lấy số hàng, số cột bằng `GetLength`.
- Duyệt cả bảng bằng hai vòng `for` lồng nhau.

:::note Bạn cần biết trước
Mảng một chiều (bài trước) và vòng lặp lồng nhau (Level 6).
:::

## 1. Từ dãy tủ sang cái bảng
Mảng một chiều giống **một hàng** tủ. Nhưng nhiều thứ có dạng **bảng**: bảng điểm (học sinh × môn), ghế rạp phim (hàng × ghế), bàn cờ caro.

Mảng hai chiều là một bảng: mỗi ô được xác định bằng **hai** số, **số hàng** và **số cột**. Giống vé xem phim ghi "Hàng 1, Ghế 2".

:::fig Hình 1. Bảng m có 2 hàng, 3 cột; m[1, 2] là ô hàng 1, cột 2
{{bang}}
:::

Hàng và cột đều **đếm từ 0**, như mảng một chiều.

## 2. Tạo mảng hai chiều
Dấu hiệu là **một dấu phẩy** trong ngoặc vuông: `int[,]`.

Cách 1: biết sẵn giá trị, viết từng hàng trong một cặp `{ }`:
```csharp
int[,] m = {
    { 1, 2, 3 },   // hang 0
    { 4, 5, 6 }    // hang 1
};
```
Cách 2: chỉ biết kích thước:
```csharp
int[,] diem = new int[3, 4];   // 3 hang, 4 cot, moi o la 0
```
Số đầu là **số hàng**, số sau là **số cột**. Bảng này có 3 × 4 = 12 ô.

## 3. Đọc và sửa một ô
```csharp
Console.WriteLine(m[1, 2]);   // 6  (hang 1, cot 2)
Console.WriteLine(m[0, 0]);   // 1  (o goc tren trai)
m[0, 1] = 20;                 // sua o hang 0, cot 1
```
Luôn nhớ thứ tự: **hàng trước, cột sau**. Hai số cách nhau bằng dấu phẩy, nằm **chung** một cặp ngoặc vuông.

:::reveal Đoán trước: với bảng m ở trên (chưa sửa), m[0, 2] + m[1, 0] bằng bao nhiêu?
`m[0, 2]` là 3, `m[1, 0]` là 4. Tổng là `7`.
:::

## 4. Bảng có mấy hàng, mấy cột?
```csharp
int rows = m.GetLength(0);   // 2  (so hang)
int cols = m.GetLength(1);   // 3  (so cot)
Console.WriteLine(m.Length); // 6  (tong so o)
```
- `GetLength(0)`: độ dài theo chiều thứ nhất, tức **số hàng**.
- `GetLength(1)`: độ dài theo chiều thứ hai, tức **số cột**.
- `Length`: **tổng số ô** (hàng × cột), ít khi dùng để duyệt.

*get length* = "lấy độ dài". Khác với `Length`, `GetLength` **có** ngoặc vì cần biết bạn hỏi chiều nào.

## 5. Duyệt cả bảng: hai vòng lồng
Vòng ngoài đi qua **từng hàng**, vòng trong đi qua **từng cột** của hàng đó. Đây đúng là vòng lặp lồng ở Level 6.
```csharp
for (int r = 0; r < rows; r++)
{
    for (int c = 0; c < cols; c++)
    {
        Console.Write(m[r, c] + " ");
    }
    Console.WriteLine();   // het mot hang thi xuong dong
}
```
:::reveal Xem kết quả
```text
1 2 3
4 5 6
```
:::

:::fig Hình 2. Thứ tự đi qua các ô: hết hàng 0 rồi mới sang hàng 1
{{thutu}}
:::

Tên biến `r` (row = hàng) và `c` (column = cột) giúp bạn khỏi nhầm.

## 6. Ví dụ: tổng từng hàng
Bảng điểm: mỗi hàng là một học sinh, mỗi cột là một môn. Tính tổng điểm từng bạn:
```csharp
for (int r = 0; r < rows; r++)
{
    int s = 0;                       // dat lai 0 cho moi hang
    for (int c = 0; c < cols; c++)
    {
        s += m[r, c];
    }
    Console.WriteLine($"Hang {r}: {s}");
}
```
:::reveal Xem kết quả
```text
Hang 0: 6
Hang 1: 15
```
`int s = 0;` đặt **trong** vòng ngoài, nên mỗi hàng bắt đầu cộng lại từ 0.
:::

Muốn tổng **cả bảng** thì có thể dùng `foreach`, nó đi qua mọi ô theo thứ tự hàng:
```csharp
int tong = 0;
foreach (int v in m) tong += v;
Console.WriteLine(tong);   // 21
```

## Lỗi hay gặp
Kéo thanh giữa mỗi khung để so bản sai (bên trái) với bản đã sửa (bên phải).

### 1. Viết m[1][2]
:::doi Viết m[1][2] cho mảng hai chiều
int[,] m = { { 1, 2, 3 }, { 4, 5, 6 } };
Console.WriteLine(m⟦[1][2]⟧);
LOI: Wrong number of indices inside []; expected 2
---
int[,] m = { { 1, 2, 3 }, { 4, 5, 6 } };
Console.WriteLine(m⟦[1, 2]⟧);
KQ: 6
:::
`m[1][2]` là cách viết của loại mảng khác. Với `int[,]` thì Rider báo **CS0022**: *Wrong number of indices inside []; expected 2* ("Sai số lượng chỉ số trong [], cần 2"). Viết `m[1, 2]`.

### 2. Đảo hàng và cột
:::doi Đảo hàng và cột
int[,] m = { { 1, 2, 3 }, { 4, 5, 6 } };
for (int r = 0; r < m.GetLength(0); r++)
{
    for (int c = 0; c < m.GetLength(1); c++)
        Console.Write(m⟦[c, r]⟧ + " ");
    Console.WriteLine();
}
KQ: 1 4
NGOAILE: IndexOutOfRangeException: Index was outside the bounds of the array.
---
int[,] m = { { 1, 2, 3 }, { 4, 5, 6 } };
for (int r = 0; r < m.GetLength(0); r++)
{
    for (int c = 0; c < m.GetLength(1); c++)
        Console.Write(m⟦[r, c]⟧ + " ");
    Console.WriteLine();
}
KQ: 1 2 3
KQ: 4 5 6
:::
Viết `m[c, r]` thay vì `m[r, c]` → kết quả sai hoặc vượt chỉ số. Nhớ: **hàng trước, cột sau**.

### 3. Nhầm GetLength(0) và GetLength(1)
:::doi Nhầm GetLength(0) và GetLength(1)
int[,] m = { { 1, 2, 3 }, { 4, 5, 6 } };
for (int r = 0; r < m.GetLength([[1]]); r++)
{
    for (int c = 0; c < m.GetLength([[0]]); c++)
        Console.Write(m[r, c] + " ");
    Console.WriteLine();
}
KQ: 1 2
KQ: 4 5
NGOAILE: IndexOutOfRangeException: Index was outside the bounds of the array.
---
int[,] m = { { 1, 2, 3 }, { 4, 5, 6 } };
for (int r = 0; r < m.GetLength([[0]]); r++)
{
    for (int c = 0; c < m.GetLength([[1]]); c++)
        Console.Write(m[r, c] + " ");
    Console.WriteLine();
}
KQ: 1 2 3
KQ: 4 5 6
:::
Vòng hàng phải dừng ở `GetLength(0)`, vòng cột dừng ở `GetLength(1)`. Bảng vuông (3×3) thì nhầm cũng không lộ, bảng chữ nhật thì sẽ báo `IndexOutOfRangeException` khi chạy.

### 4. Đặt WriteLine() sai chỗ
:::doi WriteLine() nằm trong vòng cột
int[,] m = { { 1, 2, 3 }, { 4, 5, 6 } };
for (int r = 0; r < m.GetLength(0); r++)
{
    for (int c = 0; c < m.GetLength(1); c++)
    {
        Console.Write(m[r, c] + " ");
        [[Console.WriteLine();]]
    }
}
KQ: 1
KQ: 2
KQ: 3
KQ: 4
KQ: 5
KQ: 6
---
int[,] m = { { 1, 2, 3 }, { 4, 5, 6 } };
for (int r = 0; r < m.GetLength(0); r++)
{
    for (int c = 0; c < m.GetLength(1); c++)
    {
        Console.Write(m[r, c] + " ");
    }
    [[Console.WriteLine();]]
}
KQ: 1 2 3
KQ: 4 5 6
:::
Giống Level 6: `Console.WriteLine();` nằm **sau** vòng cột, **trong** vòng hàng.

## Tóm tắt bài học
```csharp
int[,] grid = new int[2, 3];  // 2 hang, 3 cot
int[,] m = {
    { 1, 2, 3 },
    { 4, 5, 6 }
};
Console.WriteLine(m[1, 2]);   // 6

int rows = m.GetLength(0);    // 2
int cols = m.GetLength(1);    // 3
for (int r = 0; r < rows; r++)
{
    for (int c = 0; c < cols; c++)
        Console.Write(m[r, c] + " ");
    Console.WriteLine();
}
```

## Tự kiểm tra
:::reveal Câu 1. int[,] a = new int[4, 5]; có bao nhiêu ô? a.GetLength(1) là mấy?
20 ô. `GetLength(1)` là 5 (số cột).
:::

:::reveal Câu 2. Ô ở góc dưới phải của bảng 4 hàng 5 cột có chỉ số gì?
`a[3, 4]`.
:::

:::reveal Câu 3. Tính tổng từng cột thì vòng nào nằm ngoài?
Vòng **cột** nằm ngoài, vòng **hàng** nằm trong, và biến tổng đặt lại 0 cho mỗi cột.
:::

## Thử thay đổi trong Rider
1. Thêm hàng `{ 7, 8, 9 }` vào bảng `m` và chạy lại; vòng lặp tự in 3 hàng.
2. Tạo `char[,]` 3×3 làm bàn cờ caro với `'X'`, `'O'`, `'.'` rồi in ra.
3. In tổng từng **cột** của bảng `m`.
