PHUT: 15
TOINAY: Hôm nay có kiểm tra giữa khóa, nên phần này ôn rộng hơn: bảng tra nhanh, các lỗi hay mất điểm, và một chút về tỉ lệ cho Canvas Scaler. Đọc lướt chỗ nào đã chắc.

=== Y Bảng tra nhanh trước giờ kiểm tra
| Cần làm | Viết |
|---|---|
| Nhớ một con số qua nhiều khung hình | biến của class: `private int mau = 100;` |
| Chỉnh được trong Inspector | `public float tocDo = 5f;` |
| Chọn một trong nhiều việc | `if / else if / else`, hoặc `switch` với `enum` |
| Lặp đủ N lần | `for (int i = 0; i < n; i++)` |
| Làm với mọi món trong danh sách | `foreach (string m in tui)` |
| Phương thức trả kết quả | `int Tinh(int a) { return a * 2; }` |
| Trả thêm một kết quả nữa | tham số `out` |
| Dùng lại class có sẵn | `class Tank : Zombie` |
| Di chuyển đều trên mọi máy | nhân với `Time.deltaTime` |

=== Y Bốn lỗi hay mất điểm
Chương trình này gom bốn chỗ dễ sai. Hãy tự đoán từng dòng in ra gì trước khi xem kết quả:

```csharp
int[] a = { 10, 20, 30 };
Console.WriteLine(a[a.Length - 1]);

Console.WriteLine(1 / 2);

int dem = 0;
for (int i = 0; i <= 3; i++)
{
    dem++;
}
Console.WriteLine(dem);

int mau = 100;
Tru(mau);
Console.WriteLine(mau);

void Tru(int m)
{
    m -= 10;
}
```
```text
30
0
4
100
```

1. Phần tử cuối là `Length - 1`, không phải `Length`.
2. Số nguyên chia số nguyên thì mất phần lẻ, `1 / 2` ra 0.
3. `i <= 3` bắt đầu từ 0 thì chạy **4** lần: 0, 1, 2, 3.
4. `Tru(mau)` chỉ đưa vào **bản chép** của con số, nên `mau` bên ngoài không đổi. Muốn đổi thì trả kết quả về: `mau = Tru(mau);`.

=== Y Tỉ lệ màn hình
Canvas Scaler phóng giao diện theo tỉ lệ giữa màn hình thật và màn hình bạn thiết kế:

```csharp
int thietKe = 1920;

foreach (int that in new int[] { 960, 1920, 3840 })
{
    float tiLe = (float)that / thietKe;
    Console.WriteLine($"{that}: nut 200 thanh {200 * tiLe}");
}
```
```text
960: nut 200 thanh 100
1920: nut 200 thanh 200
3840: nut 200 thanh 400
```

Nút luôn chiếm cùng một phần của màn hình, dù màn hình to hay nhỏ. Nhớ có `(float)`, không thì màn hình nhỏ hơn thiết kế sẽ cho tỉ lệ bằng 0.

=== HOI
--- Đoạn code này in ra gì?
```csharp
int a = 5;
int b = a;
a = 8;
Console.WriteLine(b);
```
+ `5`
- `8`
VISAO: `b = a` chép con số tại thời điểm đó. Về sau `a` đổi thì `b` không đổi theo.
--- Vòng lặp nào chạy đúng 5 lần?
- `for (int i = 0; i <= 5; i++)`
+ `for (int i = 0; i < 5; i++)`
- `for (int i = 1; i < 5; i++)`
VISAO: Bắt đầu từ 0 và dùng `<` thì số lần chạy đúng bằng con số bên phải. Bắt đầu từ 0 mà dùng `<= 5` thì chạy 6 lần, bắt đầu từ 1 mà dùng `< 5` thì chạy 4 lần.
--- Đoạn code này in ra gì?
```csharp
Zombie z = new Tank();
z.Danh();

class Zombie
{
    public virtual void Danh() { Console.WriteLine("10"); }
}

class Tank : Zombie
{
    public override void Danh() { Console.WriteLine("30"); }
}
```
- `10`
+ `30`
VISAO: Biến có kiểu `Zombie` nhưng vật bên trong là `Tank`. Với `virtual` và `override`, C# chạy bản của **vật thật**.
--- `OnTriggerEnter2D` không chạy dù hai vật đi xuyên qua nhau. Kiểm tra gì trước?
+ Đã bật Is Trigger chưa, và ít nhất một vật có Rigidbody 2D chưa
- Đã nhân `Time.deltaTime` chưa
- Biến đã để `public` chưa
VISAO: Unity chỉ gọi hàm này khi có collider bật **Is Trigger** và ít nhất một trong hai vật mang Rigidbody 2D.

=== LAM Bài tổng hợp nhỏ: kết quả một đêm
Có mảng máu zombie `{ 60, 35, 60 }` và 8 viên đạn, mỗi viên gây 20 sát thương. Bắn lần lượt từng con tới khi chết. In số viên dùng cho từng con, cuối cùng in số đạn còn lại:
```text
Con 1: 3 vien
Con 2: 2 vien
Con 3: 3 vien
Con lai 0 vien
```
GOIY: Vòng `for` đi qua mảng, bên trong là vòng `while (mau > 0)`.
GOIY: Trong `while`: trừ 20 máu, giảm đạn, tăng biến đếm số viên. Biến đếm phải đặt lại về 0 cho mỗi con.
GIAI:
```csharp
int[] zombie = { 60, 35, 60 };
int dan = 8;

for (int i = 0; i < zombie.Length; i++)
{
    int mau = zombie[i];
    int soVien = 0;

    while (mau > 0 && dan > 0)
    {
        mau -= 20;
        dan--;
        soVien++;
    }

    Console.WriteLine($"Con {i + 1}: {soVien} vien");
}

Console.WriteLine($"Con lai {dan} vien");
```
```text
Con 1: 3 vien
Con 2: 2 vien
Con 3: 3 vien
Con lai 0 vien
```
Điều kiện `dan > 0` để vòng lặp dừng khi hết đạn. Thử đổi thành 6 viên xem con thứ ba ra sao.
