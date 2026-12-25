PHUT: 12
TOINAY: Dự án đầu tiên cần chia việc lớn thành việc nhỏ. Trong code, việc nhỏ là phương thức, còn danh sách nhiều vật cùng loại là `List`.

=== Y List: một danh sách dài ngắn tùy ý
Số zombie trên sân thay đổi liên tục. `List` là danh sách thêm bớt được lúc game đang chạy:

```csharp
List<string> zombie = new List<string>();
zombie.Add("Walker");
zombie.Add("Walker");
zombie.Add("Runner");

Console.WriteLine(zombie.Count);
Console.WriteLine(zombie[0]);

zombie.Remove("Walker");
Console.WriteLine(zombie.Count);
```
```text
3
Walker
2
```

- `List<string>` đọc là "danh sách các chuỗi". Trong ngoặc nhọn là kiểu của từng món.
- Vị trí đầu tiên là **0**, không phải 1. Danh sách có 3 món thì vị trí cuối là 2.
- `Remove("Walker")` chỉ xóa **một** món đầu tiên tìm thấy.

:::warn Trong Unity
Nếu Unity báo không biết `List`, thêm dòng `using System.Collections.Generic;` ở đầu file.
:::

=== Y foreach: đi qua từng món
Muốn làm gì đó với **mọi** zombie, dùng `foreach`:

```csharp
List<int> mauZombie = new List<int> { 60, 35, 400 };
int tong = 0;

foreach (int mau in mauZombie)
{
    tong += mau;
}

Console.WriteLine($"Tong mau ca dot: {tong}");
```
```text
Tong mau ca dot: 495
```

Dòng `foreach` đọc là "với mỗi `mau` nằm trong `mauZombie`". Vòng lặp tự dừng khi hết danh sách, bạn không cần đếm.

=== Y Chia việc lớn thành phương thức nhỏ
Trước khi viết code cho một dự án, hãy viết **tên các việc** trước. Phần chính của chương trình khi đó đọc như một danh sách:

```csharp
int mauWall = 200;

BatDauDem(1);
ZombieDanhWall(4);
KetToan();

void BatDauDem(int dem)
{
    Console.WriteLine($"Dem {dem} bat dau");
}

void ZombieDanhWall(int soGiay)
{
    mauWall -= 5 * soGiay;
}

void KetToan()
{
    Console.WriteLine($"Wall con {mauWall}");
}
```
```text
Dem 1 bat dau
Wall con 180
```

:::key Dấu hiệu nên tách phương thức
Bạn định viết một dòng ghi chú kiểu "đoạn này để kết toán", hoặc sắp chép lại cùng một đoạn code lần thứ hai. Cả hai lúc đó đều nên đặt tên cho đoạn ấy và tách ra.
:::

=== HOI
--- Đoạn code này in ra gì?
```csharp
List<string> tui = new List<string> { "Go", "Dinh", "Pin" };
Console.WriteLine(tui[1]);
```
- `Go`
+ `Dinh`
- `Pin`
VISAO: Đếm từ 0: vị trí 0 là `Go`, vị trí 1 là `Dinh`.
--- Danh sách có 5 zombie. Lấy con cuối cùng bằng cách nào?
- `zombie[5]`
+ `zombie[zombie.Count - 1]`
- `zombie[Count]`
VISAO: 5 món thì vị trí chạy từ 0 tới 4. `zombie[5]` nằm ngoài danh sách, game sẽ báo `ArgumentOutOfRangeException`.
--- Đoạn code này in ra gì?
```csharp
List<int> dan = new List<int> { 12, 6, 30 };
int lon = 0;
foreach (int d in dan)
{
    if (d > lon)
    {
        lon = d;
    }
}
Console.WriteLine(lon);
```
- `12`
- `48`
+ `30`
VISAO: Mỗi vòng, nếu gặp số lớn hơn số đang giữ thì thay số đang giữ. Đi hết danh sách thì còn lại số lớn nhất.

=== LAM Đếm Walker trong một đợt
Đợt mở màn đêm 5 có 4 Runner và 4 Walker, rút gọn thành danh sách dưới đây. Viết phương thức `DemWalker()` dùng `foreach` để đếm và in kết quả:
```csharp
List<string> dot = new List<string> { "Runner", "Walker", "Runner", "Walker", "Walker" };
```
Kết quả:
```text
Co 3 Walker
```
GOIY: Tạo biến `int dem = 0;` **trước** vòng lặp.
GOIY: Trong vòng lặp, so sánh chữ bằng `==`: `if (z == "Walker")`.
GIAI:
```csharp
List<string> dot = new List<string> { "Runner", "Walker", "Runner", "Walker", "Walker" };

DemWalker();

void DemWalker()
{
    int dem = 0;

    foreach (string z in dot)
    {
        if (z == "Walker")
        {
            dem++;
        }
    }

    Console.WriteLine($"Co {dem} Walker");
}
```
```text
Co 3 Walker
```
Đêm "giết hết" trong game của bạn cũng kiểm tra kiểu này: danh sách zombie còn sống mà `Count` bằng 0 thì thắng.
