PHUT: 15
TOINAY: Theo tên trong lịch, tối nay học C# cơ bản trong Unity. Bạn ôn bốn thứ gần như script nào cũng có: biến, if, vòng lặp và phương thức. Chỉ cần đọc hiểu, chưa cần thuộc.

=== Y Biến: chỗ để game nhớ một con số
**Biến** là một chiếc hộp có dán tên, bên trong cất một giá trị. Máu của player là một biến, số đạn cũng vậy.

```csharp
int mauPlayer = 100;
Console.WriteLine(mauPlayer);

mauPlayer = mauPlayer - 10;
Console.WriteLine(mauPlayer);
```
```text
100
90
```

- `int mauPlayer = 100;` tạo chiếc hộp tên `mauPlayer` và cất số 100 vào. `int` là kiểu số nguyên.
- `mauPlayer = mauPlayer - 10;` đọc **từ phải sang trái**: lấy số đang có, trừ 10, rồi cất kết quả vào lại hộp. Viết gọn là `mauPlayer -= 10;`.
- Chữ `int` chỉ ghi một lần, lúc tạo hộp.

Bốn kiểu bạn sẽ gặp nhiều nhất trong game:

| Kiểu | Chứa gì | Ví dụ trong game của bạn |
|---|---|---|
| `int` | số nguyên | `int dan = 12;` |
| `float` | số có phần lẻ, **thêm chữ f ở cuối** | `float tocDo = 3.5f;` |
| `bool` | đúng hoặc sai | `bool conSong = true;` |
| `string` | chữ | `string ten = "Walker";` |

:::key In giá trị kèm chữ
Thêm `$` trước dấu nháy, rồi đặt tên biến trong ngoặc nhọn: `$"Mau: {mauPlayer}"` in ra `Mau: 90`.
:::

=== Y if: chỉ làm khi điều kiện đúng
Walker có 60 máu. Hết máu thì chết, còn máu thì đi tiếp:

```csharp
int mauWalker = 60;
mauWalker -= 20;

if (mauWalker <= 0)
{
    Console.WriteLine("Walker chet");
}
else
{
    Console.WriteLine($"Walker con {mauWalker} mau");
}
```
```text
Walker con 40 mau
```

Trong ngoặc tròn là một câu hỏi chỉ trả lời được **đúng** hoặc **sai**. Đúng thì chạy khối thứ nhất, sai thì chạy khối `else`. Không bao giờ chạy cả hai.

| Viết | Nghĩa là |
|---|---|
| `a == b` | a bằng b (**hai** dấu bằng) |
| `a != b` | a khác b |
| `a <= 0` | a nhỏ hơn hoặc bằng 0 |
| `a > 0 && b > 0` | cả hai điều kiện cùng đúng |

:::reveal Đoán thử: vì sao viết `<= 0` mà không viết `== 0`?
Walker còn 10 máu, trúng phát đạn 20 thì máu thành **-10**. Số -10 không bằng 0, nên nếu viết `== 0` thì Walker sẽ sống mãi.
:::

=== Y Vòng lặp for: làm một việc nhiều lần
Đêm 1 mở đầu bằng 3 Walker. Thay vì chép một dòng ba lần, dùng `for`:

```csharp
for (int i = 1; i <= 3; i++)
{
    Console.WriteLine($"Walker so {i} xuat hien");
}
```
```text
Walker so 1 xuat hien
Walker so 2 xuat hien
Walker so 3 xuat hien
```

Trong ngoặc của `for` có ba phần, cách nhau bằng dấu chấm phẩy:
1. `int i = 1` tạo biến đếm, bắt đầu từ 1.
2. `i <= 3` là điều kiện: còn đúng thì còn lặp.
3. `i++` tăng `i` thêm 1 sau mỗi vòng.

:::warn Trong Unity, đừng dùng vòng lặp để di chuyển
Vòng `for` chạy **xong hết** trong một khung hình. Muốn vật đi dần dần thì đặt lệnh di chuyển trong `Update()`, vì Unity tự gọi `Update()` lặp lại.
:::

=== Y Phương thức: đặt tên cho một nhóm lệnh
Player có thể mất máu vì Walker, Runner hay Tank. Viết cách trừ máu **một lần**, đặt tên cho nó, rồi gọi lại:

```csharp
int mau = 100;

TruMau(10);
TruMau(30);

void TruMau(int satThuong)
{
    mau -= satThuong;
    Console.WriteLine($"Mat {satThuong}, con {mau}");
}
```
```text
Mat 10, con 90
Mat 30, con 60
```

- `TruMau(10)` là **gọi**: chạy các lệnh bên trong `TruMau`, với `satThuong` bằng 10.
- `satThuong` là **tham số**: chỗ trống để mỗi lần gọi điền một số khác nhau.
- `void` nghĩa là làm việc xong thì thôi, không trả về kết quả.

Ghép các mảnh này vào một script Unity thì trông như sau:

```csharp
using UnityEngine;

public class PlayerHealth : MonoBehaviour
{
    public int mau = 100;

    void Start()
    {
        TruMau(10);
    }

    void TruMau(int satThuong)
    {
        mau -= satThuong;
        Debug.Log($"Mat {satThuong}, con {mau}");
    }
}
```

| Console C# | Trong Unity |
|---|---|
| `Console.WriteLine(...)` | `Debug.Log(...)` |
| Chạy từ dòng đầu tiên | Chạy từ `Start()`, rồi `Update()` mỗi khung hình |
| Biến viết ở đầu file | Biến viết trong class, thêm `public` để hiện ra Inspector |

=== HOI
--- Đoạn code này in ra gì?
```csharp
int dan = 12;
dan -= 3;
dan -= 1;
Console.WriteLine(dan);
```
- `12`
- `9`
+ `8`
VISAO: 12 trừ 3 còn 9, trừ tiếp 1 còn **8**. Mỗi dòng `-=` dùng số đang có trong hộp, không phải số ban đầu.
--- Dòng nào khai báo đúng tốc độ của Runner?
- `float tocDo = 3.5;`
+ `float tocDo = 3.5f;`
- `int tocDo = 3.5f;`
VISAO: Kiểu `float` cần chữ **f** ở cuối số lẻ. Còn `int` chỉ chứa số nguyên nên không cất được 3.5.
--- Wall còn 5 máu. Đoạn code này in ra gì?
```csharp
int mauWall = 5;
mauWall -= 20;
if (mauWall == 0)
{
    Console.WriteLine("Wall sap");
}
else
{
    Console.WriteLine("Wall con dung");
}
```
- `Wall sap`
+ `Wall con dung`
VISAO: Máu thành -15, mà -15 không bằng 0, nên chạy vào `else`. Đây là lỗi thật hay gặp trong game. Sửa thành `mauWall <= 0`.
--- Muốn in 5 dòng, điền gì vào chỗ trống: `for (int i = 1; ____; i++)`?
- `i < 5`
+ `i <= 5`
- `i == 5`
VISAO: `i` chạy 1, 2, 3, 4, 5 là đủ 5 lần. Với `i < 5` thì dừng ở 4. Với `i == 5` thì vòng lặp không chạy lần nào, vì lúc đầu `i` bằng 1.

=== LAM Bắn hạ một Walker
Walker có 60 máu, mỗi phát pistol gây 20 sát thương. Viết phương thức `TrungDan` để trừ 20 máu và in kết quả, rồi gọi nó 3 lần. Kết quả phải ra như sau:
```text
Walker con 40 mau
Walker con 20 mau
Walker chet
```
GOIY: Biến `int mauWalker = 60;` đặt ở ngoài phương thức, trên cùng.
GOIY: Trong `TrungDan`, trừ máu trước, rồi mới dùng `if (mauWalker <= 0)` để chọn câu cần in.
GOIY: Gọi 3 lần bằng ba dòng `TrungDan();`, hoặc đặt một dòng đó trong vòng `for`.
GIAI:
```csharp
int mauWalker = 60;

for (int i = 1; i <= 3; i++)
{
    TrungDan();
}

void TrungDan()
{
    mauWalker -= 20;

    if (mauWalker <= 0)
    {
        Console.WriteLine("Walker chet");
    }
    else
    {
        Console.WriteLine($"Walker con {mauWalker} mau");
    }
}
```
```text
Walker con 40 mau
Walker con 20 mau
Walker chet
```
Bài này có đủ cả bốn thứ vừa ôn. Việc **Player và Walker có máu** trong game của bạn cũng dùng đúng đoạn này, chỉ đổi `Console.WriteLine` thành `Debug.Log`.
