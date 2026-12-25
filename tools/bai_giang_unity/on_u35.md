PHUT: 12
TOINAY: Review code buổi ba, nhìn vào cách chia class. Bạn ôn `private` và property để giữ số liệu không bị sửa bậy, và quy tắc mỗi class lo một việc.

=== Y Để private trước, mở ra sau
Biến `public` thì script nào cũng sửa được. Khi máu bị sai, bạn sẽ phải tìm khắp dự án xem ai đã sửa. Đóng lại thì chỉ còn **một** nơi cần xem:

```csharp
Player p = new Player();
p.NhanDon(130);
p.HoiMau(25);
Console.WriteLine(p.Mau);

class Player
{
    public int Mau { get; private set; } = 100;

    public void NhanDon(int luong)
    {
        Mau = Math.Max(Mau - luong, 0);
    }

    public void HoiMau(int luong)
    {
        Mau = Math.Min(Mau + luong, 100);
    }
}
```
```text
25
```

`{ get; private set; }` nghĩa là **ai cũng đọc được, chỉ class này sửa được**. Viết `p.Mau = 999;` ở ngoài thì Rider báo lỗi. Nhờ vậy máu không bao giờ âm hoặc vượt 100.

:::note Còn Inspector thì sao?
Trong Unity, biến cần chỉnh trong Inspector mà không muốn script khác sửa thì viết `[SerializeField] private int mauToiDa = 100;`.
:::

=== Y Mỗi class lo một việc
Hãy thử tả class bằng một câu. Câu đó có chữ **"và"** thì nên tách:

| Class | Tả bằng một câu | Nhận xét |
|---|---|---|
| `PlayerMove` | di chuyển player | tốt |
| `PlayerHealth` | giữ máu của player | tốt |
| `Player` | di chuyển **và** bắn **và** vẽ thanh máu **và** lưu game | nên tách làm bốn |

Tách nhỏ thì sửa phần bắn không sợ hỏng phần lưu game. Hai thành viên trong nhóm cũng làm được hai file khác nhau mà không giẫm lên nhau.

=== Y Ai cần biết ai?
```csharp
Kho kho = new Kho();
XayDung xay = new XayDung(kho);

Console.WriteLine(xay.XayWall());
Console.WriteLine(xay.XayWall());

class Kho
{
    public int Go { get; private set; } = 8;

    public bool LayGo(int can)
    {
        if (Go < can)
        {
            return false;
        }

        Go -= can;
        return true;
    }
}

class XayDung
{
    private Kho kho;

    public XayDung(Kho k)
    {
        kho = k;
    }

    public bool XayWall()
    {
        return kho.LayGo(5);
    }
}
```
```text
True
False
```

`XayDung` không tự kiểm tra rồi tự trừ gỗ. Nó **nhờ** kho, và kho tự giữ luật của mình. `Kho` không biết gì về `XayDung`, nên phần loot cũng dùng lại được.

=== HOI
--- Đoạn code này có báo lỗi không?
```csharp
Vi v = new Vi();
v.Tien = 500;
Console.WriteLine(v.Tien);

class Vi
{
    public int Tien { get; private set; } = 10;
}
```
+ Có, vì bên ngoài không được gán `Tien`
- Không, in ra 500
VISAO: `private set` chỉ cho class `Vi` tự sửa. Đọc `v.Tien` thì vẫn được.
--- Class nào nên tách ra?
- `NightTimer`: đếm ngược thời gian của đêm
+ `GameManager`: đổi trạng thái, sinh zombie, phát nhạc và vẽ giao diện
- `WallHealth`: giữ máu của wall
VISAO: Class này làm bốn việc. Giữ lại phần đổi trạng thái, ba phần kia thành class riêng và nghe event từ GameManager.
--- Người review góp ý: "đoạn này khó hiểu". Phản hồi nào có ích nhất?
- Giải thích miệng rồi giữ nguyên code
+ Sửa code cho dễ hiểu hơn, rồi hỏi lại
- Bỏ qua vì code vẫn chạy
VISAO: Người đọc sau sẽ không có bạn đứng bên cạnh. Giải thích đúng nhất là để chính code nói ra.

=== LAM Kho đạn không thể bị âm
Viết class `KhoDan` có property `Con` chỉ đọc được từ ngoài, bắt đầu bằng 36. Phương thức `int Lay(int can)` đưa ra **tối đa** số đang có và trả về số thật sự lấy được. Lấy 30 rồi lấy 12:
```text
Lay duoc 30, con 6
Lay duoc 6, con 0
```
GOIY: Số lấy được là `Math.Min(can, Con)`.
GIAI:
```csharp
KhoDan kho = new KhoDan();

Thu(30);
Thu(12);

void Thu(int can)
{
    int duoc = kho.Lay(can);
    Console.WriteLine($"Lay duoc {duoc}, con {kho.Con}");
}

class KhoDan
{
    public int Con { get; private set; } = 36;

    public int Lay(int can)
    {
        int duoc = Math.Min(can, Con);
        Con -= duoc;
        return duoc;
    }
}
```
```text
Lay duoc 30, con 6
Lay duoc 6, con 0
```
Player và survivor cùng lấy đạn từ một kho như vậy thì không ai làm số đạn bị âm được.
