PHUT: 10
TOINAY: Line Renderer nối nhiều điểm thành một đường. Bạn ôn mảng theo hướng đó: tạo mảng đủ chỗ, điền từng điểm bằng vòng lặp, và không bước ra ngoài mảng.

=== Y Tạo mảng trống rồi điền dần
```csharp
int[] x = new int[5];
Console.WriteLine(x[0]);

for (int i = 0; i < x.Length; i++)
{
    x[i] = i * 3;
}

Console.WriteLine(string.Join(" ", x));
```
```text
0
0 3 6 9 12
```

- `new int[5]` tạo 5 chỗ trống, tất cả bằng 0.
- Vị trí `i` nhận giá trị tính từ chính `i`. Đây là cách sinh ra các điểm **cách đều nhau**.

Line Renderer cũng cần hai bước giống vậy: báo trước có bao nhiêu điểm (`positionCount`), rồi đặt từng điểm (`SetPosition`).

=== Y Chia một đoạn thành nhiều phần bằng nhau
Từ nòng súng ở `x = 2` tới chỗ trúng ở `x = 10`, cần 5 điểm:

```csharp
int dau = 2;
int cuoi = 10;
int soDiem = 5;

for (int i = 0; i < soDiem; i++)
{
    int x = dau + (cuoi - dau) * i / (soDiem - 1);
    Console.WriteLine(x);
}
```
```text
2
4
6
8
10
```

5 điểm chỉ tạo ra **4 khoảng**, giống 5 cột hàng rào thì có 4 đoạn rào. Vì vậy phải chia cho `soDiem - 1`. Chia cho `soDiem` thì đường sẽ không tới được điểm cuối.

=== Y Trong Unity
```csharp
using UnityEngine;

public class VeDuong : MonoBehaviour
{
    public LineRenderer duong;
    public float thoiGianHien = 0.05f;

    private float conHien;

    public void Ve(Vector3 tu, Vector3 den)
    {
        duong.positionCount = 2;
        duong.SetPosition(0, tu);
        duong.SetPosition(1, den);
        duong.enabled = true;
        conHien = thoiGianHien;
    }

    void Update()
    {
        conHien -= Time.deltaTime;

        if (conHien <= 0f)
        {
            duong.enabled = false;
        }
    }
}
```

Đường thẳng chỉ cần 2 điểm. Biến `conHien` là đồng hồ đếm ngược bạn đã gặp ở phần ôn buổi 9.

=== HOI
--- Đoạn code này in ra gì?
```csharp
int[] a = new int[3];
a[1] = 7;
Console.WriteLine(string.Join(" ", a));
```
- `7 0 0`
+ `0 7 0`
- `7`
VISAO: Mảng có 3 chỗ, ban đầu đều bằng 0. Vị trí 1 là chỗ **thứ hai**.
--- `positionCount = 4` thì gọi `SetPosition` với những vị trí nào?
- 1, 2, 3, 4
+ 0, 1, 2, 3
- 0, 1, 2, 3, 4
VISAO: 4 điểm thì đánh số từ 0 tới 3, giống hệt mảng.
--- Vẽ một đường gấp khúc 10 điểm thì có bao nhiêu đoạn thẳng?
- 10
+ 9
- 11
VISAO: Mỗi đoạn nối hai điểm liền nhau, nên số đoạn luôn ít hơn số điểm một.

=== LAM Vị trí các đốm trên vệt đạn
Viết `int[] TaoDiem(int dau, int cuoi, int soDiem)` trả về mảng các điểm cách đều. In kết quả với `(0, 12, 4)` và `(3, 13, 6)`:
```text
0 4 8 12
3 5 7 9 11 13
```
GOIY: Tạo `int[] kq = new int[soDiem];`, điền bằng vòng `for`, cuối cùng `return kq;`.
GOIY: Nhân trước, chia sau: `(cuoi - dau) * i / (soDiem - 1)`.
GIAI:
```csharp
Console.WriteLine(string.Join(" ", TaoDiem(0, 12, 4)));
Console.WriteLine(string.Join(" ", TaoDiem(3, 13, 6)));

int[] TaoDiem(int dau, int cuoi, int soDiem)
{
    int[] kq = new int[soDiem];

    for (int i = 0; i < soDiem; i++)
    {
        kq[i] = dau + (cuoi - dau) * i / (soDiem - 1);
    }

    return kq;
}
```
```text
0 4 8 12
3 5 7 9 11 13
```
Với `soDiem = 1` thì phép chia cho 0 sẽ làm chương trình dừng. Game thật nên kiểm tra trước trường hợp này.
