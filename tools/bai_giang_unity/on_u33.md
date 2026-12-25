PHUT: 10
TOINAY: Review code buổi đầu. Trước khi đưa code cho người khác xem, bạn tự sửa ba thứ dễ thấy nhất: tên biến, con số không rõ nghĩa, và đoạn bị chép lại.

=== Y Tên phải trả lời được "cái này là gì"
Hai đoạn dưới đây chạy giống hệt nhau:

```csharp
int a = 60;
int b = 20;
int c = a / b;
Console.WriteLine(c);

int mauWalker = 60;
int satThuongPistol = 20;
int soPhatDeHa = mauWalker / satThuongPistol;
Console.WriteLine(soPhatDeHa);
```
```text
3
3
```

Đoạn sau đọc là hiểu, không cần ghi chú. Vài thói quen tốt:
- Biến `bool` đặt tên như một câu khẳng định: `conSong`, `dangNapDan`, `daLuu`.
- Phương thức bắt đầu bằng **động từ**: `TruMau`, `TimGanNhat`, `VeLai`.
- Tên dài một chút không sao. Tên phải đoán mới hiểu thì có sao.

=== Y Con số bí ẩn thì đặt tên cho nó
```csharp
const int AP_MOI_NGAY = 12;
const int AP_XAY_WALL = 2;

int ap = AP_MOI_NGAY;
ap -= AP_XAY_WALL;
Console.WriteLine(ap);
```
```text
10
```

Nếu viết `int ap = 12; ap -= 2;`, một tháng sau bạn sẽ không nhớ số 2 là gì. Khi cần đổi chi phí xây, bạn cũng chỉ sửa một chỗ. Trong Unity, những số muốn chỉnh khi chơi thử thì để `public`, hoặc cho vào ScriptableObject.

=== Y Đoạn chép lại thì gom thành phương thức
```csharp
int mauPlayer = 100;
int mauWall = 200;

mauPlayer = TruMau(mauPlayer, 130);
mauWall = TruMau(mauWall, 20);

Console.WriteLine($"{mauPlayer} {mauWall}");

int TruMau(int mau, int luong)
{
    return Math.Max(mau - luong, 0);
}
```
```text
0 180
```

Khi chép tay, bạn sẽ quên chặn số âm ở một trong hai nơi. Gom lại thì sửa một lần, đúng mọi nơi.

:::note Mẹo tự review
Đọc to code của mình như đang giải thích cho người khác. Chỗ nào phải dừng lại nói thêm "à, cái này là..." thì chỗ đó cần đổi tên hoặc tách ra.
:::

=== HOI
--- Tên nào tốt nhất cho biến cho biết player có đang nạp đạn không?
- `flag`
- `nap`
+ `dangNapDan`
VISAO: `if (dangNapDan)` đọc như một câu nói. `flag` không cho biết gì cả.
--- Số nào **không** cần đặt tên riêng?
- 1.2 trong `conCho = 1.2f;`
+ 0 trong `if (mau <= 0)`
- 14 trong `x = 14;`
VISAO: "Máu nhỏ hơn hoặc bằng 0" ai cũng hiểu. Còn 1.2 (giây nạp đạn) và 14 (khoảng cách spawn) thì phải đoán.
--- Hai phương thức `WalkerDanhWall()` và `TankDanhWall()` chỉ khác con số 5 và 20. Nên làm gì?
- Giữ nguyên cho rõ ràng
+ Gộp thành `DanhWall(int satThuong)`
- Thêm ghi chú giải thích
VISAO: Chỗ khác nhau duy nhất là một con số, nên nó trở thành tham số.

=== LAM Dọn lại một đoạn code
Đoạn này chạy đúng nhưng khó đọc. Đổi tên biến, đặt tên cho các con số và gom phần bị lặp thành một phương thức, sao cho kết quả vẫn như cũ:
```csharp
int x = 36;
x = x - 12;
Console.WriteLine("Con " + x + " vien");
x = x - 12;
Console.WriteLine("Con " + x + " vien");
```
Kết quả:
```text
Con 24 vien
Con 12 vien
```
GOIY: `x` là đạn dự trữ, 12 là số viên của một băng.
GOIY: Phần bị lặp là "lấy một băng rồi in". Đặt tên cho nó bằng một động từ.
GIAI:
```csharp
const int DAN_MOI_BANG = 12;
int danDuTru = 36;

NapMotBang();
NapMotBang();

void NapMotBang()
{
    danDuTru -= DAN_MOI_BANG;
    Console.WriteLine($"Con {danDuTru} vien");
}
```
```text
Con 24 vien
Con 12 vien
```
Có nhiều cách đúng. Tiêu chuẩn là người chưa từng thấy code đọc xong biết ngay nó làm gì.
