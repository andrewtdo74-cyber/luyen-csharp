PHUT: 12
TOINAY: Save game là ghi object thành chữ rồi cất vào file. Bạn ôn đọc ghi file và `try / catch`, vì file là thứ có thể mất, hỏng hoặc chưa từng tồn tại.

=== Y Ghi file và đọc lại
```csharp
string duongDan = "save_thu.txt";

File.WriteAllText(duongDan, "dem=3");
Console.WriteLine(File.Exists(duongDan));
Console.WriteLine(File.ReadAllText(duongDan));

File.Delete(duongDan);
Console.WriteLine(File.Exists(duongDan));
```
```text
True
dem=3
False
```

- `WriteAllText` tạo file mới, hoặc **ghi đè toàn bộ** nếu file đã có.
- `ReadAllText` đọc cả file thành một chuỗi. File không có thì báo `FileNotFoundException`.

Trong Unity, đừng tự đặt đường dẫn. Dùng `Application.persistentDataPath`, thư mục mà hệ điều hành dành riêng cho game của bạn.

=== Y try / catch: lỗi xảy ra mà game không sập
Người chơi có thể mở file save ra sửa bậy. Đọc file hỏng không được làm game dừng:

```csharp
Console.WriteLine(DocDem("3"));
Console.WriteLine(DocDem("ba"));

int DocDem(string chu)
{
    try
    {
        return int.Parse(chu);
    }
    catch (FormatException)
    {
        Console.WriteLine("Save hong, choi lai tu dem 1");
        return 1;
    }
}
```
```text
3
Save hong, choi lai tu dem 1
1
```

Khối `try` chạy bình thường. Có lỗi thì nhảy ngay sang `catch`, phần còn lại của `try` bị bỏ qua.

:::warn Đừng để catch trống
`catch { }` nuốt mất lỗi. Game chạy sai mà bạn không có dấu vết nào để tìm. Ít nhất hãy in lỗi ra Console.
:::

=== Y Cả vòng save và load trong Unity
```csharp
using System.IO;
using UnityEngine;

[System.Serializable]
public class DuLieuSave
{
    public int dem = 1;
    public int mau = 100;
}

public class QuanLySave : MonoBehaviour
{
    private string DuongDan()
    {
        return Path.Combine(Application.persistentDataPath, "save.json");
    }

    public void Luu(DuLieuSave d)
    {
        File.WriteAllText(DuongDan(), JsonUtility.ToJson(d));
    }

    public DuLieuSave Doc()
    {
        if (!File.Exists(DuongDan()))
        {
            return new DuLieuSave();
        }

        return JsonUtility.FromJson<DuLieuSave>(File.ReadAllText(DuongDan()));
    }
}
```

Lần chơi đầu tiên chưa có file, nên `Doc()` trả về một save mới với giá trị ban đầu.

=== HOI
--- Đoạn code này in ra gì?
```csharp
File.WriteAllText("a_thu.txt", "1");
File.WriteAllText("a_thu.txt", "2");
Console.WriteLine(File.ReadAllText("a_thu.txt"));
File.Delete("a_thu.txt");
```
- `12`
+ `2`
- `1`
VISAO: `WriteAllText` ghi đè chứ không ghi nối. Muốn nối thêm thì dùng `File.AppendAllText`.
--- Đoạn code này in ra gì?
```csharp
try
{
    Console.WriteLine("A");
    int x = int.Parse("abc");
    Console.WriteLine("B");
}
catch (FormatException)
{
    Console.WriteLine("C");
}
```
- `A / B / C`
+ `A / C`
- `C`
VISAO: `A` in xong thì dòng tiếp theo gặp lỗi, nhảy thẳng sang `catch`, nên `B` không bao giờ chạy.
--- Người chơi mở game lần đầu, chưa có file save. Nên làm gì?
+ Kiểm tra `File.Exists`, không có thì tạo save mới
- Để game báo lỗi rồi tắt
- Bắt người chơi tự tạo file
VISAO: Chưa có file là chuyện **bình thường**, không phải sự cố. Hỏi trước bằng `if` rõ ràng hơn là chờ lỗi rồi `catch`.

=== LAM Lưu và đọc tiến độ
Viết `void Luu(int dem, int mau)` ghi vào `save_bt.txt` theo dạng `3;80`, và `void Doc()` đọc lại, tách ra rồi in. Chưa có file thì in câu báo. Gọi `Doc()`, `Luu(3, 80)`, `Doc()`, cuối cùng xóa file:
```text
Chua co save
Dem 3, mau 80
```
GOIY: Tách chuỗi bằng dấu chấm phẩy: `string[] p = chu.Split(';');`, rồi `p[0]` là đêm, `p[1]` là máu.
GOIY: Đầu `Doc()`: nếu `!File.Exists(...)` thì in và `return`.
GIAI:
```csharp
string duongDan = "save_bt.txt";

Doc();
Luu(3, 80);
Doc();
File.Delete(duongDan);

void Luu(int dem, int mau)
{
    File.WriteAllText(duongDan, $"{dem};{mau}");
}

void Doc()
{
    if (!File.Exists(duongDan))
    {
        Console.WriteLine("Chua co save");
        return;
    }

    string[] p = File.ReadAllText(duongDan).Split(';');
    Console.WriteLine($"Dem {p[0]}, mau {p[1]}");
}
```
```text
Chua co save
Dem 3, mau 80
```
Save thật có hàng chục mục, nên JSON tiện hơn nhiều so với tự tách bằng dấu chấm phẩy. Việc **Tự lưu mỗi sáng** dùng cùng khung, chỉ thay phần ghi bằng `JsonUtility`.
