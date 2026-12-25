PHUT: 15
TOINAY: Event là cách một vật thông báo "vừa có chuyện xảy ra" mà không cần biết ai đang nghe. Đây là buổi nặng về C#, nên phần ôn dài hơn một chút.

=== Y Delegate: biến chứa phương thức
Ở phần ôn buổi 19 bạn đã gặp `Action`: một biến giữ được phương thức. Điểm mới là nó giữ được **nhiều** phương thức cùng lúc, thêm bằng `+=`:

```csharp
Action khiWallSap = KeuCanhBao;
khiWallSap += RungManHinh;

khiWallSap();

void KeuCanhBao() { Console.WriteLine("Coi hu"); }
void RungManHinh() { Console.WriteLine("Rung"); }
```
```text
Coi hu
Rung
```

Một lần gọi, cả hai cùng chạy, theo thứ tự đã thêm. Bỏ ra bằng `-=`.

`Action<int>` là loại có gửi kèm một số nguyên, ví dụ gửi kèm máu còn lại.

=== Y event: ai cũng nghe được, chỉ chủ mới được báo
```csharp
Wall w = new Wall();
w.KhiMatMau += VeThanhMau;
w.KhiMatMau += conLai => { if (conLai == 0) Console.WriteLine("Wall sap"); };

w.NhanDon(120);
w.NhanDon(120);

void VeThanhMau(int conLai)
{
    Console.WriteLine($"Thanh mau: {conLai}");
}

class Wall
{
    public event Action<int>? KhiMatMau;
    private int mau = 200;

    public void NhanDon(int luong)
    {
        mau = Math.Max(mau - luong, 0);
        KhiMatMau?.Invoke(mau);
    }
}
```
```text
Thanh mau: 80
Thanh mau: 0
Wall sap
```

- `Wall` **không biết** có thanh máu hay không. Xóa thanh máu khỏi game thì `Wall` vẫn chạy, không phải sửa dòng nào.
- Từ khóa `event` chặn bên ngoài tự gọi hoặc ghi đè. Bên ngoài chỉ được `+=` và `-=`.
- `?.Invoke(mau)` nghĩa là "có người nghe thì mới gọi". Chưa ai đăng ký thì `KhiMatMau` là `null`, gọi thẳng sẽ gặp `NullReferenceException`.

=== Y Đăng ký thì phải hủy
Trong Unity, người nghe có thể bị xóa trong khi người báo vẫn còn. Vì vậy hai việc này luôn đi thành cặp:

```csharp
using System;
using UnityEngine;

public class WallBao : MonoBehaviour
{
    public event Action<int> KhiMatMau;

    public void NhanDon(int conLai)
    {
        KhiMatMau?.Invoke(conLai);
    }
}

public class ThanhMauNghe : MonoBehaviour
{
    public WallBao wall;

    void OnEnable()
    {
        wall.KhiMatMau += Ve;
    }

    void OnDisable()
    {
        wall.KhiMatMau -= Ve;
    }

    void Ve(int conLai)
    {
        Debug.Log($"Thanh mau: {conLai}");
    }
}
```

:::warn Quên hủy đăng ký
Unity sẽ báo `MissingReferenceException`: thanh máu đã bị xóa mà vẫn bị gọi. Cứ viết `+=` trong `OnEnable` xong là viết ngay `-=` trong `OnDisable`.
:::

=== HOI
--- Đoạn code này in ra gì?
```csharp
Action a = Mot;
a += Hai;
a -= Mot;
a();

void Mot() { Console.WriteLine("1"); }
void Hai() { Console.WriteLine("2"); }
```
- `1 / 2`
+ `2`
- `1`
VISAO: Thêm `Hai` rồi bỏ `Mot`, nên chỉ còn `Hai` khi gọi.
--- Viết `KhiChet?.Invoke();` thay cho `KhiChet();` để làm gì?
- Để chạy nhanh hơn
+ Để không báo lỗi khi chưa có ai đăng ký
- Để chỉ gọi một lần
VISAO: Chưa có ai đăng ký thì event là `null`. Dấu `?.` bỏ qua lời gọi khi thứ đứng trước nó là `null`.
--- Player chết cần: phát tiếng, hiện màn Game Over, dừng spawn. Cách nào dễ mở rộng nhất?
- Trong `Player`, gọi lần lượt cả ba nơi
+ `Player` báo event `KhiChet`, mỗi nơi tự đăng ký
- Mỗi nơi kiểm tra `player.mau <= 0` trong `Update`
VISAO: Thêm việc thứ tư thì chỉ cần thêm một người nghe, không phải mở lại code của `Player`.

=== LAM Zombie chết thì báo
Viết class `Zombie` có 60 máu và `event Action? KhiChet`. Phương thức `NhanDon(int luong)` trừ máu, chết thì báo **một lần**. Ở ngoài, đếm số zombie đã hạ. Đánh ba đòn 20, thêm một đòn thừa, rồi in:
```text
Da ha: 1
```
GOIY: Người nghe là một lambda: `z.KhiChet += () => daHa++;`.
GOIY: Đầu `NhanDon`, nếu máu đã về 0 thì `return` để đòn thừa không báo thêm lần nữa.
GIAI:
```csharp
int daHa = 0;

Zombie z = new Zombie();
z.KhiChet += () => daHa++;

z.NhanDon(20);
z.NhanDon(20);
z.NhanDon(20);
z.NhanDon(20);

Console.WriteLine($"Da ha: {daHa}");

class Zombie
{
    public event Action? KhiChet;
    private int mau = 60;

    public void NhanDon(int luong)
    {
        if (mau <= 0)
        {
            return;
        }

        mau -= luong;

        if (mau <= 0)
        {
            KhiChet?.Invoke();
        }
    }
}
```
```text
Da ha: 1
```
Bỏ đoạn `return` ở đầu thì kết quả là `Da ha: 2`. Trong game, lỗi này làm đêm kết thúc sớm hơn dù trên sân còn zombie. Đây cũng là khung của việc **Thắng, thua báo bằng event**.
