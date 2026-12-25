PHUT: 10
TOINAY: Cảnh 3D dùng nhiều bộ ba số (vị trí, góc xoay, kích thước). Bạn ôn cách tạo giá trị bằng `new`, phương thức có trả kết quả, và chuyện chép giá trị khác với dùng chung một object.

=== Y Phương thức trả về kết quả
Phương thức `void` làm xong thì thôi. Phương thức có kiểu khác `void` thì **đưa lại một giá trị** bằng `return`:

```csharp
int tong = TinhSatThuong(20, 3);
Console.WriteLine(tong);

int TinhSatThuong(int moiPhat, int soPhat)
{
    return moiPhat * soPhat;
}
```
```text
60
```

- Chữ `int` đứng trước tên cho biết kết quả là số nguyên.
- `return` vừa đưa kết quả ra, vừa **kết thúc** phương thức. Dòng viết sau `return` không chạy.
- Thứ tự tham số quan trọng: `TinhSatThuong(20, 3)` thì 20 vào `moiPhat`, 3 vào `soPhat`.

=== Y new với ba con số
Trong Unity 3D, `Vector3` gói ba số `x`, `y`, `z`:

```csharp
using UnityEngine;

public class DatHop : MonoBehaviour
{
    void Start()
    {
        transform.position = new Vector3(0f, 1f, 5f);
        transform.localScale = new Vector3(2f, 2f, 2f);
        transform.position += LenCao(3f);
    }

    Vector3 LenCao(float met)
    {
        return new Vector3(0f, met, 0f);
    }
}
```

`LenCao(3f)` trả về một `Vector3`, rồi `+=` cộng nó vào vị trí. Vật từ độ cao 1 lên độ cao 4.

=== Y Chép giá trị hay dùng chung?
Đây là chỗ hay gây lỗi khó hiểu. Số và `Vector3` khi gán thì được **chép ra bản mới**. Còn object của `class` khi gán thì hai tên cùng chỉ vào **một** vật:

```csharp
int a = 5;
int b = a;
b = 9;
Console.WriteLine(a);

Den den1 = new Den();
Den den2 = den1;
den2.doSang = 9;
Console.WriteLine(den1.doSang);

class Den
{
    public int doSang = 5;
}
```
```text
5
9
```

`a` vẫn là 5 vì `b` là bản chép. `den1` đổi thành 9 vì `den2` chỉ là **tên thứ hai** của cùng một cái đèn.

:::key Liên hệ với Unity
`Transform` và mọi component là class, nên hai biến có thể cùng trỏ vào một vật. `Vector3` thì được chép, nên sửa bản chép xong phải gán lại vào `transform.position`.
:::

=== HOI
--- Đoạn code này in ra gì?
```csharp
Console.WriteLine(Nhan(4));

int Nhan(int x)
{
    return x * 10;
}
```
- `4`
+ `40`
- `410`
VISAO: `x` bằng 4, `return` đưa ra 40, rồi `WriteLine` in con số đó.
--- `new Vector3(0f, 2f, 0f)` là điểm nằm ở đâu?
- Lệch phải 2 mét
+ Cao 2 mét
- Xa phía trước 2 mét
VISAO: Thứ tự là x, y, z. Số thứ hai là `y`, tức độ cao.
--- Đoạn code này in ra gì?
```csharp
Hop h1 = new Hop();
Hop h2 = h1;
h2.cao = 7;
Console.WriteLine(h1.cao);

class Hop
{
    public int cao = 1;
}
```
- `1`
+ `7`
VISAO: `Hop` là class, nên `h2 = h1` không tạo hộp mới. Hai tên cùng chỉ một hộp.

=== LAM Bao lâu thì Walker tới wall?
Viết phương thức `TinhGiay(int khoangCach, int tocDo)` trả về số giây để đi hết quãng đường. Walker đi 1 unit mỗi giây, wall cách 14 unit. Một con khác đi 2 unit mỗi giây. In ra:
```text
Walker toi sau 14 giay
Con nhanh hon toi sau 7 giay
```
GOIY: Thời gian bằng quãng đường chia tốc độ.
GOIY: Gọi phương thức ngay trong câu in: `$"Walker toi sau {TinhGiay(14, 1)} giay"`.
GIAI:
```csharp
Console.WriteLine($"Walker toi sau {TinhGiay(14, 1)} giay");
Console.WriteLine($"Con nhanh hon toi sau {TinhGiay(14, 2)} giay");

int TinhGiay(int khoangCach, int tocDo)
{
    return khoangCach / tocDo;
}
```
```text
Walker toi sau 14 giay
Con nhanh hon toi sau 7 giay
```
Runner đi 3.5 unit mỗi giây thì phải đổi cả tham số lẫn kết quả sang `float`. Với `float`, Runner mất đúng 4 giây.
