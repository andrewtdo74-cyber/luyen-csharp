PHUT: 12
TOINAY: MonoBehaviour là class cha của mọi script. Bạn ôn lại kế thừa ở mức vừa đủ, biến của class khác biến trong phương thức ra sao, và cách đếm thời gian chờ giữa hai phát bắn.

=== Y Unity gọi phương thức của bạn theo tên
Bạn viết `Start` và `Update` nhưng không bao giờ tự gọi chúng. Unity làm việc đó. Chương trình dưới đây đóng vai Unity để bạn thấy thứ tự:

```csharp
Kich k = new Kich();
k.Awake();
k.Start();
for (int khung = 1; khung <= 3; khung++)
{
    k.Update();
}

class Kich
{
    int dem = 0;

    public void Awake() { Console.WriteLine("Awake"); }
    public void Start() { Console.WriteLine("Start"); }
    public void Update()
    {
        dem++;
        Console.WriteLine($"Update lan {dem}");
    }
}
```
```text
Awake
Start
Update lan 1
Update lan 2
Update lan 3
```

:::warn Sai một chữ hoa là Unity không gọi
`update()` hay `Updated()` vẫn là phương thức hợp lệ, nên Rider không báo lỗi. Nhưng Unity chỉ tìm đúng tên `Update`. Script "không chạy" thì hãy nhìn tên phương thức trước.
:::

=== Y Biến của class sống lâu, biến trong phương thức thì không
```csharp
Dem d = new Dem();
d.Update();
d.Update();
d.Update();

class Dem
{
    int cuaClass = 0;

    public void Update()
    {
        int trongHam = 0;
        cuaClass++;
        trongHam++;
        Console.WriteLine($"{cuaClass} va {trongHam}");
    }
}
```
```text
1 va 1
2 va 1
3 va 1
```

`trongHam` được tạo lại từ đầu mỗi lần `Update` chạy nên luôn là 1. Thứ gì cần **nhớ qua nhiều khung hình** (máu, đạn, đồng hồ) phải là biến của class.

=== Y Thời gian chờ giữa hai lần bắn
Pistol bắn 3 phát mỗi giây. Giữ chuột thì `Update` chạy hàng chục lần mỗi giây, nên phải có biến đếm ngược thời gian chờ:

```csharp
using UnityEngine;

public class ThuBan : MonoBehaviour
{
    public float phatMoiGiay = 3f;

    private float conCho = 0f;

    void Update()
    {
        conCho -= Time.deltaTime;

        if (conCho <= 0f)
        {
            Debug.Log("Ban!");
            conCho = 1f / phatMoiGiay;
        }
    }
}
```

1. Mỗi khung hình, trừ bớt thời gian vừa trôi qua.
2. Hết thời gian chờ thì bắn, rồi đặt lại thời gian chờ.
3. `1f / phatMoiGiay` đổi "3 phát mỗi giây" thành "mỗi phát cách nhau khoảng 0,33 giây".

=== HOI
--- Biến `soDan` cần giữ giá trị qua nhiều khung hình. Khai báo ở đâu?
- Trong `Update()`
- Trong `Start()`
+ Trong class, ngoài mọi phương thức
VISAO: Biến khai báo trong phương thức biến mất khi phương thức chạy xong. Khai báo trong `Start()` thì `Update()` cũng không nhìn thấy.
--- Đoạn code này in ra gì?
```csharp
Sung s = new Sung();
s.Ban();
s.Ban();
Console.WriteLine(s.dan);

class Sung
{
    public int dan = 12;

    public void Ban()
    {
        dan--;
    }
}
```
- `12`
- `11`
+ `10`
VISAO: `dan` là biến của class nên nhớ được qua hai lần gọi: 12, 11, rồi 10.
--- Rìu đánh 1 đòn mỗi giây, dao 2 đòn mỗi giây. Thời gian chờ của dao là bao nhiêu?
- 2 giây
- 1 giây
+ 0,5 giây
VISAO: Lấy 1 chia cho số đòn mỗi giây: 1 / 2 = 0,5 giây.

=== LAM Băng đạn biết từ chối khi hết đạn
Viết class `Sung` có `dan = 2` và phương thức `Ban()`: còn đạn thì trừ 1 và in số còn lại, hết đạn thì in câu nhắc nạp. Gọi `Ban()` ba lần:
```text
Ban! Con 1
Ban! Con 0
Het dan, bam R
```
GOIY: Kiểm tra hết đạn **trước**, gặp thì in rồi `return;` để dừng tại đó.
GOIY: `return;` trong phương thức `void` nghĩa là "thôi, không làm phần dưới nữa".
GIAI:
```csharp
Sung s = new Sung();
s.Ban();
s.Ban();
s.Ban();

class Sung
{
    public int dan = 2;

    public void Ban()
    {
        if (dan <= 0)
        {
            Console.WriteLine("Het dan, bam R");
            return;
        }

        dan--;
        Console.WriteLine($"Ban! Con {dan}");
    }
}
```
```text
Ban! Con 1
Ban! Con 0
Het dan, bam R
```
Ghép bài này với đoạn thời gian chờ ở trên là gần đủ việc **Bắn pistol, có băng đạn và nạp đạn** trong game của bạn.
