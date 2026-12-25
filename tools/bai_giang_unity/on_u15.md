PHUT: 12
TOINAY: State Machine là cách nói "lúc này đang ở trạng thái nào, và khi nào thì chuyển sang trạng thái khác". Trong C#, trạng thái là `enum`, còn chọn việc theo trạng thái là `switch`.

=== Y enum: danh sách tên cố định
Lưu trạng thái bằng chữ thì gõ sai một chữ là hỏng mà không ai báo. `enum` cho bạn một danh sách tên, gõ sai là Rider gạch đỏ ngay:

```csharp
TrangThai tt = TrangThai.Ngay;
Console.WriteLine(tt);

tt = TrangThai.Dem;
Console.WriteLine(tt == TrangThai.Dem);

enum TrangThai
{
    Ngay,
    HoangHon,
    Dem,
    KetToan
}
```
```text
Ngay
True
```

Biến `tt` tại một thời điểm chỉ giữ **đúng một** trong bốn tên. Nhờ vậy game không thể vừa là ngày vừa là đêm. Nếu dùng bốn biến `bool` thì chuyện đó rất dễ xảy ra.

=== Y switch: mỗi trạng thái một việc
```csharp
TrangThai tt = TrangThai.HoangHon;

switch (tt)
{
    case TrangThai.Ngay:
        Console.WriteLine("Loot hoac xay");
        break;

    case TrangThai.HoangHon:
        Console.WriteLine("10 giay ve vi tri");
        break;

    case TrangThai.Dem:
        Console.WriteLine("Zombie toi");
        break;
}

enum TrangThai { Ngay, HoangHon, Dem }
```
```text
10 giay ve vi tri
```

- `switch (tt)` nhìn giá trị của `tt`, nhảy thẳng tới `case` khớp.
- `break;` kết thúc nhánh đó. Thiếu nó, C# báo lỗi.
- Nhánh `default:` (nếu có) chạy khi không `case` nào khớp.

=== Y Chuyển trạng thái ở một chỗ duy nhất
Lúc **vừa vào** một trạng thái thường có việc chỉ làm một lần: đổi nhạc, thả zombie. Gom việc đó vào một phương thức:

```csharp
TrangThai tt = TrangThai.Ngay;
int ap = 2;

ap -= 2;

if (tt == TrangThai.Ngay && ap <= 0)
{
    ChuyenSang(TrangThai.HoangHon);
}

void ChuyenSang(TrangThai moi)
{
    Console.WriteLine($"{tt} -> {moi}");
    tt = moi;
}

enum TrangThai { Ngay, HoangHon, Dem }
```
```text
Ngay -> HoangHon
```

:::key Hai câu hỏi cho mỗi trạng thái
Đang ở đây thì **làm gì mỗi khung hình**? Và **điều kiện nào** thì rời đi, đi tới đâu? Trả lời được hai câu này cho từng trạng thái là vẽ xong state machine, code chỉ là chép lại.
:::

=== HOI
--- Đoạn code này in ra gì?
```csharp
Den d = Den.Vang;
switch (d)
{
    case Den.Xanh: Console.WriteLine("Di"); break;
    case Den.Vang: Console.WriteLine("Cham"); break;
    default: Console.WriteLine("Dung"); break;
}
enum Den { Xanh, Vang, Do }
```
- `Di`
+ `Cham`
- `Dung`
VISAO: `d` là `Vang` nên nhảy thẳng tới nhánh đó. `default` chỉ chạy khi không nhánh nào khớp, ví dụ `Do`.
--- Vì sao dùng `enum` thay cho `string` để giữ trạng thái?
- Vì `enum` in ra đẹp hơn
+ Vì gõ sai tên thì Rider báo lỗi ngay
- Vì `string` không so sánh được
VISAO: `"Hoanghon"` và `"HoangHon"` đều là chuỗi hợp lệ, sai mà vẫn chạy. Với `enum`, tên không có trong danh sách thì không biên dịch được.
--- Walker đang ở trạng thái đánh wall, và wall vừa sập. Việc cần làm là gì?
+ Chuyển sang trạng thái đi tới player
- Giữ nguyên trạng thái, chờ wall mọc lại
- Xóa Walker
VISAO: "Wall sập" là **điều kiện rời đi** của trạng thái đánh wall. Mỗi trạng thái đều cần ít nhất một lối ra.

=== LAM Vòng một ngày
Viết `enum TrangThai { Ngay, HoangHon, Dem, KetToan }` và phương thức `TrangThai Tiep(TrangThai t)` trả về trạng thái kế tiếp. Sau `KetToan` thì quay lại `Ngay`. Bắt đầu từ `Ngay`, chuyển 4 lần:
```text
HoangHon
Dem
KetToan
Ngay
```
GOIY: Trong `switch`, mỗi nhánh `return` luôn trạng thái kế tiếp thì không cần `break`.
GOIY: Dùng `default: return TrangThai.Ngay;` cho nhánh `KetToan`.
GIAI:
```csharp
TrangThai tt = TrangThai.Ngay;

for (int i = 0; i < 4; i++)
{
    tt = Tiep(tt);
    Console.WriteLine(tt);
}

TrangThai Tiep(TrangThai t)
{
    switch (t)
    {
        case TrangThai.Ngay: return TrangThai.HoangHon;
        case TrangThai.HoangHon: return TrangThai.Dem;
        case TrangThai.Dem: return TrangThai.KetToan;
        default: return TrangThai.Ngay;
    }
}

enum TrangThai { Ngay, HoangHon, Dem, KetToan }
```
```text
HoangHon
Dem
KetToan
Ngay
```
Đây là khung của việc **GameManager chạy vòng Ngày, Hoàng hôn, Đêm, Kết toán**. Trong game thật còn thêm một lối ra nữa: player chết thì sang Game Over.
