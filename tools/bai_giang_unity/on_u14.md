PHUT: 12
TOINAY: AI cơ bản là một chuỗi quyết định lặp lại liên tục: nhìn xem có gì, rồi chọn việc phải làm. Bạn ôn `if / else if` nhiều nhánh và phương thức trả về câu trả lời.

=== Y Thứ tự các nhánh quyết định hành vi
Walker của bạn có ba việc: đánh wall, đánh player, hoặc đi tới. Gom lựa chọn vào **một phương thức chỉ trả lời câu hỏi "nên làm gì"**:

```csharp
Console.WriteLine(NghiGi(10, true));
Console.WriteLine(NghiGi(1, true));
Console.WriteLine(NghiGi(1, false));

string NghiGi(int khoangCach, bool conWall)
{
    if (khoangCach > 1)
    {
        return "Di toi";
    }
    else if (conWall)
    {
        return "Danh wall";
    }
    else
    {
        return "Danh player";
    }
}
```
```text
Di toi
Danh wall
Danh player
```

C# xét **từ trên xuống** và dừng ở nhánh đúng đầu tiên. Đảo thứ tự hai nhánh đầu thì Walker sẽ đánh wall từ cách xa 10 unit.

=== Y Mỗi vòng: nghĩ một lần, làm một bước
AI không tính trước cả kế hoạch. Mỗi khung hình nó xem lại tình hình rồi nhích một bước:

```csharp
int xWalker = 4;
int mauWall = 10;

while (mauWall > 0)
{
    if (xWalker > 1)
    {
        xWalker--;
        Console.WriteLine($"Di, x = {xWalker}");
    }
    else
    {
        mauWall -= 5;
        Console.WriteLine($"Danh, wall con {mauWall}");
    }
}

Console.WriteLine("Wall sap");
```
```text
Di, x = 3
Di, x = 2
Di, x = 1
Danh, wall con 5
Danh, wall con 0
Wall sap
```

Vòng `while` ở đây đóng vai `Update`. Trong Unity, bạn **bỏ** `while` và chỉ giữ phần bên trong.

=== Y Ngẫu nhiên có kiểm soát
Zombie giống hệt nhau trông rất giả. Thêm một chút ngẫu nhiên cho tốc độ là đủ:

```csharp
Random r = new Random();
int phanTram = r.Next(90, 111);
Console.WriteLine(phanTram >= 90 && phanTram <= 110);
```
```text
True
```

`r.Next(90, 111)` cho số từ 90 tới **110**: số cuối không bao giờ ra.

:::warn Unity có Random riêng
Với số nguyên, `Random.Range(90, 111)` cũng không ra 111. Nhưng với số lẻ, `Random.Range(0.9f, 1.1f)` **có thể** ra đúng 1.1.
:::

=== HOI
--- Đoạn code này in ra gì?
```csharp
int kc = 1;
if (kc < 10)
{
    Console.WriteLine("Duoi theo");
}
else if (kc < 2)
{
    Console.WriteLine("Can");
}
```
+ `Duoi theo`
- `Can`
- `Duoi theo / Can`
VISAO: 1 nhỏ hơn 10 nên nhánh đầu chạy và dừng ở đó. Điều kiện **hẹp hơn** (`kc < 2`) phải đặt lên trước.
--- Muốn tung xúc xắc từ 1 tới 6, viết gì?
- `r.Next(1, 6)`
+ `r.Next(1, 7)`
- `r.Next(0, 6)`
VISAO: Số cuối không được tính, nên muốn có 6 thì phải viết 7.
--- Vì sao không viết `while (mauWall > 0)` bên trong `Update()`?
+ Nó chạy hết trong một khung hình, wall sập ngay lập tức
- Unity không cho dùng `while`
- `while` chạy chậm hơn `if`
VISAO: `Update` đã được gọi lặp lại rồi. Mỗi lần gọi chỉ nên làm một bước nhỏ.

=== LAM Chống kẹt khi còn ít zombie
Theo GDD, khi còn từ 3 zombie trở xuống thì chúng bỏ wall và lao thẳng tới player. Viết `string ChonMucTieu(int soConLai, bool conWall)` trả về `player` hoặc `wall`. In kết quả cho `(8, true)`, `(3, true)`, `(8, false)`:
```text
wall
player
player
```
GOIY: Có hai lý do để nhắm player: còn ít con, hoặc wall đã sập. Nối hai lý do bằng `||`.
GIAI:
```csharp
Console.WriteLine(ChonMucTieu(8, true));
Console.WriteLine(ChonMucTieu(3, true));
Console.WriteLine(ChonMucTieu(8, false));

string ChonMucTieu(int soConLai, bool conWall)
{
    if (soConLai <= 3 || !conWall)
    {
        return "player";
    }

    return "wall";
}
```
```text
wall
player
player
```
Dòng `return "wall";` không cần `else`, vì chạy tới đó nghĩa là `if` ở trên đã không đúng.
