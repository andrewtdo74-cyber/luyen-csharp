PHUT: 15
TOINAY: Buổi này nói về lập trình hướng đối tượng (OOP). Bạn ôn ba ý: class là bản thiết kế, object là vật làm ra từ bản thiết kế đó, và kế thừa là dùng lại một class có sẵn.

=== Y Class là bản thiết kế, object là vật thật
Một Walker có tên và có máu. Mười Walker thì có mười cặp như vậy. Thay vì tạo hai mươi biến rời, bạn vẽ **một bản thiết kế** rồi làm ra bao nhiêu con cũng được:

```csharp
Zombie a = new Zombie();
a.ten = "Walker";
a.mau = 60;

Zombie b = new Zombie();
b.ten = "Tank";
b.mau = 400;

a.mau -= 20;
Console.WriteLine($"{a.ten}: {a.mau}");
Console.WriteLine($"{b.ten}: {b.mau}");

class Zombie
{
    public string ten = "";
    public int mau;
}
```
```text
Walker: 40
Tank: 400
```

- `class Zombie { ... }` là bản thiết kế. Trong file console, class đặt ở **cuối file**.
- `new Zombie()` làm ra một **object**, tức một con zombie thật.
- `a.mau` đọc là "máu **của** a". Trừ máu của `a` không ảnh hưởng tới `b`.
- `public` cho phép nơi khác nhìn thấy biến đó.

=== Y Phương thức trong class: vật tự lo việc của nó
Đừng để bên ngoài tự trừ máu. Hãy để zombie có sẵn hành động **nhận sát thương**, như vậy quy tắc "hết máu thì chết" chỉ viết một lần:

```csharp
Zombie w = new Zombie();
w.NhanSatThuong(20);
w.NhanSatThuong(50);

class Zombie
{
    public int mau = 60;

    public void NhanSatThuong(int luong)
    {
        mau -= luong;

        if (mau <= 0)
        {
            mau = 0;
            Console.WriteLine("Da chet");
        }
        else
        {
            Console.WriteLine($"Con {mau} mau");
        }
    }
}
```
```text
Con 40 mau
Da chet
```

:::key Script Unity cũng là một class
`public class WalkerMove : MonoBehaviour` là một bản thiết kế. Mỗi lần bạn kéo script vào một vật, Unity làm ra một object riêng cho vật đó. Bạn **không** tự viết `new WalkerMove()`.
:::

=== Y Kế thừa: dùng lại rồi chỉ sửa chỗ khác
Runner và Tank đều là zombie, chỉ khác cách tấn công. Dấu hai chấm nghĩa là **kế thừa**: có sẵn mọi thứ của class cha.

```csharp
Zombie z1 = new Zombie();
Zombie z2 = new Tank();

z1.Danh();
z2.Danh();
Console.WriteLine(z2.mau);

class Zombie
{
    public int mau = 60;

    public virtual void Danh()
    {
        Console.WriteLine("Cao 10 mau");
    }
}

class Tank : Zombie
{
    public Tank()
    {
        mau = 400;
    }

    public override void Danh()
    {
        Console.WriteLine("Dam 30 mau");
    }
}
```
```text
Cao 10 mau
Dam 30 mau
400
```

| Từ khóa | Nghĩa là |
|---|---|
| `: Zombie` | là một loại Zombie, có sẵn `mau` và `Danh()` |
| `virtual` | class con **được phép** viết lại phương thức này |
| `override` | class con **đang** viết lại phương thức đó |
| `public Tank()` | **constructor**: chạy một lần lúc `new`, dùng để đặt giá trị ban đầu |

=== HOI
--- Đoạn code này in ra gì?
```csharp
Zombie a = new Zombie();
Zombie b = new Zombie();
a.mau = 10;
Console.WriteLine(b.mau);

class Zombie
{
    public int mau = 60;
}
```
- `10`
+ `60`
VISAO: `a` và `b` là hai con zombie riêng, làm từ cùng một bản thiết kế. Đổi máu của `a` không động tới `b`.
--- Trong `public class PlayerMove : MonoBehaviour`, dấu hai chấm nghĩa là gì?
- PlayerMove chứa một MonoBehaviour bên trong
+ PlayerMove kế thừa MonoBehaviour
- PlayerMove và MonoBehaviour là một
VISAO: Nhờ kế thừa `MonoBehaviour` mà script của bạn gắn được vào vật và được Unity gọi `Start`, `Update`.
--- Class con muốn viết lại phương thức `Danh()` của class cha thì class cha phải có từ khóa nào?
- `public override void Danh()`
+ `public virtual void Danh()`
- `private void Danh()`
VISAO: `virtual` ở class cha là lời cho phép, `override` ở class con là hành động viết lại. Hai từ này luôn đi thành cặp.

=== LAM Runner là một loại zombie
Viết class `Zombie` có `ten`, `mau` và phương thức `GioiThieu()` in ra tên kèm máu. Viết class `Runner` kế thừa `Zombie`, trong constructor đặt tên là `Runner` và máu là 35. Tạo một Runner rồi gọi `GioiThieu()`:
```text
Runner co 35 mau
```
GOIY: `GioiThieu()` chỉ viết trong `Zombie`. Runner có sẵn nhờ kế thừa.
GOIY: Constructor có tên trùng tên class và không có `void`: `public Runner() { ... }`.
GIAI:
```csharp
Runner r = new Runner();
r.GioiThieu();

class Zombie
{
    public string ten = "Walker";
    public int mau = 60;

    public void GioiThieu()
    {
        Console.WriteLine($"{ten} co {mau} mau");
    }
}

class Runner : Zombie
{
    public Runner()
    {
        ten = "Runner";
        mau = 35;
    }
}
```
```text
Runner co 35 mau
```
Runner không có dòng nào về `GioiThieu()` mà vẫn dùng được. Lớp vũ khí chung cho pistol và dao trong game của bạn cũng chia theo cách này: phần giống nhau để ở class cha.
