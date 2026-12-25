PHUT: 12
TOINAY: ScriptableObject là một file chứa số liệu, dùng chung cho nhiều vật. Bạn ôn cách tách số liệu khỏi hành động, và vì sao dùng chung một object vừa tiện vừa dễ gây lỗi.

=== Y Tách số liệu cố định khỏi thứ đang thay đổi
Mười Walker có cùng máu tối đa và tốc độ, nhưng máu **hiện tại** mỗi con một khác. Hai loại thông tin này nên nằm ở hai nơi:

```csharp
ZombieData walkerData = new ZombieData { ten = "Walker", mauToiDa = 60 };

Zombie a = new Zombie(walkerData);
Zombie b = new Zombie(walkerData);

a.mau -= 20;

Console.WriteLine($"{a.data.ten}: {a.mau}/{a.data.mauToiDa}");
Console.WriteLine($"{b.data.ten}: {b.mau}/{b.data.mauToiDa}");

class ZombieData
{
    public string ten = "";
    public int mauToiDa;
}

class Zombie
{
    public ZombieData data;
    public int mau;

    public Zombie(ZombieData d)
    {
        data = d;
        mau = d.mauToiDa;
    }
}
```
```text
Walker: 40/60
Walker: 60/60
```

`ZombieData` là tờ thông số, `Zombie` là con zombie thật. Đổi một số trong tờ thông số thì mọi con sinh ra **sau đó** đều đổi theo.

=== Y Dùng chung nghĩa là sửa một nơi, đổi mọi nơi
```csharp
Data chung = new Data { mau = 60 };
Data x = chung;
Data y = chung;

x.mau -= 20;
Console.WriteLine(y.mau);

class Data { public int mau; }
```
```text
40
```

`x` và `y` cùng chỉ vào một object, nên trừ ở `x` thì `y` cũng thấy.

:::warn Đừng trừ máu vào ScriptableObject
Bắn một Walker mà cả đàn mất máu là do lỗi này. Tệ hơn, trong Unity Editor, số bị sửa lúc Play **vẫn còn đó** sau khi dừng. ScriptableObject chỉ để đọc. Máu hiện tại để ở script của từng con.
:::

=== Y Trong Unity
```csharp
using UnityEngine;

[CreateAssetMenu(menuName = "ZombieTown/Zombie Data")]
public class ZombieSO : ScriptableObject
{
    public string ten;
    public int mauToiDa = 60;
    public float tocDo = 1f;
}

public class ZombieThat : MonoBehaviour
{
    public ZombieSO data;

    private int mau;

    void Start()
    {
        mau = data.mauToiDa;
        Debug.Log($"{data.ten} co {mau} mau");
    }
}
```

- Dòng `CreateAssetMenu` thêm một mục vào menu **Create**, để bạn tạo file `Walker`, `Runner`, `Tank` mà không cần code.
- Không gắn ScriptableObject vào vật. Bạn kéo **file** đó vào ô `Data` trong Inspector.

=== HOI
--- Thông tin nào nên nằm trong ScriptableObject của khẩu Pistol?
+ Sát thương mỗi phát: 20
- Số đạn còn trong băng lúc này
- Thời gian chờ tới phát kế tiếp
VISAO: Sát thương là thông số cố định. Hai thứ còn lại thay đổi liên tục trong lúc chơi, nên thuộc về script.
--- Đoạn code này in ra gì?
```csharp
Data d = new Data { mau = 100 };
int mauRieng = d.mau;
mauRieng -= 30;
Console.WriteLine(d.mau);
class Data { public int mau; }
```
- `70`
+ `100`
VISAO: `int` được chép ra bản riêng, nên trừ vào `mauRieng` không động tới `d`. Đây là cách làm đúng với ScriptableObject.
--- Muốn thêm súng Shotgun vào game đã có Pistol dùng ScriptableObject, bạn làm gì?
- Viết class `Shotgun` mới
+ Tạo thêm một file data và điền số
- Chép script Pistol rồi sửa
VISAO: Nếu cách bắn giống nhau thì chỉ khác con số, không cần code mới. Shotgun bắn 6 viên một lúc thì thêm ô `soVien` vào data là đủ.

=== LAM Tờ thông số cho vũ khí
Viết class `VuKhiData` có `ten`, `satThuong`, `bangDan`. Viết class `Sung` nhận data trong constructor, có `dan` riêng và phương thức `Ban()`. Tạo hai khẩu Pistol **cùng một data**, bắn khẩu thứ nhất 2 phát:
```text
Khau 1: 10/12
Khau 2: 12/12
```
GOIY: Trong constructor: `data = d; dan = d.bangDan;`.
GOIY: `Ban()` chỉ trừ `dan`, không bao giờ đụng tới `data.bangDan`.
GIAI:
```csharp
VuKhiData pistol = new VuKhiData { ten = "Pistol", satThuong = 20, bangDan = 12 };

Sung s1 = new Sung(pistol);
Sung s2 = new Sung(pistol);

s1.Ban();
s1.Ban();

Console.WriteLine($"Khau 1: {s1.dan}/{s1.data.bangDan}");
Console.WriteLine($"Khau 2: {s2.dan}/{s2.data.bangDan}");

class VuKhiData
{
    public string ten = "";
    public int satThuong;
    public int bangDan;
}

class Sung
{
    public VuKhiData data;
    public int dan;

    public Sung(VuKhiData d)
    {
        data = d;
        dan = d.bangDan;
    }

    public void Ban()
    {
        dan--;
    }
}
```
```text
Khau 1: 10/12
Khau 2: 12/12
```
Đổi `VuKhiData` thành ScriptableObject là bạn có việc **Đưa vũ khí, item, địa điểm vào ScriptableObject**.
