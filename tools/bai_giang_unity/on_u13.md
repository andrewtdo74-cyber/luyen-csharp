PHUT: 12
TOINAY: JSON là cách ghi một object thành chữ để lưu lại. Bạn ôn class chỉ dùng để chứa dữ liệu, rồi xem dữ liệu đó đi ra thành JSON và quay lại thành object.

=== Y Class chỉ để chứa dữ liệu
Không phải class nào cũng có hành động. Class dưới đây chỉ là một cái khay đựng đồ trong kho base:

```csharp
Kho k = new Kho();
k.go = 5;
k.dan9mm = 36;
k.vuKhi.Add("Pistol");
k.vuKhi.Add("Dao");

Console.WriteLine($"{k.go} go, {k.dan9mm} vien, {k.vuKhi.Count} vu khi");

class Kho
{
    public int go;
    public int dan9mm;
    public List<string> vuKhi = new List<string>();
}
```
```text
5 go, 36 vien, 2 vu khi
```

Gom hết vào một class thì khi lưu game chỉ cần lưu **một** object, không phải nhớ từng biến rời.

=== Y JSON: object viết ra thành chữ
```csharp
using System.Text.Json;

Kho k = new Kho { Go = 5, Dinh = 2 };

string chu = JsonSerializer.Serialize(k);
Console.WriteLine(chu);

Kho docLai = JsonSerializer.Deserialize<Kho>(chu)!;
Console.WriteLine(docLai.Go + docLai.Dinh);

class Kho
{
    public int Go { get; set; }
    public int Dinh { get; set; }
}
```
```text
{"Go":5,"Dinh":2}
7
```

- Ngoặc nhọn bao một object. Bên trong là từng cặp `"tên":giá trị`, cách nhau bằng dấu phẩy.
- **Serialize** là object thành chữ, **Deserialize** là chữ thành object. Hai chiều ngược nhau.
- `<Kho>` cho biết chữ đó phải đọc thành loại object nào.
- `{ get; set; }` là property, một dạng biến có cửa vào, cửa ra. Bộ đọc JSON của .NET cần nó.

=== Y Bản có sẵn trong Unity: JsonUtility
```csharp
using UnityEngine;

[System.Serializable]
public class KhoDo
{
    public int go;
    public int dinh;
}

public class ThuJson : MonoBehaviour
{
    void Start()
    {
        KhoDo k = new KhoDo { go = 5, dinh = 2 };
        string chu = JsonUtility.ToJson(k);
        KhoDo docLai = JsonUtility.FromJson<KhoDo>(chu);
        Debug.Log($"{chu} / {docLai.go}");
    }
}
```

:::warn Hai chỗ khác với .NET
1. `JsonUtility` chỉ lưu **biến** `public int go;`, còn property `{ get; set; }` thì **bỏ qua**, không báo lỗi gì.
2. Class phải có dòng `[System.Serializable]` ở trên.

Ngoài ra nó không lưu được `Dictionary`.
:::

=== HOI
--- `{"mau":80,"dem":3}` là JSON của object nào?
- Một danh sách gồm 80 và 3
+ Một object có `mau` bằng 80 và `dem` bằng 3
- Một chuỗi tên là "mau"
VISAO: Ngoặc nhọn là object. Danh sách thì dùng ngoặc vuông, ví dụ `[80,3]`.
--- Đọc file save lên thành object thì dùng chiều nào?
- Serialize (trong Unity là `ToJson`)
+ Deserialize (trong Unity là `FromJson`)
VISAO: Đọc lên là từ chữ về object. `FromJson` nghĩa đen là "từ JSON".
--- Trong Unity, lưu bằng `JsonUtility` mà mục `go` không có trong JSON. Nguyên nhân dễ gặp nhất?
- `go` đang bằng 0
+ `go` khai báo là property `{ get; set; }`
- File save quá lớn
VISAO: Bằng 0 thì vẫn được ghi là `"go":0`. `JsonUtility` chỉ nhìn biến `public`, không nhìn property.

=== LAM Lưu rồi đọc lại kho đồ
Tạo class `Save` có `Dem` và `Mau`. Tạo một save ở đêm 3, máu 80, đổi thành JSON rồi in ra. Sau đó đọc ngược lại và in câu tóm tắt:
```text
{"Dem":3,"Mau":80}
Tiep tuc dem 3 voi 80 mau
```
GOIY: Dòng đầu file là `using System.Text.Json;`.
GOIY: Dùng `{ get; set; }` vì đây là bản .NET, chưa phải Unity.
GIAI:
```csharp
using System.Text.Json;

Save s = new Save { Dem = 3, Mau = 80 };
string chu = JsonSerializer.Serialize(s);
Console.WriteLine(chu);

Save doc = JsonSerializer.Deserialize<Save>(chu)!;
Console.WriteLine($"Tiep tuc dem {doc.Dem} voi {doc.Mau} mau");

class Save
{
    public int Dem { get; set; }
    public int Mau { get; set; }
}
```
```text
{"Dem":3,"Mau":80}
Tiep tuc dem 3 voi 80 mau
```
Dấu `!` cuối dòng Deserialize nói với Rider rằng bạn chắc kết quả không phải `null`, để nó khỏi gạch vàng.
