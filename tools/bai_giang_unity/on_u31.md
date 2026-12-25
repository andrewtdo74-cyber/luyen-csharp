PHUT: 10
TOINAY: Execution Order nói về việc script nào chạy trước. Context Menu cho chạy thử một phương thức ngay trong Inspector. Bạn ôn thứ tự gọi, vì sao chạy sai thứ tự thì gặp `null`, và `static`.

=== Y Chạy sai thứ tự thì gặp null
```csharp
GameManager gm = new GameManager();
ThanhMau tm = new ThanhMau();

tm.Ve(gm);
gm.ChuanBi();
tm.Ve(gm);

class Player { public int mau = 100; }

class GameManager
{
    public Player? player;
    public void ChuanBi() { player = new Player(); }
}

class ThanhMau
{
    public void Ve(GameManager gm)
    {
        if (gm.player == null)
        {
            Console.WriteLine("Player chua san sang");
            return;
        }

        Console.WriteLine($"Mau {gm.player.mau}");
    }
}
```
```text
Player chua san sang
Mau 100
```

Cùng một lời gọi `tm.Ve(gm)`, chạy trước thì hỏng, chạy sau thì đúng. Trong Unity, thứ tự `Start` giữa các script khác nhau **không được đảm bảo**, nên lỗi kiểu này lúc có lúc không.

:::key Quy tắc tránh hầu hết lỗi thứ tự
Trong `Awake`: tự chuẩn bị **chính mình**. Trong `Start`: mới dùng tới **vật khác**. Với các vật có sẵn trong scene, Unity chạy hết mọi `Awake` rồi mới tới `Start`.
:::

=== Y static: chỉ có một, thuộc về class
Biến thường thì mỗi object có một bản riêng. Biến `static` thì cả class dùng **chung một bản**:

```csharp
Zombie a = new Zombie();
Zombie b = new Zombie();
a.mau = 10;

Console.WriteLine(b.mau);
Console.WriteLine(Zombie.tongSo);

class Zombie
{
    public static int tongSo = 0;
    public int mau = 60;

    public Zombie()
    {
        tongSo++;
    }
}
```
```text
60
2
```

Biến `static` gọi qua **tên class**: `Zombie.tongSo`, không phải `a.tongSo`. Nhiều dự án Unity dùng `public static GameManager Instance;` để mọi script tìm được GameManager.

:::warn static không tự về 0
Đổi scene thì vật trong scene mất, còn biến `static` vẫn giữ giá trị cũ. Chơi lại từ đầu thì phải tự đặt lại.
:::

=== Y Context Menu: nút thử nhanh
```csharp
using UnityEngine;

public class ThuDem : MonoBehaviour
{
    public int dem = 1;

    [ContextMenu("Nhay toi dem 10")]
    void NhayDem10()
    {
        dem = 10;
        Debug.Log($"Dang o dem {dem}");
    }
}
```

Dòng trong ngoặc vuông gọi là **attribute**: lời ghi chú cho Unity đọc. Bấm chuột phải vào tên component trong Inspector là thấy mục "Nhay toi dem 10". Phương thức phải **không có tham số**.

=== HOI
--- `ThanhMau` cần đọc `player.mau` của script khác lúc bắt đầu. Đặt lệnh đọc ở đâu?
- `Awake()`
+ `Start()`
- Constructor
VISAO: Khi `Start` chạy thì mọi `Awake` đã xong, nên player đã chuẩn bị xong phần của nó.
--- Đoạn code này in ra gì?
```csharp
Diem.them(5);
Diem.them(7);
Console.WriteLine(Diem.tong);

static class Diem
{
    public static int tong = 0;
    public static void them(int x) { tong += x; }
}
```
- `7`
+ `12`
- `5`
VISAO: Chỉ có một `tong` dùng chung, nên hai lần cộng dồn vào cùng một chỗ.
--- Script lúc chạy được lúc báo `NullReferenceException`, không sửa gì cũng đổi. Nghi ngờ điều gì trước?
- Máy bị nóng
+ Hai script phụ thuộc thứ tự chạy của nhau
- Sai cú pháp
VISAO: Sai cú pháp thì không bao giờ chạy được. Lỗi lúc có lúc không ngay khi bắt đầu thường là do thứ tự.

=== LAM Đếm zombie còn sống
Viết class `Zombie` có `static int conSong`. Constructor tăng lên 1, phương thức `Chet()` giảm 1. Tạo 3 con, cho 1 con chết, in số còn lại. Sau đó đặt lại về 0 như khi chơi lại:
```text
Con 2
Choi lai: 0
```
GOIY: Trong class, viết `conSong++` là đủ. Ở ngoài class phải viết `Zombie.conSong`.
GIAI:
```csharp
Zombie a = new Zombie();
Zombie b = new Zombie();
Zombie c = new Zombie();

b.Chet();
Console.WriteLine($"Con {Zombie.conSong}");

Zombie.conSong = 0;
Console.WriteLine($"Choi lai: {Zombie.conSong}");

class Zombie
{
    public static int conSong = 0;

    public Zombie()
    {
        conSong++;
    }

    public void Chet()
    {
        conSong--;
    }
}
```
```text
Con 2
Choi lai: 0
```
Trong game thật, một `List` zombie trong GameManager thường an toàn hơn biến `static`, vì nó mất cùng scene khi chơi lại.
