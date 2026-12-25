PHUT: 10
TOINAY: Tạo Font Asset là chọn xem font chứa những ký tự nào. Bạn ôn chuỗi, từng ký tự trong chuỗi, rồi viết một công cụ nhỏ lọc ra các ký tự game cần dùng.

=== Y Chuỗi là một dãy ký tự
```csharp
string s = "Đêm 3";

Console.WriteLine(s.Length);
Console.WriteLine(s[0] == 'Đ');
Console.WriteLine(s.ToUpper() == "ĐÊM 3");
Console.WriteLine(s.Contains("ê"));
```
```text
5
True
True
True
```

- Một ký tự viết trong **nháy đơn**: `'Đ'`. Một chuỗi viết trong **nháy kép**: `"Đêm"`.
- Dấu cách cũng là một ký tự, nên `"Đêm 3"` dài 5.
- `Đ` và `D` là hai ký tự khác nhau. Font chỉ có `D` thì `Đ` sẽ hiện thành ô vuông.

=== Y Đi qua từng ký tự
`foreach` dùng được với chuỗi, mỗi vòng cho một `char`:

```csharp
string s = "Wall 200/200";
int soChuSo = 0;

foreach (char c in s)
{
    if (char.IsDigit(c))
    {
        soChuSo++;
    }
}

Console.WriteLine(soChuSo);
```
```text
6
```

Một vài câu hỏi có sẵn cho ký tự: `char.IsDigit` (là chữ số), `char.IsLetter` (là chữ cái), `char.IsWhiteSpace` (là khoảng trắng).

=== Y HashSet: danh sách không có món trùng
Font chỉ cần mỗi ký tự **một lần**, dù nó xuất hiện trăm lần trong game. `HashSet` tự bỏ món trùng:

```csharp
HashSet<char> bo = new HashSet<char>();

foreach (char c in "banana")
{
    bo.Add(c);
}

Console.WriteLine(bo.Count);
```
```text
3
```

`banana` dài 6 nhưng chỉ có 3 ký tự khác nhau là b, a, n. `Add` một món đã có thì không có gì xảy ra, cũng không báo lỗi.

:::note Dùng vào Font Asset Creator
Trong cửa sổ **Window > TextMeshPro > Font Asset Creator**, mục **Character Set** có lựa chọn **Custom Characters**. Bạn dán chuỗi ký tự game cần dùng vào đó. Ít ký tự thì ảnh font nhỏ, chữ nét hơn.
:::

=== HOI
--- Đoạn code này in ra gì?
```csharp
string s = "a b";
Console.WriteLine(s.Length);
```
- `2`
+ `3`
VISAO: Dấu cách cũng được đếm là một ký tự.
--- Dòng nào viết đúng một ký tự?
- `char c = "A";`
+ `char c = 'A';`
- `char c = A;`
VISAO: Nháy kép tạo ra chuỗi, không cất vào `char` được. Không có nháy thì C# hiểu `A` là tên biến.
--- Trong game, chữ `Đêm` hiện thành `□êm`. Nguyên nhân?
- Gõ sai chính tả
+ Font Asset chưa có ký tự `Đ`
- Chữ quá to
VISAO: Ô vuông là cách TextMeshPro báo thiếu ký tự. Thêm `Đ` vào Font Asset, hoặc thêm một font dự phòng.

=== LAM Lọc ký tự cần đưa vào font
Cho hai câu trong game: `"Đêm 3"` và `"Đạn 30"`. Gom mọi ký tự khác nhau, bỏ khoảng trắng, rồi in số lượng và chuỗi ký tự theo thứ tự gặp:
```text
7 ky tu
Đêm3ạn0
```
GOIY: Dùng `HashSet<char> daCo` để biết ký tự đã gặp chưa, và một chuỗi `ketQua` để nối dần.
GOIY: `daCo.Add(c)` trả về `true` nếu là ký tự mới. Dùng luôn nó trong `if`.
GIAI:
```csharp
Console.OutputEncoding = System.Text.Encoding.UTF8;

string[] cau = { "Đêm 3", "Đạn 30" };
HashSet<char> daCo = new HashSet<char>();
string ketQua = "";

foreach (string s in cau)
{
    foreach (char c in s)
    {
        if (!char.IsWhiteSpace(c) && daCo.Add(c))
        {
            ketQua += c;
        }
    }
}

Console.WriteLine($"{ketQua.Length} ky tu");
Console.WriteLine(ketQua);
```
```text
7 ky tu
Đêm3ạn0
```
Dòng `OutputEncoding` giúp cửa sổ Console trên Windows hiện đúng dấu tiếng Việt. Thay hai câu mẫu bằng mọi câu chữ trong game là bạn có đúng chuỗi để dán vào Font Asset Creator.
