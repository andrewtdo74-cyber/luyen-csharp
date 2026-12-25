PHUT: 10
TOINAY: Bảng va chạm giữa các layer là một bảng chỉ có hai câu trả lời: chạm hoặc không. Bạn ôn kiểu `bool`, cách ghép điều kiện, và mảng hai chiều.

=== Y Ghép điều kiện bằng &&, || và !
Kiểu `bool` chỉ có `true` hoặc `false`. Ba dấu dưới đây ghép nhiều câu hỏi thành một:

| Viết | Đọc là | Đúng khi |
|---|---|---|
| `a && b` | a **và** b | cả hai đều đúng |
| `a \|\| b` | a **hoặc** b | ít nhất một cái đúng |
| `!a` | **không** a | a sai |

```csharp
bool conDan = true;
bool dangNap = true;
bool conSong = true;

bool duocBan = conDan && conSong && !dangNap;
Console.WriteLine(duocBan);

dangNap = false;
duocBan = conDan && conSong && !dangNap;
Console.WriteLine(duocBan);
```
```text
False
True
```

:::warn Phải tính lại
`duocBan` không tự đổi khi `dangNap` đổi. Nó chỉ giữ kết quả của lần tính gần nhất, nên trong game bạn tính lại nó ở mỗi `Update`.
:::

=== Y Bảng va chạm là mảng hai chiều
Mảng hai chiều là một bảng có hàng và cột. Bảng dưới đây trả lời "vật ở hàng có chạm vật ở cột không", với thứ tự 0 là Dan, 1 là Wall, 2 là Zombie:

```csharp
bool[,] cham =
{
    { false, false, true },
    { false, false, true },
    { true,  true,  false },
};

int dan = 0, wall = 1, zombie = 2;

Console.WriteLine(cham[dan, wall]);
Console.WriteLine(cham[dan, zombie]);
Console.WriteLine(cham[zombie, wall]);
```
```text
False
True
True
```

Đọc từng dòng: đạn bay xuyên wall của mình, đạn trúng zombie, zombie bị wall chặn. Đó đúng là luật trong GDD của bạn. Trong Unity, bảng này nằm ở **Edit > Project Settings > Physics 2D**, tab **Layer Collision Matrix**, bạn chỉ cần bỏ dấu tích.

=== Y Vận tốc: để Unity di chuyển vật
Khi vật có Rigidbody, bạn không tự cộng vị trí nữa mà đặt **vận tốc**, rồi Unity di chuyển và xử lý va chạm. Chương trình nhỏ này bắt chước việc đó, mỗi vòng lặp là một giây:

```csharp
int x = 0;
int vanToc = 5;

for (int giay = 1; giay <= 3; giay++)
{
    x += vanToc;

    if (x >= 10)
    {
        x = 10;
        vanToc = 0;
    }

    Console.WriteLine(x);
}
```
```text
5
10
10
```

Chạm wall ở `x = 10` thì vận tốc về 0 và vật đứng yên, dù vòng lặp vẫn chạy.

=== HOI
--- Đoạn code này in ra gì?
```csharp
bool coGo = true;
bool coDinh = false;
Console.WriteLine(coGo && coDinh);
Console.WriteLine(coGo || coDinh);
```
- `True / True`
+ `False / True`
- `False / False`
VISAO: `&&` cần cả hai đúng nên ra `False`. `||` chỉ cần một cái đúng nên ra `True`.
--- Player chỉ được xây khi là ban ngày **và** còn ít nhất 2 AP. Điều kiện nào đúng?
- `banNgay || ap >= 2`
+ `banNgay && ap >= 2`
- `banNgay && ap > 2`
VISAO: "Và" là `&&`. Viết `ap > 2` thì bỏ mất trường hợp còn đúng 2 AP.
--- Vì sao đạn cần layer riêng, tách với layer của player?
+ Để tắt va chạm giữa đạn và wall mà player vẫn bị wall chặn nếu muốn
- Để đạn bay nhanh hơn
- Vì mỗi vật bắt buộc phải có một layer khác nhau
VISAO: Layer là một nhóm. Bảng va chạm bật tắt theo **cặp nhóm**, nên hai vật cần luật khác nhau thì phải nằm ở hai nhóm.

=== LAM Có được xây wall không?
Viết phương thức `DuocXay(int ap, int go, int dinh)` trả về `bool`. Xây wall gỗ cần 2 AP, 5 gỗ và 2 đinh. In kết quả của ba trường hợp `(2, 5, 2)`, `(1, 9, 9)`, `(12, 5, 1)`:
```text
True
False
False
```
GOIY: Ba điều kiện phải cùng đúng, nối bằng `&&`.
GOIY: "Ít nhất 2" viết là `>= 2`.
GIAI:
```csharp
Console.WriteLine(DuocXay(2, 5, 2));
Console.WriteLine(DuocXay(1, 9, 9));
Console.WriteLine(DuocXay(12, 5, 1));

bool DuocXay(int ap, int go, int dinh)
{
    return ap >= 2 && go >= 5 && dinh >= 2;
}
```
```text
True
False
False
```
Không cần viết `if (...) return true; else return false;`. Biểu thức điều kiện đã là `true` hoặc `false` rồi.
