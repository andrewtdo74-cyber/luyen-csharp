PHUT: 12
TOINAY: Data và config là để toàn bộ con số của game ở một nơi dễ sửa. Bạn ôn `Dictionary` để tra theo tên, và cách mô tả một wave bằng danh sách.

=== Y Dictionary: tra theo tên thay vì theo số thứ tự
`List` hỏi "món thứ mấy". `Dictionary` hỏi "món tên gì":

```csharp
Dictionary<string, int> kho = new Dictionary<string, int>();
kho["go"] = 5;
kho["dinh"] = 2;

kho["go"] += 3;
Console.WriteLine(kho["go"]);
Console.WriteLine(kho.ContainsKey("xang"));
```
```text
8
False
```

- `<string, int>`: tra bằng chuỗi, nhận về số nguyên. Phần dùng để tra gọi là **khóa** (key).
- `kho["go"] = 5` thêm mới nếu chưa có, ghi đè nếu đã có.
- Lấy khóa chưa có, ví dụ `kho["xang"]`, thì chương trình dừng với lỗi `KeyNotFoundException`.

=== Y TryGetValue: tra an toàn
```csharp
Dictionary<string, int> kho = new Dictionary<string, int> { ["go"] = 4 };

Console.WriteLine(Dem("go"));
Console.WriteLine(Dem("xang"));

int Dem(string ten)
{
    if (kho.TryGetValue(ten, out int sl))
    {
        return sl;
    }

    return 0;
}
```
```text
4
0
```

Đây là khuôn `out` quen thuộc từ phần ôn buổi 12: trả về `bool` cho câu "có không", kèm giá trị nếu có.

=== Y Mô tả wave bằng dữ liệu
Đêm 1 trong GDD của bạn là: giây 0 có 3 Walker, giây 14 có 5 Walker. Viết thành dữ liệu thì code sinh zombie chỉ cần **đọc**:

```csharp
List<Dot> dem1 = new List<Dot>
{
    new Dot { giay = 0, loai = "Walker", soLuong = 3 },
    new Dot { giay = 14, loai = "Walker", soLuong = 5 },
};

int tong = 0;

foreach (Dot d in dem1)
{
    Console.WriteLine($"Giay {d.giay}: {d.soLuong} {d.loai}");
    tong += d.soLuong;
}

Console.WriteLine($"Tong {tong}");

class Dot
{
    public int giay;
    public string loai = "";
    public int soLuong;
}
```
```text
Giay 0: 3 Walker
Giay 14: 5 Walker
Tong 8
```

:::key Dấu hiệu con số nên nằm ngoài code
Bạn sẽ còn muốn chỉnh nó khi chơi thử. Số lượng zombie, sát thương, chi phí AP đều thuộc loại này. Còn số 60 trong "một phút có 60 giây" thì để trong code.
:::

=== HOI
--- Đoạn code này in ra gì?
```csharp
var d = new Dictionary<string, int> { ["pin"] = 1 };
d["pin"] = 3;
d["radio"] = 1;
Console.WriteLine($"{d.Count} {d["pin"]}");
```
- `3 3`
+ `2 3`
- `2 1`
VISAO: `d["pin"] = 3` ghi đè chứ không thêm món mới. Vậy có 2 khóa, và `pin` bằng 3.
--- Túi đồ cần "có bao nhiêu viên 9mm?" rất thường xuyên. Dùng gì tiện nhất?
- `List<string>`, đếm lại mỗi lần
+ `Dictionary<string, int>`
- 20 biến `int` rời
VISAO: Hỏi theo tên thì dùng `Dictionary`. Hỏi theo thứ tự, hoặc cần giữ thứ tự, thì dùng `List`.
--- `kho["thuoc"]` báo `KeyNotFoundException`. Nghĩa là gì?
- Kho hết thuốc
+ Chưa từng thêm khóa `"thuoc"` vào kho
- Sai kiểu dữ liệu
VISAO: Hết thuốc thì giá trị là 0 và khóa vẫn còn. Lỗi này là do khóa chưa tồn tại, kể cả vì gõ sai chính tả.

=== LAM Trả vật liệu để xây wall
Kho có 6 gỗ và 1 đinh. Wall gỗ cần 5 gỗ và 2 đinh. Viết `bool DuVatLieu(Dictionary<string, int> can)` kiểm tra kho có đủ **mọi** món không. Gọi hai lần, lần hai sau khi nhặt thêm 3 đinh:
```text
False
True
```
GOIY: Duyệt giá thành: `foreach (var mon in can)`, tên là `mon.Key`, số cần là `mon.Value`.
GOIY: Gặp một món thiếu là `return false;` ngay. Đi hết vòng lặp mà không thiếu gì thì `return true;`.
GIAI:
```csharp
Dictionary<string, int> kho = new Dictionary<string, int> { ["go"] = 6, ["dinh"] = 1 };
Dictionary<string, int> wallGo = new Dictionary<string, int> { ["go"] = 5, ["dinh"] = 2 };

Console.WriteLine(DuVatLieu(wallGo));
kho["dinh"] += 3;
Console.WriteLine(DuVatLieu(wallGo));

bool DuVatLieu(Dictionary<string, int> can)
{
    foreach (var mon in can)
    {
        kho.TryGetValue(mon.Key, out int dangCo);

        if (dangCo < mon.Value)
        {
            return false;
        }
    }

    return true;
}
```
```text
False
True
```
Khi khóa không có, `TryGetValue` đặt `dangCo` bằng 0, nên không cần viết riêng trường hợp đó.
