PHUT: 10
TOINAY: Animator chọn animation dựa vào các tham số do code đưa sang. Bạn ôn cách rút ra một câu trả lời `bool` từ trạng thái game, và cách tránh gõ sai tên bằng `const`.

=== Y Code chỉ báo tình hình, Animator tự chọn hình
Code không nói "phát animation đi bộ". Code chỉ báo "đang có tốc độ" và "đang chạm đất". Vì vậy việc của bạn là tính ra những câu trả lời đó:

```csharp
int huong = -1;
int dan = 0;

bool dangDi = huong != 0;
bool quayTrai = huong < 0;
bool phaiNap = dan == 0;

Console.WriteLine($"{dangDi} {quayTrai} {phaiNap}");
```
```text
True True True
```

Không cần viết `if (huong != 0) dangDi = true; else dangDi = false;`. Phép so sánh **đã là** `true` hoặc `false`.

=== Y const: đặt tên cho chuỗi dùng nhiều lần
Animator nhận tham số theo **tên dạng chuỗi**. Gõ sai một chữ thì code vẫn biên dịch được, chỉ là animation không đổi (Unity chỉ in một cảnh báo). Cách phòng là gõ tên đúng một lần:

```csharp
Dat(TenAnim.DangDi, true);
Dat(TenAnim.DangDi, false);

void Dat(string ten, bool giaTri)
{
    Console.WriteLine($"{ten} = {giaTri}");
}

static class TenAnim
{
    public const string DangDi = "DangDi";
    public const string Ban = "Ban";
}
```
```text
DangDi = True
DangDi = False
```

- `const` là giá trị **không bao giờ đổi**. Gán lại thì Rider báo lỗi.
- Gõ sai `TenAnim.DanDi` thì Rider gạch đỏ ngay, còn gõ sai `"DanDi"` thì không ai báo.

=== Y Trong Unity
```csharp
using UnityEngine;

public class AnimPlayer : MonoBehaviour
{
    private const string DANG_DI = "DangDi";
    private const string BAN = "Ban";

    public Animator anim;
    public SpriteRenderer hinh;

    public void CapNhat(float huong)
    {
        anim.SetBool(DANG_DI, huong != 0f);

        if (huong != 0f)
        {
            hinh.flipX = huong < 0f;
        }
    }

    public void KhiBan()
    {
        anim.SetTrigger(BAN);
    }
}
```

| Loại tham số | Dùng cho | Ví dụ |
|---|---|---|
| Bool | trạng thái **kéo dài** | đang đi, đang nấp |
| Trigger | việc xảy ra **một lần** | bắn, bị thương, chết |
| Float | mức độ | tốc độ chạy |

`flipX` nằm trong `if` để khi đứng yên, player vẫn giữ hướng mặt cuối cùng.

=== HOI
--- Bấm chuột bắn một phát. Dùng loại tham số nào?
- Bool
+ Trigger
- Float
VISAO: Bắn là việc xảy ra một lần. Trigger tự tắt sau khi Animator dùng xong, còn Bool thì bạn phải tự tắt.
--- Đoạn code này in ra gì?
```csharp
int mau = 0;
bool chet = mau <= 0;
mau = 50;
Console.WriteLine(chet);
```
+ `True`
- `False`
VISAO: `chet` được tính lúc `mau` bằng 0 và giữ nguyên kết quả đó. Đổi `mau` về sau không làm nó tính lại.
--- Đoạn code này có báo lỗi không?
```csharp
const int BANG_DAN = 12;
BANG_DAN = 30;
Console.WriteLine(BANG_DAN);
```
+ Có, vì `const` không được gán lại
- Không, in ra 30
VISAO: Thứ gì thay đổi được lúc chơi (đạn đang có) thì dùng biến thường. `const` chỉ dành cho luật cố định.

=== LAM Chọn animation cho player
Viết `string ChonAnim(int huong, bool dangBan, int mau)` theo thứ tự ưu tiên: chết, bắn, đi, đứng yên. In kết quả của `(1, true, 100)`, `(1, false, 100)`, `(0, false, 100)`, `(1, true, 0)`:
```text
ban
di
dung
chet
```
GOIY: Ưu tiên cao thì đặt lên trên. Mỗi `if` gặp đúng thì `return` luôn.
GIAI:
```csharp
Console.WriteLine(ChonAnim(1, true, 100));
Console.WriteLine(ChonAnim(1, false, 100));
Console.WriteLine(ChonAnim(0, false, 100));
Console.WriteLine(ChonAnim(1, true, 0));

string ChonAnim(int huong, bool dangBan, int mau)
{
    if (mau <= 0) return "chet";
    if (dangBan) return "ban";
    if (huong != 0) return "di";
    return "dung";
}
```
```text
ban
di
dung
chet
```
Animator làm đúng việc này bằng các mũi tên nối giữa các ô. Viết ra thứ tự ưu tiên trước, rồi mới vẽ mũi tên, thì đỡ rối hơn nhiều.
