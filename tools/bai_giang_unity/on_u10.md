PHUT: 10
TOINAY: Khi hai vật chạm nhau, Unity gọi một phương thức của bạn và đưa vào vật vừa chạm. Bạn ôn cách nhận object qua tham số, so sánh chữ, và kiểm tra `null`.

=== Y Tham số có thể là cả một object
Tới giờ tham số hay là một con số. Nó cũng có thể là **một vật**, và phương thức nhìn được mọi thứ `public` của vật đó:

```csharp
Vat v = new Vat();
v.nhan = "Zombie";
v.mau = 60;

DanTrung(v);
Console.WriteLine(v.mau);

void DanTrung(Vat trung)
{
    Console.WriteLine($"Trung {trung.nhan}");
    trung.mau -= 20;
}

class Vat
{
    public string nhan = "";
    public int mau;
}
```
```text
Trung Zombie
40
```

Máu của `v` giảm thật, vì `trung` là tên thứ hai của **cùng một vật**. Unity cũng làm vậy: `OnTriggerEnter2D(Collider2D other)` đưa cho bạn vật vừa chạm qua tham số `other`.

=== Y Lọc đúng vật cần xử lý
Đạn có thể chạm zombie, wall hoặc mặt đất. Phần đầu phương thức nên **loại những trường hợp không quan tâm** rồi mới xử lý:

```csharp
DanCham("Dat");
DanCham("Zombie");

void DanCham(string nhan)
{
    if (nhan != "Zombie")
    {
        Console.WriteLine($"Bo qua {nhan}");
        return;
    }

    Console.WriteLine("Tru 20 mau");
}
```
```text
Bo qua Dat
Tru 20 mau
```

`return` sớm như vậy giúp phần chính không bị lồng trong nhiều lớp `if`. Trong Unity, nhãn này gọi là **Tag** và kiểm tra bằng `other.CompareTag("Zombie")`.

=== Y null: chỗ đáng lẽ có vật mà lại trống
`null` nghĩa là "không có object nào". Gọi phương thức trên `null` thì chương trình dừng với lỗi `NullReferenceException`, lỗi gặp nhiều nhất trong Unity.

```csharp
using UnityEngine;

public class MauWalker : MonoBehaviour
{
    public int mau = 60;
}

public class VienDan : MonoBehaviour
{
    void OnTriggerEnter2D(Collider2D other)
    {
        MauWalker w = other.GetComponent<MauWalker>();

        if (w == null)
        {
            return;
        }

        w.mau -= 20;
        Destroy(gameObject);
    }
}
```

`GetComponent<MauWalker>()` tìm script `MauWalker` trên vật vừa chạm. Vật đó không có thì kết quả là `null`, nên phải hỏi `if (w == null)` trước khi dùng `w.mau`.

=== HOI
--- Đoạn code này in ra gì?
```csharp
Tui t = new Tui();
ThemGo(t);
ThemGo(t);
Console.WriteLine(t.go);

void ThemGo(Tui x)
{
    x.go += 3;
}

class Tui
{
    public int go = 0;
}
```
- `0`
- `3`
+ `6`
VISAO: `x` và `t` là cùng một túi, nên mỗi lần gọi cộng thật vào túi đó.
--- `NullReferenceException` ở dòng `w.mau -= 20;` nghĩa là gì?
- `mau` đang bằng 0
+ `w` đang là `null`, không có object nào để lấy `mau`
- Viết sai cú pháp
VISAO: Máu bằng 0 không gây lỗi. Lỗi này luôn nói rằng thứ đứng **trước dấu chấm** đang trống.
--- Đoạn code này in ra gì?
```csharp
Kiem("Wall");
void Kiem(string nhan)
{
    if (nhan == "wall")
    {
        Console.WriteLine("Dung lai");
        return;
    }
    Console.WriteLine("Di tiep");
}
```
- `Dung lai`
+ `Di tiep`
VISAO: C# phân biệt chữ hoa và chữ thường: `"Wall"` khác `"wall"`. Đặt Tag trong Unity cũng phải gõ đúng từng chữ.

=== LAM Viên đạn chỉ trúng zombie
Viết phương thức `Trung(Vat v)`: nếu nhãn khác `Zombie` thì bỏ qua, nếu đúng thì trừ 20 máu và in máu còn lại. Thử với một wall 200 máu và một Walker 60 máu:
```text
Wall: bo qua
Zombie: con 40
```
GOIY: Class `Vat` cần hai biến `nhan` và `mau`.
GOIY: Kiểm tra trường hợp bỏ qua trước rồi `return`.
GIAI:
```csharp
Vat wall = new Vat { nhan = "Wall", mau = 200 };
Vat walker = new Vat { nhan = "Zombie", mau = 60 };

Trung(wall);
Trung(walker);

void Trung(Vat v)
{
    if (v.nhan != "Zombie")
    {
        Console.WriteLine($"{v.nhan}: bo qua");
        return;
    }

    v.mau -= 20;
    Console.WriteLine($"{v.nhan}: con {v.mau}");
}

class Vat
{
    public string nhan = "";
    public int mau;
}
```
```text
Wall: bo qua
Zombie: con 40
```
`new Vat { nhan = "Wall", mau = 200 }` là cách viết gọn: tạo object và điền giá trị ngay trong một dòng.
