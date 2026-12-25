PHUT: 10
TOINAY: Review code buổi hai, tập trung vào **lỗi ẩn**: code chạy được khi thử bình thường nhưng hỏng trong trường hợp hiếm. Bạn ôn cách tìm chúng bằng ba câu hỏi.

=== Y Câu hỏi 1: nếu nó trống thì sao?
Danh sách rỗng, object `null`, chuỗi không có chữ nào. Đây là nguồn lỗi nhiều nhất:

```csharp
Console.WriteLine(TrungBinh(new List<int> { 60, 40 }));
Console.WriteLine(TrungBinh(new List<int>()));

int TrungBinh(List<int> ds)
{
    if (ds.Count == 0)
    {
        return 0;
    }

    int tong = 0;

    foreach (int x in ds)
    {
        tong += x;
    }

    return tong / ds.Count;
}
```
```text
50
0
```

Bỏ khối `if` ở đầu thì lần gọi thứ hai chia cho 0 và chương trình dừng với `DivideByZeroException`.

=== Y Câu hỏi 2: ở hai đầu mút thì sao?
Kiểm tra giá trị nhỏ nhất, lớn nhất, và ngay sát ranh giới. Luật là "đủ 2 AP thì xây được":

```csharp
foreach (int ap in new int[] { 1, 2, 3 })
{
    bool sai = ap > 2;
    bool dung = ap >= 2;
    Console.WriteLine($"{ap}: {sai} {dung}");
}
```
```text
1: False False
2: False True
3: True True
```

Thử với 1 và 3 thì hai cách viết giống hệt nhau. Chỉ số **2** mới lộ ra lỗi. Vì vậy hãy luôn thử đúng con số nằm ở ranh giới.

=== Y Câu hỏi 3: nếu xảy ra hai lần thì sao?
Bấm nút hai lần thật nhanh, hai viên đạn trúng cùng lúc, event báo hai lần. Một biến `bool` chặn lại là đủ:

```csharp
int thuong = 0;
bool daNhan = false;

NhanThuong();
NhanThuong();
Console.WriteLine(thuong);

void NhanThuong()
{
    if (daNhan)
    {
        return;
    }

    daNhan = true;
    thuong += 12;
}
```
```text
12
```

:::key Cách ghi lại lỗi để người khác giúp được
Viết đủ ba ý: **làm gì** thì gặp, **mong đợi** ra sao, **thực tế** ra sao. "Bắn không được" thì không ai giúp nổi. "Bấm R khi băng còn đầy thì súng không bắn được nữa" thì sửa được ngay.
:::

=== HOI
--- Đoạn code này in ra gì?
```csharp
int[] a = { 5, 6, 7 };
int tong = 0;
for (int i = 1; i < a.Length; i++)
{
    tong += a[i];
}
Console.WriteLine(tong);
```
- `18`
+ `13`
- `11`
VISAO: `i` bắt đầu từ 1 nên bỏ sót số 5. Không có thông báo lỗi nào, chỉ có kết quả sai, nên loại lỗi này khó thấy.
--- Luật: từ 3 zombie **trở xuống** thì chúng lao vào player. Nên thử với những số nào?
- 1 và 10
+ 2, 3 và 4
- 3
VISAO: Ranh giới nằm ở 3, nên thử ngay trên, đúng nó và ngay dưới. Nếu viết nhầm `< 3`, chỉ có số 3 mới lộ ra.
--- `player.vuKhi.Ban()` báo `NullReferenceException`. Thứ gì có thể đang trống?
- Chỉ `player`
+ `player` hoặc `vuKhi`
- `Ban()`
VISAO: Bất cứ thứ gì đứng trước một dấu chấm đều có thể là `null`. Player chưa cầm vũ khí nào là trường hợp dễ quên.

=== LAM Tìm lỗi ẩn
Phương thức này tìm zombie ít máu nhất. Nó đúng với `{ 60, 35, 400 }` nhưng hỏng với danh sách rỗng. Sửa để danh sách rỗng trả về -1:
```csharp
Console.WriteLine(ItMauNhat(new List<int> { 60, 35, 400 }));

int ItMauNhat(List<int> ds)
{
    int kq = ds[0];

    foreach (int m in ds)
    {
        if (m < kq) kq = m;
    }

    return kq;
}
```
Kết quả khi gọi thêm với danh sách rỗng:
```text
35
-1
```
GOIY: Dòng nào sẽ hỏng đầu tiên khi danh sách không có món nào?
GIAI:
```csharp
Console.WriteLine(ItMauNhat(new List<int> { 60, 35, 400 }));
Console.WriteLine(ItMauNhat(new List<int>()));

int ItMauNhat(List<int> ds)
{
    if (ds.Count == 0)
    {
        return -1;
    }

    int kq = ds[0];

    foreach (int m in ds)
    {
        if (m < kq) kq = m;
    }

    return kq;
}
```
```text
35
-1
```
`ds[0]` là dòng hỏng, vì danh sách rỗng không có vị trí 0. Trong game, chuyện này xảy ra đúng lúc bạn vừa hạ con zombie cuối cùng.
