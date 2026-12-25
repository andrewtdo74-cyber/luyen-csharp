PHUT: 10
TOINAY: Cấu hình game 2D là làm việc với toạ độ và kích thước. Bạn ôn số có phần lẻ, phép chia, và cách giữ một con số trong giới hạn.

=== Y int chia int thì mất phần lẻ
Sprite của game bạn dùng 64 pixel cho 1 unit. Một vật rộng 96 pixel thì rộng bao nhiêu unit?

```csharp
Console.WriteLine(96 / 64);
Console.WriteLine(96f / 64f == 1.5f);
```
```text
1
True
```

- `96 / 64` là số nguyên chia số nguyên, C# **bỏ luôn phần lẻ**, ra `1`.
- `96f / 64f` là số lẻ chia số lẻ, ra đúng `1.5`.

Chỉ cần **một** trong hai số là `float` thì kết quả đã có phần lẻ. Đây là lỗi rất hay gặp khi tính tỉ lệ thanh máu:

```csharp
int mau = 50;
int mauToiDa = 200;

float sai = mau / mauToiDa;
float dung = (float)mau / mauToiDa;

Console.WriteLine(sai == 0f);
Console.WriteLine(dung == 0.25f);
```
```text
True
True
```

`(float)mau` nghĩa là "coi `mau` như số float". Thiếu nó, thanh máu sẽ về 0 ngay khi wall mất một chút máu.

=== Y Vị trí 2D là hai con số đi chung
Trong game 2D, mỗi vị trí gồm `x` (trái, phải) và `y` (lên, xuống). Unity gói hai số vào `Vector2`:

```csharp
using UnityEngine;

public class DatViTri : MonoBehaviour
{
    void Start()
    {
        Vector2 cua = new Vector2(3.5f, 0f);
        transform.position = cua;
        Debug.Log(cua.x);
    }
}
```

- `new Vector2(3.5f, 0f)`: số đầu là `x`, số sau là `y`.
- `cua.x` lấy riêng số `x` ra, giống cách lấy `a.mau` của một object.

=== Y Giữ con số trong giới hạn
Player không được đi quá mép phố. Cách viết thẳng là dùng `if`:

```csharp
int x = 14;
int mepTrai = -12;
int mepPhai = 12;

if (x > mepPhai)
{
    x = mepPhai;
}
else if (x < mepTrai)
{
    x = mepTrai;
}

Console.WriteLine(x);
Console.WriteLine(Math.Clamp(-20, mepTrai, mepPhai));
```
```text
12
-12
```

`Math.Clamp(số, nhỏ nhất, lớn nhất)` làm đúng việc của cả khối `if` đó. Trong Unity tên là `Mathf.Clamp`.

=== HOI
--- Đoạn code này in ra gì?
```csharp
Console.WriteLine(7 / 2);
```
- `3.5`
+ `3`
- `4`
VISAO: Hai số nguyên chia nhau thì bỏ phần lẻ, không làm tròn. Muốn có 3.5 thì viết `7f / 2`.
--- Dòng nào tính đúng tỉ lệ máu khi `mau` và `mauToiDa` đều là `int`?
- `float tiLe = mau / mauToiDa;`
+ `float tiLe = (float)mau / mauToiDa;`
- `float tiLe = (float)(mau / mauToiDa);`
VISAO: Viết `(float)(mau / mauToiDa)` thì phép chia trong ngoặc chạy trước nên phần lẻ đã mất rồi mới đổi sang `float`.
--- Đoạn code này in ra gì?
```csharp
Console.WriteLine(Math.Clamp(130, 0, 100));
```
- `130`
+ `100`
- `0`
VISAO: 130 vượt mức lớn nhất nên bị kéo về 100. Hồi máu cho player cũng dùng cách này để không vượt quá 100 HP.

=== LAM Sửa wall không vượt máu tối đa
Wall gỗ có tối đa 200 máu, đang còn 130. Mỗi lần sửa cộng 100. Viết phương thức `SuaWall()` cộng máu, giữ không vượt 200, rồi in máu và số phần trăm còn lại:
```text
Wall 200/200 (100%)
```
GOIY: Cộng trước, rồi dùng `Math.Clamp` hoặc `Math.Min(mauWall, 200)`.
GOIY: Phần trăm bằng `mauWall * 100 / mauToiDa`. Nhân 100 **trước** khi chia thì dùng số nguyên vẫn đúng.
GIAI:
```csharp
int mauToiDa = 200;
int mauWall = 130;

SuaWall();

void SuaWall()
{
    mauWall = Math.Clamp(mauWall + 100, 0, mauToiDa);
    Console.WriteLine($"Wall {mauWall}/{mauToiDa} ({mauWall * 100 / mauToiDa}%)");
}
```
```text
Wall 200/200 (100%)
```
Thử đổi máu ban đầu thành 20: kết quả là `Wall 120/200 (60%)`. Việc **Sửa wall ban ngày** trong lộ trình game dùng đúng công thức này.
