PHUT: 10
TOINAY: Layout tự xếp các ô thẳng hàng, ScrollView cho cuộn khi danh sách dài. Việc của code là tạo đủ số ô từ dữ liệu. Bạn ôn cách đi qua một `List` và biến mỗi món thành một dòng.

=== Y Dữ liệu một nơi, hiển thị một nơi
Túi đồ có bao nhiêu món thì giao diện có bấy nhiêu dòng. Đừng tạo tay từng dòng, hãy sinh ra từ danh sách:

```csharp
List<Mon> tui = new List<Mon>
{
    new Mon { ten = "Go", soLuong = 5 },
    new Mon { ten = "Dinh", soLuong = 2 },
    new Mon { ten = "Bang gac", soLuong = 1 },
};

foreach (Mon m in tui)
{
    Console.WriteLine($"{m.ten} x{m.soLuong}");
}

class Mon
{
    public string ten = "";
    public int soLuong;
}
```
```text
Go x5
Dinh x2
Bang gac x1
```

Trong Unity, thay `Console.WriteLine` bằng `Instantiate(oMau, noiDung)`: tạo một bản sao của ô mẫu và đặt nó vào khung có Layout Group. Layout lo phần xếp thẳng hàng.

=== Y Khi cần biết số thứ tự, dùng for
`foreach` không cho biết đang ở món thứ mấy. Cần số thứ tự thì dùng `for`:

```csharp
List<string> vuKhi = new List<string> { "Pistol", "Dao", "Riu" };

for (int i = 0; i < vuKhi.Count; i++)
{
    Console.WriteLine($"Phim {i + 1}: {vuKhi[i]}");
}
```
```text
Phim 1: Pistol
Phim 2: Dao
Phim 3: Riu
```

`i` chạy từ 0 vì vị trí trong danh sách bắt đầu từ 0. Người chơi thì đếm từ 1, nên khi hiển thị phải cộng 1.

=== Y Vẽ lại: xóa hết rồi tạo lại
Nhặt thêm đồ thì giao diện phải đổi theo. Cách đơn giản nhất là làm sạch rồi vẽ lại từ đầu:

```csharp
List<string> tui = new List<string> { "Go" };
List<string> manHinh = new List<string>();

VeLai();
tui.Add("Pin");
VeLai();

void VeLai()
{
    manHinh.Clear();

    foreach (string m in tui)
    {
        manHinh.Add($"[{m}]");
    }

    Console.WriteLine(string.Join(" ", manHinh));
}
```
```text
[Go]
[Go] [Pin]
```

Quên `Clear()` thì lần vẽ thứ hai sẽ ra `[Go] [Go] [Pin]`. Lỗi này rất hay gặp khi làm ScrollView. `string.Join(" ", ...)` nối cả danh sách thành một chuỗi, chen dấu cách ở giữa.

=== HOI
--- Đoạn code này in ra gì?
```csharp
List<string> ds = new List<string> { "A", "B", "C" };
for (int i = 1; i < ds.Count; i++)
{
    Console.WriteLine(ds[i]);
}
```
- `A / B / C`
+ `B / C`
- `A / B`
VISAO: `i` bắt đầu từ 1 nên bỏ qua món ở vị trí 0. Muốn đủ cả ba thì bắt đầu từ 0.
--- Mở túi đồ lần thứ hai thì mọi món hiện gấp đôi. Nguyên nhân dễ gặp nhất?
+ Không xóa các ô cũ trước khi tạo ô mới
- Dữ liệu túi đồ bị nhân đôi
- Layout Group bị lỗi
VISAO: Dữ liệu vẫn đúng, chỉ là phần hiển thị vẽ thêm lên phần cũ. Hãy làm sạch trước khi vẽ.
--- Muốn khóa nút khi thiếu AP, giá trị nào đưa vào `nut.interactable`?
- `ap`
+ `ap >= chiPhi`
- `"khoa"`
VISAO: `interactable` là `bool`: `true` là bấm được. Phép so sánh cho ra đúng kiểu đó.

=== LAM Danh sách hoạt động ban ngày
Có 2 AP. In danh sách ba hoạt động kèm chi phí, hoạt động nào thiếu AP thì ghi `(khoa)`:
```text
1. Nghi ngoi - 1 AP
2. Xay wall - 2 AP
3. Loot slot 2 - 3 AP (khoa)
```
GOIY: Dùng class `HoatDong` có `ten` và `ap`, cho vào một `List`.
GOIY: Tạo biến `string duoi = "";`, thiếu AP thì gán `duoi = " (khoa)";`, rồi nối vào cuối dòng in.
GIAI:
```csharp
int apCon = 2;

List<HoatDong> ds = new List<HoatDong>
{
    new HoatDong { ten = "Nghi ngoi", ap = 1 },
    new HoatDong { ten = "Xay wall", ap = 2 },
    new HoatDong { ten = "Loot slot 2", ap = 3 },
};

for (int i = 0; i < ds.Count; i++)
{
    string duoi = "";

    if (ds[i].ap > apCon)
    {
        duoi = " (khoa)";
    }

    Console.WriteLine($"{i + 1}. {ds[i].ten} - {ds[i].ap} AP{duoi}");
}

class HoatDong
{
    public string ten = "";
    public int ap;
}
```
```text
1. Nghi ngoi - 1 AP
2. Xay wall - 2 AP
3. Loot slot 2 - 3 AP (khoa)
```
Việc **Giao diện ban ngày** trong game của bạn là chính danh sách này, mỗi dòng thành một nút.
