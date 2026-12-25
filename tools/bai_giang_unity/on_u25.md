PHUT: 10
TOINAY: Animator nâng cao hay dùng số nguyên để chọn nhánh, và trộn animation theo một tỉ lệ. Bạn ôn `enum` đổi sang số, `switch` dạng gọn, và cách đi từ giá trị này sang giá trị kia một cách mượt.

=== Y enum thật ra là số nguyên
Mỗi tên trong `enum` ứng với một con số, bắt đầu từ 0. Đổi qua lại bằng cách ghi kiểu trong ngoặc:

```csharp
VuKhi v = VuKhi.Riu;

Console.WriteLine(v);
Console.WriteLine((int)v);
Console.WriteLine((VuKhi)0);

enum VuKhi { Pistol, Dao, Riu }
```
```text
Riu
2
Pistol
```

Trong Animator, tạo tham số kiểu Int tên `VuKhi`, rồi viết `anim.SetInteger("VuKhi", (int)v)`. Code đọc tên cho dễ hiểu, Animator nhận số.

:::warn Thêm tên mới thì thêm ở cuối
Chèn `Shotgun` vào giữa danh sách sẽ làm số của `Dao` và `Riu` bị đẩy lên. Mọi mũi tên trong Animator đang so với số cũ sẽ sai theo.
:::

=== Y switch dạng gọn để chọn giá trị
Khi mỗi nhánh chỉ **chọn một giá trị**, C# có cách viết ngắn hơn `switch` thường:

```csharp
Console.WriteLine(SatThuong(VuKhi.Pistol));
Console.WriteLine(SatThuong(VuKhi.Riu));

int SatThuong(VuKhi v)
{
    return v switch
    {
        VuKhi.Pistol => 20,
        VuKhi.Dao => 20,
        VuKhi.Riu => 40,
        _ => 0
    };
}

enum VuKhi { Pistol, Dao, Riu }
```
```text
20
40
```

`=>` đọc là "thì lấy". Dấu `_` là "mọi trường hợp còn lại", giống `default`.

=== Y Trộn hai giá trị theo tỉ lệ
Blend Tree trộn animation đi và chạy theo một số từ 0 tới 1. Phép tính bên dưới gọi là **Lerp**:

```csharp
Console.WriteLine(Lerp(0, 10, 0f));
Console.WriteLine(Lerp(0, 10, 0.5f));
Console.WriteLine(Lerp(4, 8, 0.25f));

float Lerp(float a, float b, float t)
{
    return a + (b - a) * t;
}
```
```text
0
5
5
```

`t = 0` là đứng ở `a`, `t = 1` là tới `b`, `0.5` là chính giữa. Unity có sẵn `Mathf.Lerp`, và bản tự giữ `t` trong khoảng 0 tới 1.

=== HOI
--- Đoạn code này in ra gì?
```csharp
Console.WriteLine((int)Anim.Ban);
enum Anim { Dung, Di, Ban, Chet }
```
- `3`
+ `2`
- `Ban`
VISAO: Đếm từ 0: Dung là 0, Di là 1, Ban là 2.
--- Đoạn code này in ra gì?
```csharp
int dem = 7;
string loai = dem switch
{
    1 => "De",
    10 => "Boss",
    _ => "Thuong"
};
Console.WriteLine(loai);
```
- `De`
- `Boss`
+ `Thuong`
VISAO: 7 không khớp nhánh nào nên rơi vào `_`.
--- `Mathf.Lerp(100f, 200f, 0.1f)` bằng bao nhiêu?
- 101
+ 110
- 120
VISAO: Khoảng cách là 100, lấy 0.1 của nó là 10, cộng vào điểm đầu 100 thành 110.

=== LAM Bảng thông số zombie
Viết `enum Loai { Walker, Runner, Tank }` và phương thức `int Mau(Loai l)` dùng `switch` dạng gọn: 60, 35, 400. Dùng vòng `for` từ 0 tới 2, đổi số sang `Loai` rồi in:
```text
0 Walker 60
1 Runner 35
2 Tank 400
```
GOIY: Trong vòng lặp: `Loai l = (Loai)i;`.
GIAI:
```csharp
for (int i = 0; i < 3; i++)
{
    Loai l = (Loai)i;
    Console.WriteLine($"{i} {l} {Mau(l)}");
}

int Mau(Loai l)
{
    return l switch
    {
        Loai.Walker => 60,
        Loai.Runner => 35,
        Loai.Tank => 400,
        _ => 0
    };
}

enum Loai { Walker, Runner, Tank }
```
```text
0 Walker 60
1 Runner 35
2 Tank 400
```
Cách này ổn khi có vài loại. Từ buổi 28, ScriptableObject sẽ thay cho bảng viết trong code, để bạn sửa số ngay trong Unity.
