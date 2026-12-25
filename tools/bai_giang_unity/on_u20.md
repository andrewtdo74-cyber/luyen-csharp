PHUT: 10
TOINAY: Mask che bớt một phần hình, thường dùng cho thanh máu và ảnh đại diện. Phần C# đi kèm là đổi máu thành tỉ lệ từ 0 tới 1. Bạn ôn tỉ lệ, giới hạn, và toán tử ba ngôi.

=== Y Từ con số thành tỉ lệ 0 tới 1
Mọi thanh trong giao diện đều cần một số từ 0 (rỗng) tới 1 (đầy). Công thức luôn là **đang có chia cho tối đa**:

```csharp
Console.WriteLine(TiLe(200, 200) == 1f);
Console.WriteLine(TiLe(50, 200) == 0.25f);
Console.WriteLine(TiLe(-10, 200) == 0f);

float TiLe(int dangCo, int toiDa)
{
    return Math.Clamp((float)dangCo / toiDa, 0f, 1f);
}
```
```text
True
True
True
```

`Math.Clamp` giữ cho thanh không bị âm khi wall ăn thêm một đòn lúc đã hết máu. Trong Unity có sẵn `Mathf.Clamp01` làm đúng việc này.

=== Y Toán tử ba ngôi: chọn một trong hai giá trị
Khi `if / else` chỉ để chọn **một giá trị**, viết gọn trong một dòng:

```csharp
int mau = 25;

string sac1;
if (mau <= 30)
{
    sac1 = "do";
}
else
{
    sac1 = "xanh";
}

string sac2 = mau <= 30 ? "do" : "xanh";

Console.WriteLine(sac1);
Console.WriteLine(sac2);
```
```text
do
do
```

Đọc là: `điều kiện ? giá trị khi đúng : giá trị khi sai`. Chỉ nên dùng khi cả dòng còn dễ đọc. Có từ ba lựa chọn trở lên thì quay về `if / else if`.

=== Y Nối vào Unity
```csharp
using UnityEngine;

public class ThanhMauDon : MonoBehaviour
{
    public RectTransform phanDay;
    public float rongToiDa = 200f;

    public void CapNhat(int mau, int toiDa)
    {
        float tiLe = Mathf.Clamp01((float)mau / toiDa);
        phanDay.sizeDelta = new Vector2(rongToiDa * tiLe, phanDay.sizeDelta.y);
    }
}
```

`CapNhat` chỉ cần gọi **khi máu thay đổi**, không cần gọi mỗi khung hình. Phần đầy nằm trong khung có Mask thì phần thừa ra ngoài viền sẽ tự bị che.

=== HOI
--- Đoạn code này in ra gì?
```csharp
int ap = 0;
Console.WriteLine(ap > 0 ? "Ban ngay" : "Hoang hon");
```
- `Ban ngay`
+ `Hoang hon`
VISAO: `ap > 0` là sai, nên lấy giá trị **sau dấu hai chấm**.
--- Thanh máu nhảy thẳng từ đầy xuống rỗng sau một phát đạn. Lỗi nằm ở đâu?
+ Tính `mau / toiDa` với hai số `int`
- Mask bị tắt
- Quên `Time.deltaTime`
VISAO: 180 / 200 với số nguyên ra 0. Thêm `(float)` trước `mau` là đúng.
--- Đoạn code này in ra gì?
```csharp
int conLai = 3;
int toiDa = 12;
Console.WriteLine(conLai * 100 / toiDa);
```
- `0`
+ `25`
- `3`
VISAO: Nhân 100 trước: 300 / 12 = 25. Đây là cách tính phần trăm bằng số nguyên mà không mất phần lẻ quá sớm.

=== LAM Thanh đạn bằng chữ
Viết `string VeThanh(int co, int toiDa)` trả về một thanh 10 ô: ô đầy là `#`, ô trống là `-`. In cho băng đạn 12/12, 6/12 và 0/12:
```text
[##########]
[#####-----]
[----------]
```
GOIY: Số ô đầy là `co * 10 / toiDa`.
GOIY: `new string('#', 5)` tạo ra chuỗi `#####`.
GIAI:
```csharp
Console.WriteLine(VeThanh(12, 12));
Console.WriteLine(VeThanh(6, 12));
Console.WriteLine(VeThanh(0, 12));

string VeThanh(int co, int toiDa)
{
    int day = Math.Clamp(co * 10 / toiDa, 0, 10);
    return "[" + new string('#', day) + new string('-', 10 - day) + "]";
}
```
```text
[##########]
[#####-----]
[----------]
```
Đây là thanh máu thật, chỉ khác là vẽ bằng ký tự. Việc **Thanh máu, AP và đạn dùng Mask** dùng cùng một tỉ lệ cho cả ba thanh.
