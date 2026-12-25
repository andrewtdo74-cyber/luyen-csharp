PHUT: 12
TOINAY: Raycast bắn một tia vô hình và trả lời hai câu cùng lúc: có trúng không, và trúng cái gì. Bạn ôn cách một phương thức trả về nhiều kết quả bằng `out`.

=== Y return chỉ đưa ra một giá trị, out đưa thêm
Phương thức dưới đây trả về `bool` cho câu hỏi "có trúng không", và dùng `out` để đưa thêm vị trí trúng:

```csharp
if (BanTia(0, 12, out int viTri))
{
    Console.WriteLine($"Trung o x = {viTri}");
}

bool BanTia(int tu, int tam, out int noiTrung)
{
    int xZombie = 8;

    if (xZombie >= tu && xZombie <= tu + tam)
    {
        noiTrung = xZombie;
        return true;
    }

    noiTrung = 0;
    return false;
}
```
```text
Trung o x = 8
```

- `out int noiTrung` là tham số **đi ra**: phương thức điền giá trị vào, bên gọi nhận lấy.
- Phương thức **bắt buộc** gán giá trị cho `out` trước mọi `return`, kể cả khi không trúng.
- Bên gọi viết `out int viTri` để vừa tạo biến vừa nhận kết quả.

Raycast 3D của Unity dùng đúng khuôn này: `if (Physics.Raycast(goc, huong, out RaycastHit hit, tam))`.

=== Y Raycast 2D trả về một gói kết quả
Bản 2D không dùng `out` mà trả về một gói `RaycastHit2D`. Muốn biết có trúng không thì xem `collider` có trống hay không:

```csharp
using UnityEngine;

public class ThuTia : MonoBehaviour
{
    public float tam = 12f;
    public LayerMask lopZombie;

    void Update()
    {
        RaycastHit2D trung = Physics2D.Raycast(transform.position, Vector2.right, tam, lopZombie);

        if (trung.collider != null)
        {
            Debug.Log($"Trung {trung.collider.name}, cach {trung.distance}");
        }
    }
}
```

Bốn thông tin đưa vào là: bắn **từ đâu**, **hướng nào**, **xa bao nhiêu**, và chỉ xét **layer nào**.

=== Y Tìm con gần nhất trong tầm
Tia dừng lại ở vật đầu tiên. Nếu tự viết, bạn phải đi qua danh sách và giữ lại con gần nhất:

```csharp
int[] viTriZombie = { 11, 4, 7 };
int ganNhat = 999;

foreach (int x in viTriZombie)
{
    if (x < ganNhat)
    {
        ganNhat = x;
    }
}

Console.WriteLine(ganNhat);
```
```text
4
```

Bắt đầu bằng một số rất lớn để con đầu tiên chắc chắn được nhận. Mỗi lần gặp con gần hơn thì thay.

=== HOI
--- Đoạn code này in ra gì?
```csharp
bool ok = LayDan(5, out int conThieu);
Console.WriteLine($"{ok} {conThieu}");

bool LayDan(int can, out int thieu)
{
    int trongKho = 3;
    thieu = Math.Max(can - trongKho, 0);
    return thieu == 0;
}
```
- `True 0`
+ `False 2`
- `False 0`
VISAO: Cần 5 mà kho có 3 nên thiếu 2. `thieu == 0` sai nên trả về `False`.
--- Đoạn code này có báo lỗi không?
```csharp
bool Tim(out int x)
{
    return false;
}
Console.WriteLine(Tim(out int k));
```
+ Có, vì chưa gán giá trị cho `x` trước khi `return`
- Không, `x` tự bằng 0
VISAO: Rider báo `The out parameter 'x' must be assigned to before control leaves the current method`. Thêm `x = 0;` trước `return` là hết.
--- Tia của súng bắn trúng chính collider của player. Cách sửa gọn nhất là gì?
- Giảm tầm bắn
+ Chỉ cho tia xét layer của zombie
- Xóa collider của player
VISAO: Tham số layer khiến tia bỏ qua mọi thứ khác, kể cả player và wall của mình.

=== LAM Dao chỉ đánh con đứng sát
Dao với tới 2 unit về bên phải. Viết `bool DanhDao(int xPlayer, int[] zombie, out int trung)` tìm con **gần nhất** đứng trong tầm. Player ở 0, thử với zombie ở `{ 5, 2, 1 }` và `{ 5, 9 }`:
```text
Trung con o 1
Danh truot
```
GOIY: Trong tầm nghĩa là `x >= xPlayer && x <= xPlayer + 2`.
GOIY: Bắt đầu với `trung = 999;`. Cuối phương thức, còn 999 thì là không trúng con nào.
GIAI:
```csharp
Thu(new int[] { 5, 2, 1 });
Thu(new int[] { 5, 9 });

void Thu(int[] zombie)
{
    if (DanhDao(0, zombie, out int trung))
    {
        Console.WriteLine($"Trung con o {trung}");
    }
    else
    {
        Console.WriteLine("Danh truot");
    }
}

bool DanhDao(int xPlayer, int[] zombie, out int trung)
{
    trung = 999;

    foreach (int x in zombie)
    {
        bool trongTam = x >= xPlayer && x <= xPlayer + 2;

        if (trongTam && x < trung)
        {
            trung = x;
        }
    }

    return trung != 999;
}
```
```text
Trung con o 1
Danh truot
```
Trong Unity bạn không cần danh sách vị trí, vì Raycast hoặc OverlapCircle lo phần tìm. Phần chọn con gần nhất thì vẫn là đoạn này.
