PHUT: 10
TOINAY: Particle System tạo nhiều hạt nhỏ, mỗi hạt sống một lúc rồi mất. Bạn ôn cách thêm và xóa món trong danh sách lúc đang chạy, và phương thức có tham số mặc định.

=== Y Mỗi hạt có một tuổi thọ
Bên trong một hệ hạt là một danh sách. Mỗi khung hình, tuổi thọ của từng hạt giảm đi, hết thì bị xóa. Chương trình này bắt chước việc đó, mỗi vòng là một giây:

```csharp
List<int> hat = new List<int> { 1, 3, 2 };

for (int giay = 1; giay <= 3; giay++)
{
    for (int i = hat.Count - 1; i >= 0; i--)
    {
        hat[i]--;

        if (hat[i] <= 0)
        {
            hat.RemoveAt(i);
        }
    }

    Console.WriteLine($"Giay {giay}: con {hat.Count} hat");
}
```
```text
Giay 1: con 2 hat
Giay 2: con 1 hat
Giay 3: con 0 hat
```

:::key Xóa thì đi từ cuối về đầu
Xóa món ở vị trí `i` làm mọi món phía sau **dồn lên một chỗ**. Đi từ đầu tới cuối thì sẽ bỏ sót món vừa dồn lên. Đi ngược thì những món dồn lên đều đã được xét rồi.
:::

=== Y Không xóa trong foreach
```csharp
List<int> mau = new List<int> { 0, 60, 0 };

try
{
    foreach (int m in mau)
    {
        if (m == 0)
        {
            mau.Remove(m);
        }
    }
}
catch (InvalidOperationException)
{
    Console.WriteLine("Khong duoc sua danh sach dang duyet");
}

List<int> mau2 = new List<int> { 0, 60, 0 };
mau2.RemoveAll(m => m == 0);
Console.WriteLine(mau2.Count);
```
```text
Khong duoc sua danh sach dang duyet
1
```

`RemoveAll(m => m == 0)` đọc là "xóa mọi `m` mà `m` bằng 0". Đây là cách ngắn và an toàn nhất.

=== Y Tham số mặc định
Phần lớn vết máu giống nhau, chỉ vài chỗ cần khác. Tham số có giá trị sẵn thì khi gọi có thể bỏ qua:

```csharp
PhunMau();
PhunMau(30);
PhunMau(soHat: 50, mauSac: "xanh");

void PhunMau(int soHat = 10, string mauSac = "do")
{
    Console.WriteLine($"{soHat} hat mau {mauSac}");
}
```
```text
10 hat mau do
30 hat mau do
50 hat mau xanh
```

Trong Unity, `Destroy(vat, 2f)` cũng kiểu này: có thêm số giây thì vật bị xóa sau 2 giây, bỏ qua thì xóa ngay. Hiệu ứng nổ thường dùng cách này để không dồn lại trong scene.

=== HOI
--- Đoạn code này in ra gì?
```csharp
List<string> a = new List<string> { "x", "y", "z" };
a.RemoveAt(0);
Console.WriteLine(a[0]);
```
- `x`
+ `y`
- `z`
VISAO: Xóa món đầu thì mọi món dồn lên: `y` về vị trí 0, `z` về vị trí 1.
--- Muốn xóa mọi zombie có máu bằng 0 khỏi danh sách, cách nào **sai**?
- `ds.RemoveAll(z => z.mau <= 0);`
- Vòng `for` đi từ cuối về đầu rồi `RemoveAt(i)`
+ `foreach (var z in ds) { if (z.mau <= 0) ds.Remove(z); }`
VISAO: Đang duyệt bằng `foreach` mà sửa danh sách thì gặp `InvalidOperationException`.
--- Đoạn code này in ra gì?
```csharp
No(5);
void No(int luc, bool coKhoi = true)
{
    Console.WriteLine($"{luc} {coKhoi}");
}
```
+ `5 True`
- `5 False`
- `5`
VISAO: Không truyền `coKhoi` nên nó lấy giá trị mặc định là `true`. In ra thì thành `True` viết hoa.

=== LAM Dọn hiệu ứng đã xong
Có danh sách thời gian còn lại của các hiệu ứng: `{ 2, 1, 1, 3 }`. Viết phương thức `Giay()` giảm mỗi số đi 1, xóa những số về 0, rồi in danh sách còn lại. Gọi hai lần:
```text
Con: 1 2
Con: 1
```
GOIY: Bước 1 dùng vòng `for` giảm từng số: `ds[i]--;`.
GOIY: Bước 2 dùng `ds.RemoveAll(t => t <= 0);`. Tách hai bước ra thì không lo bỏ sót.
GIAI:
```csharp
List<int> ds = new List<int> { 2, 1, 1, 3 };

Giay();
Giay();

void Giay()
{
    for (int i = 0; i < ds.Count; i++)
    {
        ds[i]--;
    }

    ds.RemoveAll(t => t <= 0);
    Console.WriteLine($"Con: {string.Join(" ", ds)}");
}
```
```text
Con: 1 2
Con: 1
```
Hai số 1 nằm cạnh nhau là chỗ kiểm tra tốt: xóa xuôi từ đầu bằng `RemoveAt` sẽ bỏ sót một số.
