PHUT: 15
TOINAY: Dự án cuối khóa của lớp là Match-3 RPG, nên phần ôn này lấy ví dụ từ bàn cờ Match-3 thay cho game zombie. Bạn ôn mảng hai chiều, vòng lặp lồng nhau và cách tìm ba ô giống nhau.

=== Y Bàn cờ là mảng hai chiều
```csharp
char[,] ban =
{
    { 'R', 'G', 'B' },
    { 'R', 'R', 'G' },
};

Console.WriteLine(ban[1, 0]);
Console.WriteLine(ban.GetLength(0));
Console.WriteLine(ban.GetLength(1));

for (int h = 0; h < ban.GetLength(0); h++)
{
    string dong = "";

    for (int c = 0; c < ban.GetLength(1); c++)
    {
        dong += ban[h, c];
    }

    Console.WriteLine(dong);
}
```
```text
R
2
3
RGB
RRG
```

- `ban[hàng, cột]`: hàng trước, cột sau, đều đếm từ 0.
- `GetLength(0)` là số hàng, `GetLength(1)` là số cột.
- Vòng ngoài đi từng hàng. Với **mỗi** hàng, vòng trong đi hết các cột.

=== Y Tìm ba ô giống nhau theo hàng ngang
```csharp
string hang = "GRRRB";

for (int c = 0; c <= hang.Length - 3; c++)
{
    if (hang[c] == hang[c + 1] && hang[c] == hang[c + 2])
    {
        Console.WriteLine($"Khop tu cot {c}");
    }
}
```
```text
Khop tu cot 1
```

Vòng lặp dừng ở `Length - 3` vì mỗi lần xét nhìn **thêm hai ô phía trước**. Đi tới tận cuối thì `c + 2` sẽ vượt ra ngoài và báo lỗi. Tìm theo hàng dọc thì giữ nguyên cột, tăng hàng.

=== Y Đổi chỗ hai ô
```csharp
int a = 1;
int b = 2;

int tam = a;
a = b;
b = tam;
Console.WriteLine($"{a} {b}");

(a, b) = (b, a);
Console.WriteLine($"{a} {b}");
```
```text
2 1
1 2
```

Viết `a = b; b = a;` là sai, vì sau dòng đầu giá trị cũ của `a` đã mất. Cần một biến tạm, hoặc dùng cách viết `(a, b) = (b, a)`.

:::key Chia dự án thành bước nhỏ chạy được
Đừng viết cả game rồi mới bấm Play. Thứ tự gợi ý: vẽ bàn cờ, đổi hai ô, tìm ô khớp, xóa ô khớp, cho ô rơi xuống, điền ô mới. Sau **mỗi** bước đều có thứ để thử.
:::

=== HOI
--- Đoạn code này in ra gì?
```csharp
int[,] a = { { 1, 2, 3 }, { 4, 5, 6 } };
Console.WriteLine(a[1, 2]);
```
- `2`
- `5`
+ `6`
VISAO: Hàng 1 là hàng thứ hai `{4, 5, 6}`, cột 2 là phần tử thứ ba.
--- Bàn cờ 8 cột. Tìm 3 ô giống nhau theo hàng ngang thì cột bắt đầu chạy tới đâu?
- Tới 7
+ Tới 5
- Tới 6
VISAO: Bắt đầu ở cột 5 thì xét 5, 6, 7. Bắt đầu ở 6 sẽ đụng cột 8, không tồn tại.
--- Đoạn code này in ra gì?
```csharp
int dem = 0;
for (int i = 0; i < 3; i++)
{
    for (int j = 0; j < 4; j++)
    {
        dem++;
    }
}
Console.WriteLine(dem);
```
- `7`
+ `12`
- `4`
VISAO: Với mỗi vòng ngoài (3 lần), vòng trong chạy đủ 4 lần: 3 × 4 = 12.

=== LAM Tìm mọi bộ ba trên bàn cờ
Cho bàn cờ dưới đây. Viết phương thức tìm bộ ba giống nhau theo **hàng ngang** và **hàng dọc**, in vị trí bắt đầu:
```csharp
char[,] ban =
{
    { 'R', 'G', 'G', 'G' },
    { 'R', 'B', 'G', 'B' },
    { 'R', 'B', 'R', 'B' },
};
```
Kết quả:
```text
Ngang tai 0,1
Doc tai 0,0
```
GOIY: Làm hai cặp vòng lặp riêng: một cặp cho ngang, một cặp cho dọc.
GOIY: Ngang: cột chạy tới `soCot - 3`. Dọc: hàng chạy tới `soHang - 3`.
GIAI:
```csharp
char[,] ban =
{
    { 'R', 'G', 'G', 'G' },
    { 'R', 'B', 'G', 'B' },
    { 'R', 'B', 'R', 'B' },
};

int soHang = ban.GetLength(0);
int soCot = ban.GetLength(1);

for (int h = 0; h < soHang; h++)
{
    for (int c = 0; c <= soCot - 3; c++)
    {
        if (ban[h, c] == ban[h, c + 1] && ban[h, c] == ban[h, c + 2])
        {
            Console.WriteLine($"Ngang tai {h},{c}");
        }
    }
}

for (int h = 0; h <= soHang - 3; h++)
{
    for (int c = 0; c < soCot; c++)
    {
        if (ban[h, c] == ban[h + 1, c] && ban[h, c] == ban[h + 2, c])
        {
            Console.WriteLine($"Doc tai {h},{c}");
        }
    }
}
```
```text
Ngang tai 0,1
Doc tai 0,0
```
Trong game, đừng xóa ô ngay khi tìm thấy. Hãy ghi lại vị trí vào một danh sách, tìm xong hết rồi mới xóa, vì một ô có thể thuộc cả bộ ngang lẫn bộ dọc.
