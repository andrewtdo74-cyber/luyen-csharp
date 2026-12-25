PHUT: 12
TOINAY: Buổi toán học dùng nhiều phép tính nhỏ ghép lại: khoảng cách, hướng, phần dư. Bạn ôn các phép đó bằng con số của game.

=== Y Thứ tự tính và phần dư
C# tính nhân, chia trước, cộng, trừ sau, giống toán ở trường. Muốn tính phần nào trước thì đặt ngoặc.

Phép `%` cho **phần dư** của phép chia. Trong game nó dùng để biết "tới lượt chưa":

```csharp
for (int phat = 1; phat <= 6; phat++)
{
    if (phat % 3 == 0)
    {
        Console.WriteLine($"Phat {phat}: ha mot Walker");
    }
}
Console.WriteLine(2 + 3 * 4);
Console.WriteLine((2 + 3) * 4);
```
```text
Phat 3: ha mot Walker
Phat 6: ha mot Walker
14
20
```

`phat % 3 == 0` đọc là "chia cho 3 không dư", tức cứ mỗi 3 phát thì đúng một lần.

=== Y Khoảng cách và hướng trên một đường thẳng
Game của bạn đi theo trục X, nên khoảng cách chỉ là phép trừ. Vấn đề là kết quả có thể âm:

```csharp
int xPlayer = 5;
int xZombie = -2;

int hieu = xPlayer - xZombie;
Console.WriteLine(Math.Abs(xZombie - xPlayer));
Console.WriteLine(Math.Sign(hieu));
Console.WriteLine(Math.Sign(-hieu));
```
```text
7
1
-1
```

- `Math.Abs` bỏ dấu trừ. Khoảng cách luôn là số dương.
- `Math.Sign` chỉ giữ lại **hướng**: `1` là bên phải, `-1` là bên trái, `0` là trùng chỗ.
- Muốn biết đi từ zombie tới player theo hướng nào thì lấy **đích trừ điểm bắt đầu**.

=== Y Khoảng cách khi có cả X và Y
Khi hai vật lệch cả ngang lẫn dọc, dùng định lý Pythagoras. Lệch ngang 3, lệch dọc 4 thì cách nhau 5:

```csharp
int dx = 3;
int dy = 4;
double kc = Math.Sqrt(dx * dx + dy * dy);
Console.WriteLine(kc);
```
```text
5
```

`Math.Sqrt` là căn bậc hai. Trong Unity bạn không cần tự viết, vì đã có sẵn:

| Việc cần làm | Console C# | Trong Unity |
|---|---|---|
| Bỏ dấu trừ | `Math.Abs(a)` | `Mathf.Abs(a)` |
| Lấy hướng | `Math.Sign(a)` | `Mathf.Sign(a)` |
| Khoảng cách hai điểm | tự tính bằng `Math.Sqrt` | `Vector2.Distance(a, b)` |
| Lấy số nhỏ hơn, lớn hơn | `Math.Min`, `Math.Max` | `Mathf.Min`, `Mathf.Max` |

:::warn Một điểm khác nhau nhỏ
`Math.Sign(0)` bằng `0`, còn `Mathf.Sign(0f)` bằng `1`. Vật đứng trùng chỗ mà vẫn bị tính là "bên phải" thì đây là lý do.
:::

=== HOI
--- Đoạn code này in ra gì?
```csharp
Console.WriteLine(14 % 4);
```
- `3`
+ `2`
- `3.5`
VISAO: 14 chia 4 được 3, dư **2**. Phép `%` chỉ lấy phần dư.
--- Zombie ở `x = 9`, player ở `x = 4`. Tính nào cho ra hướng để zombie đi **về phía** player?
- `Math.Sign(9 - 4)`
+ `Math.Sign(4 - 9)`
VISAO: Lấy đích trừ điểm bắt đầu: 4 - 9 = -5, dấu là -1, tức đi sang trái. Trừ ngược thì zombie sẽ bỏ chạy khỏi player.
--- Đoạn code này in ra gì?
```csharp
int mau = 10 - 2 * 3;
Console.WriteLine(Math.Max(mau, 0));
```
- `24`
+ `4`
- `0`
VISAO: Nhân trước: 2 * 3 = 6, rồi 10 - 6 = 4. `Math.Max(4, 0)` lấy số lớn hơn là 4.

=== LAM Zombie có nghe tiếng súng không?
Tiếng súng ở `x = 0` lan ra 10 unit về cả hai bên. Viết phương thức `NgheThay(int xZombie)` trả về `bool`. Thử với ba con ở -8, 3 và 15:
```text
True
True
False
```
GOIY: Con ở -8 cũng nghe thấy, nên phải bỏ dấu trừ trước khi so sánh.
GOIY: Một phép so sánh đã là `true` hoặc `false`, nên trả về thẳng được: `return ... <= 10;`.
GIAI:
```csharp
Console.WriteLine(NgheThay(-8));
Console.WriteLine(NgheThay(3));
Console.WriteLine(NgheThay(15));

bool NgheThay(int xZombie)
{
    return Math.Abs(xZombie - 0) <= 10;
}
```
```text
True
True
False
```
Đổi số `0` thành vị trí thật của player là bạn có phần lõi của việc **Tiếng súng kéo zombie tới**. Bán kính 10 ở đây là số để tập, trong GDD chưa chốt.
