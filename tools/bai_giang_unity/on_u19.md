PHUT: 10
TOINAY: Giao diện tốt là hiện đúng con số, đúng lúc, và nút bấm làm đúng việc. Bạn ôn cách định dạng số, và cách đưa một phương thức cho nút bấm giữ hộ.

=== Y Định dạng con số cho dễ đọc
```csharp
int phut = 1;
int giay = 5;
int dan = 7;

Console.WriteLine($"{phut}:{giay}");
Console.WriteLine($"{phut}:{giay:00}");
Console.WriteLine($"{dan,3} / 36");
```
```text
1:5
1:05
  7 / 36
```

- `{giay:00}` luôn hiện đủ hai chữ số, thiếu thì thêm số 0 ở trước. Đồng hồ đếm ngược cần cái này.
- `{dan,3}` chừa đủ 3 chỗ, canh phải. Con số không nhảy qua nhảy lại khi đổi từ 10 xuống 9.

Đổi tổng số giây thành phút và giây thì dùng phép chia và phần dư:

```csharp
int tong = 90;
Console.WriteLine($"{tong / 60}:{tong % 60:00}");
```
```text
1:30
```

=== Y Đưa phương thức cho nơi khác giữ
Nút bấm không biết game của bạn là gì. Bạn đưa cho nó một việc, nó giữ hộ và chạy khi được bấm. Kiểu `Action` giữ được một phương thức:

```csharp
Action khiBam = SuaWall;

Console.WriteLine("Chua bam");
khiBam();

void SuaWall()
{
    Console.WriteLine("Wall +100");
}
```
```text
Chua bam
Wall +100
```

:::key Có ngoặc và không có ngoặc
`SuaWall` là **bản thân phương thức**, để đưa cho nơi khác giữ. `SuaWall()` là **chạy ngay lập tức**. Trong Unity viết `nut.onClick.AddListener(SuaWall);`, không có ngoặc sau `SuaWall`.
:::

=== Y Lambda: phương thức không cần đặt tên
Khi việc cần làm chỉ có một dòng, viết thẳng tại chỗ bằng `() =>`:

```csharp
int ap = 12;
Action nghi = () => ap -= 1;
Action loot = () => ap -= 3;

nghi();
loot();
Console.WriteLine($"Con {ap} AP");
```
```text
Con 8 AP
```

`() => ap -= 1` đọc là "không nhận gì, khi được gọi thì trừ 1 AP". Cách này tiện khi nhiều nút làm việc gần giống nhau, chỉ khác con số.

=== HOI
--- Đoạn code này in ra gì?
```csharp
int tong = 125;
Console.WriteLine($"{tong / 60}:{tong % 60:00}");
```
- `2:5`
+ `2:05`
- `2:08`
VISAO: 125 giây là 2 phút, dư 5 giây. `:00` thêm số 0 ở trước cho đủ hai chữ số.
--- Dòng nào gắn đúng việc cho nút?
- `nut.onClick.AddListener(SuaWall());`
+ `nut.onClick.AddListener(SuaWall);`
VISAO: Có ngoặc thì `SuaWall` chạy ngay lúc gắn, rồi đưa kết quả (không có gì) cho nút. Rider sẽ báo lỗi.
--- Đoạn code này in ra gì?
```csharp
Action a = () => Console.WriteLine("Ban");
Console.WriteLine("Nap");
a();
```
- `Ban / Nap`
+ `Nap / Ban`
- `Nap`
VISAO: Dòng đầu chỉ **cất** việc vào `a`, chưa chạy. Tới `a()` thì mới in `Ban`.

=== LAM Bảng kết toán cuối đêm
Viết `void KetToan(int dem, int soGiay, Action tiepTuc)`: in tiêu đề, thời gian dạng phút và giây, phần thưởng tối thiểu, rồi gọi `tiepTuc`. Gọi với đêm 3, 90 giây:
```text
Het dem 3
Thoi gian 1:30
Thuong 12 vien 9mm, 3 go
Sang ngay 4
```
GOIY: Khi gọi, đưa vào một lambda: `() => Console.WriteLine("Sang ngay 4")`.
GOIY: Dòng cuối của phương thức là `tiepTuc();`.
GIAI:
```csharp
KetToan(3, 90, () => Console.WriteLine("Sang ngay 4"));

void KetToan(int dem, int soGiay, Action tiepTuc)
{
    Console.WriteLine($"Het dem {dem}");
    Console.WriteLine($"Thoi gian {soGiay / 60}:{soGiay % 60:00}");
    Console.WriteLine("Thuong 12 vien 9mm, 3 go");
    tiepTuc();
}
```
```text
Het dem 3
Thoi gian 1:30
Thuong 12 vien 9mm, 3 go
Sang ngay 4
```
Màn hình kết toán không cần biết sau nó là gì. Nó chỉ gọi việc được giao, nên dùng lại được cho cả màn Game Over.
