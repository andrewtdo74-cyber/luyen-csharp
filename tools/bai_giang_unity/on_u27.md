PHUT: 12
TOINAY: Interface là lời cam kết "tôi làm được việc này". Nhờ nó, đạn bắn trúng zombie, wall hay thùng gỗ đều xử lý bằng cùng một dòng code.

=== Y Interface chỉ nói làm được gì, không nói làm thế nào
```csharp
INhanDon[] ds = { new Walker(), new ThungGo() };

foreach (INhanDon v in ds)
{
    v.NhanDon(20);
}

interface INhanDon
{
    void NhanDon(int luong);
}

class Walker : INhanDon
{
    private int mau = 60;

    public void NhanDon(int luong)
    {
        mau -= luong;
        Console.WriteLine($"Walker con {mau}");
    }
}

class ThungGo : INhanDon
{
    public void NhanDon(int luong)
    {
        Console.WriteLine("Thung vo");
    }
}
```
```text
Walker con 40
Thung vo
```

- Trong `interface` chỉ có **tên phương thức**, không có thân.
- Class viết `: INhanDon` thì **bắt buộc** phải có `NhanDon`. Thiếu là Rider báo lỗi.
- Theo thói quen, tên interface bắt đầu bằng chữ `I`.
- Vòng lặp không cần biết đó là Walker hay thùng gỗ.

=== Y Interface hay kế thừa?
| | Kế thừa (`: Zombie`) | Interface (`: INhanDon`) |
|---|---|---|
| Ý nghĩa | **là một loại** | **làm được việc** |
| Cho sẵn code | có | không |
| Số lượng | chỉ một class cha | bao nhiêu cũng được |
| Ví dụ | Tank là một loại Zombie | Wall và Tank đều nhận đòn được |

Wall không phải là một loại zombie, nên hai thứ này không có chung class cha. Nhưng cả hai đều nhận sát thương được, và đó là chỗ của interface. Trong Unity, script viết được cả hai cùng lúc: `public class Tank : MonoBehaviour, INhanDon`.

=== Y Hỏi xem một vật có làm được không
```csharp
object[] vat = { new Tuong(), "da" };

foreach (object v in vat)
{
    if (v is INhanDon d)
    {
        d.NhanDon(5);
    }
    else
    {
        Console.WriteLine("Khong pha duoc");
    }
}

interface INhanDon { void NhanDon(int luong); }

class Tuong : INhanDon
{
    public void NhanDon(int luong) { Console.WriteLine($"Tuong mat {luong}"); }
}
```
```text
Tuong mat 5
Khong pha duoc
```

`v is INhanDon d` hỏi "v có làm được không", đúng thì cất luôn vào `d` để dùng. Trong Unity, câu tương ứng là `if (other.TryGetComponent(out INhanDon d))`.

=== HOI
--- Class ghi `: INhanDon` nhưng quên viết `NhanDon`. Chuyện gì xảy ra?
- Chạy bình thường, gọi thì không làm gì
+ Không biên dịch được
- Báo lỗi lúc chạy
VISAO: Rider báo `does not implement interface member`. Nhờ vậy bạn biết ngay, không phải chờ tới lúc chơi.
--- Đoạn code này in ra gì?
```csharp
IDung a = new Cua();
a.Dung();
interface IDung { void Dung(); }
class Cua : IDung
{
    public void Dung() { Console.WriteLine("Mo cua"); }
}
```
+ `Mo cua`
- Không in gì
VISAO: Biến kiểu interface giữ một vật thật là `Cua`. Gọi `Dung()` thì chạy bản của `Cua`.
--- Bấm E để mở cửa, lục thùng, cứu survivor. Thiết kế nào hợp lý nhất?
- Một chuỗi `if` kiểm tra từng loại vật
+ Interface `ITuongTac` có phương thức `TuongTac()`
- Cho mọi vật kế thừa class `Cua`
VISAO: Ba vật khác hẳn nhau nhưng cùng "tương tác được". Player chỉ cần gọi `TuongTac()`, thêm loại vật mới không phải sửa player.

=== LAM Hai loại trap, một cách kích hoạt
Viết `interface ITrap { void KichHoat(string zombie); }`. `Spike` in câu gây sát thương, `BearTrap` in câu giữ chân 3 giây. Cho cả hai vào một `List<ITrap>` rồi kích hoạt với `"Walker"`:
```text
Walker mat mau vi Spike
Walker bi giu chan 3 giay
```
GOIY: Khai báo danh sách: `List<ITrap> ds = new List<ITrap> { new Spike(), new BearTrap() };`.
GOIY: Phương thức cài đặt interface phải là `public`.
GIAI:
```csharp
List<ITrap> ds = new List<ITrap> { new Spike(), new BearTrap() };

foreach (ITrap t in ds)
{
    t.KichHoat("Walker");
}

interface ITrap
{
    void KichHoat(string zombie);
}

class Spike : ITrap
{
    public void KichHoat(string zombie)
    {
        Console.WriteLine($"{zombie} mat mau vi Spike");
    }
}

class BearTrap : ITrap
{
    public void KichHoat(string zombie)
    {
        Console.WriteLine($"{zombie} bi giu chan 3 giay");
    }
}
```
```text
Walker mat mau vi Spike
Walker bi giu chan 3 giay
```
Fire trap ở Town 2 chỉ cần thêm một class nữa. Vòng lặp ở trên không phải sửa.
