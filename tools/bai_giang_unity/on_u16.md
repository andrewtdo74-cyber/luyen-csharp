PHUT: 10
TOINAY: Âm thanh trong game là một danh sách file và câu hỏi "lúc này phát file nào". Bạn ôn mảng, cách chọn ngẫu nhiên trong mảng, và phương thức nhận tham số.

=== Y Mảng: một dãy có số thứ tự
Một tiếng súng lặp đi lặp lại nghe rất chán, nên người ta thu vài bản rồi phát ngẫu nhiên. Vài bản đó nằm trong một mảng:

```csharp
string[] tiengSung = { "ban_1", "ban_2", "ban_3" };

Console.WriteLine(tiengSung[0]);
Console.WriteLine(tiengSung.Length);
Console.WriteLine(tiengSung[tiengSung.Length - 1]);
```
```text
ban_1
3
ban_3
```

Mảng giống `List` nhưng **độ dài cố định** từ lúc tạo. Mảng dùng `Length`, còn `List` dùng `Count`.

=== Y Chọn ngẫu nhiên, và tránh lặp lại
```csharp
string[] tieng = { "a", "b", "c" };
Random r = new Random();
int truoc = 0;

for (int lan = 0; lan < 5; lan++)
{
    int chon = r.Next(tieng.Length);

    if (chon == truoc)
    {
        chon = (chon + 1) % tieng.Length;
    }

    Console.WriteLine(chon != truoc);
    truoc = chon;
}
```
```text
True
True
True
True
True
```

- `r.Next(tieng.Length)` cho số từ 0 tới `Length - 1`, luôn là vị trí hợp lệ.
- `(chon + 1) % tieng.Length` là mẹo **đi vòng**: tới cuối mảng thì quay về 0.

=== Y Một phương thức phát âm thanh cho mọi nơi
Trong Unity, `AudioSource` là cái loa, còn `AudioClip` là file âm thanh. Viết một phương thức chung thì chỗ kiểm tra lỗi cũng chỉ viết một lần:

```csharp
using UnityEngine;

public class LoaGame : MonoBehaviour
{
    public AudioSource loa;
    public AudioClip[] tiengSung;

    public void PhatTiengSung()
    {
        if (tiengSung.Length == 0)
        {
            return;
        }

        int chon = Random.Range(0, tiengSung.Length);
        loa.PlayOneShot(tiengSung[chon]);
    }
}
```

`PlayOneShot` phát chồng lên tiếng đang kêu, hợp với tiếng súng. `Play` thì cắt tiếng cũ, hợp với nhạc nền.

=== HOI
--- Đoạn code này in ra gì?
```csharp
int[] a = { 4, 8, 15 };
int vt = 2;
vt = (vt + 1) % a.Length;
Console.WriteLine(a[vt]);
```
- `15`
+ `4`
- Báo lỗi vượt quá mảng
VISAO: (2 + 1) % 3 = 0, nên quay về phần tử đầu là 4. Không có `% a.Length` thì `a[3]` sẽ báo lỗi.
--- Mảng có 5 file âm thanh. Vị trí nào **không** hợp lệ?
- `0`
- `4`
+ `5`
VISAO: 5 phần tử thì vị trí chạy từ 0 tới 4. Dùng 5 sẽ gặp `IndexOutOfRangeException`.
--- Vì sao kiểm tra `tiengSung.Length == 0` trước khi phát?
+ Quên kéo file vào Inspector thì mảng rỗng, lấy phần tử sẽ báo lỗi
- Để tiếng súng to hơn
- Vì Unity bắt buộc
VISAO: Kiểm tra rồi `return` thì game vẫn chạy, chỉ là không có tiếng.

=== LAM Đổi nhạc theo ngày và đêm
Viết phương thức `DoiNhac(string moi)`: chỉ đổi khi bài mới **khác** bài đang phát. Gọi lần lượt với `ngay`, `ngay`, `dem`:
```text
Phat ngay
Dang phat ngay roi
Phat dem
```
GOIY: Cần biến `string dangPhat = "";` nằm ngoài phương thức để nhớ bài hiện tại.
GOIY: Đổi xong nhớ gán `dangPhat = moi;`.
GIAI:
```csharp
string dangPhat = "";

DoiNhac("ngay");
DoiNhac("ngay");
DoiNhac("dem");

void DoiNhac(string moi)
{
    if (moi == dangPhat)
    {
        Console.WriteLine($"Dang phat {moi} roi");
        return;
    }

    dangPhat = moi;
    Console.WriteLine($"Phat {moi}");
}
```
```text
Phat ngay
Dang phat ngay roi
Phat dem
```
Thiếu bước kiểm tra này, nhạc sẽ bị phát lại từ đầu mỗi khung hình và chỉ nghe thấy tiếng rè.
