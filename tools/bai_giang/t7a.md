--- THEORY t7a | Mảng một chiều và foreach
## Bạn sẽ học được gì
- Mảng (array) là gì và vì sao cần nó.
- Tạo mảng, đọc và sửa từng phần tử bằng **chỉ số** (index).
- Duyệt cả mảng bằng `for` và bằng `foreach`.
- Vài hàm có sẵn: `Length`, `Array.Sort`, `Array.Reverse`, `Array.IndexOf`, `string.Join`.

:::note Bạn cần biết trước
Biến (Level 2) và vòng lặp `for` (Level 6).
:::

## 1. Vì sao cần mảng?
Giả sử bạn cần lưu điểm của 30 học sinh. Tạo 30 biến `diem1`, `diem2`, … `diem30` thì vừa dài vừa không dùng vòng lặp được.

**Mảng** giống một **dãy tủ gửi đồ** ở siêu thị: một hàng nhiều ngăn **cùng loại**, mỗi ngăn có **số thứ tự**. Cả dãy tủ chỉ cần **một cái tên**.

:::fig Hình 1. Mảng nums: 4 ngăn, đánh số từ 0
{{tu}}
:::

- *array* (đọc "ơ-rây") = mảng, dãy.
- Mỗi ngăn gọi là một **phần tử** (element).
- Số thứ tự của ngăn gọi là **chỉ số** (index). Chỉ số **bắt đầu từ 0**, không phải 1.

## 2. Tạo mảng
Cách 1: biết sẵn giá trị thì liệt kê trong dấu ngoặc nhọn `{ }`:
```csharp
int[] nums = { 5, 8, 2, 9 };
```
Đọc là: "`nums` là một **mảng số nguyên** (`int[]`), gồm 5, 8, 2, 9". Cặp ngoặc vuông `[]` sau `int` chính là dấu hiệu "đây là mảng".

Cách 2: chưa biết giá trị, chỉ biết **số ngăn**, dùng `new`:
```csharp
string[] names = new string[3];   // 3 ngan, chua co gi
int[] diem = new int[30];         // 30 ngan, moi ngan la 0
```
Mảng tạo bằng `new` được điền sẵn **giá trị mặc định**: số là `0`, `bool` là `false`, `string` là `null` (rỗng, chưa có gì).

:::key Kích thước mảng là cố định
Tạo mảng 4 ngăn thì nó mãi là 4 ngăn. Muốn thêm ngăn phải tạo mảng mới. (Danh sách co giãn được là `List`, bạn học ở level sau.)
:::

Cách gõ: `[` và `]` là hai phím bên phải chữ **P**. `{` `}` là cùng phím đó nhưng giữ **Shift**.

## 3. Đọc và sửa một phần tử
Viết tên mảng, rồi chỉ số trong ngoặc vuông:
```csharp
int[] nums = { 5, 8, 2, 9 };
Console.WriteLine(nums[0]);   // 5  (ngan dau tien)
Console.WriteLine(nums[3]);   // 9  (ngan cuoi)
nums[2] = 7;                  // sua ngan so 2: 2 thanh 7
Console.WriteLine(nums[2]);   // 7
```
`nums[2]` dùng giống hệt một biến `int` bình thường: đọc được, gán được, cộng trừ được.

:::reveal Đoán trước: nums[1] + nums[3] bằng bao nhiêu? (nums = 5, 8, 7, 9)
`8 + 9 = 17`. Nhớ là `nums[1]` là ngăn **thứ hai** (số 8), vì đếm từ 0.
:::

## 4. Length: mảng có mấy ngăn?
```csharp
Console.WriteLine(nums.Length);   // 4
```
*length* = chiều dài. Chú ý `Length` **không có** dấu ngoặc `()` phía sau.

Mảng có `Length` ngăn thì chỉ số hợp lệ là từ **0** tới **`Length - 1`**. Mảng 4 ngăn có chỉ số 0, 1, 2, 3. **Không có** `nums[4]`.

## 5. Duyệt mảng bằng for
"Duyệt" nghĩa là đi qua lần lượt từng ngăn. Vòng `for` rất hợp, vì biến đếm `i` chạy đúng 0, 1, 2, 3:
```csharp
for (int i = 0; i < nums.Length; i++)
{
    Console.WriteLine($"nums[{i}] = {nums[i]}");
}
```
:::reveal Xem kết quả
```text
nums[0] = 5
nums[1] = 8
nums[2] = 7
nums[3] = 9
```
:::

:::fig Hình 2. Biến i đi qua từng ngăn, dừng khi i = Length
{{duyet}}
:::

Điều kiện là `i < nums.Length` (dấu **nhỏ hơn**), không phải `<=`. Khi `i` bằng 4 thì dừng, vì ngăn 4 không tồn tại.

## 6. foreach: duyệt gọn hơn
*for each* = "với mỗi". `foreach` lấy **lần lượt từng giá trị** trong mảng, bạn không cần lo chỉ số:
```csharp
foreach (int x in nums)
{
    Console.Write(x + " ");
}
// 5 8 7 9
```
Đọc là: "**với mỗi** số `x` **trong** `nums`, in `x`". Vòng 1 `x` là 5, vòng 2 `x` là 8…

Ví dụ tính tổng:
```csharp
int tong = 0;
foreach (int x in nums)
{
    tong += x;
}
Console.WriteLine(tong);   // 29
```

| Dùng `for` khi | Dùng `foreach` khi |
|---|---|
| cần biết **vị trí** `i` | chỉ cần **giá trị** |
| cần **sửa** phần tử | chỉ **đọc** |
| muốn đi ngược, nhảy cách | đi hết từ đầu tới cuối |

:::warn foreach chỉ để đọc
Trong `foreach`, bạn **không** gán lại được `x`. Muốn sửa phần tử, dùng `for` với `nums[i] = ...`.
:::

## 7. Hàm có sẵn hay dùng
```csharp
int[] nums = { 5, 8, 7, 9 };
Console.WriteLine(string.Join(", ", nums)); // 5, 8, 7, 9
Array.Sort(nums);       // sap xep tang: 5 7 8 9
Array.Reverse(nums);    // dao nguoc:    9 8 7 5
int vt = Array.IndexOf(nums, 9);  // 0 (vi tri cua so 9)
int k = Array.IndexOf(nums, 4);   // -1 (khong co so 4)
```
- `string.Join(", ", nums)` ghép mọi phần tử thành một chuỗi, cách nhau bằng `", "`. Tiện để in cả mảng.
- `Array.Sort` và `Array.Reverse` **sửa thẳng** mảng gốc.
- `Array.IndexOf` trả về chỉ số tìm thấy **đầu tiên**, hoặc `-1` nếu không có.

## Lỗi hay gặp
Kéo thanh giữa mỗi khung để so bản sai (bên trái) với bản đã sửa (bên phải).

### 1. Vượt chỉ số
:::doi Vòng lặp chạy tới i <= Length
int[] nums = { 5, 8, 7, 9 };
for (int i = 0; i [[<=]] nums.Length; i++)
{
    Console.WriteLine(nums[i]);
}
KQ: 5
KQ: 8
KQ: 7
KQ: 9
NGOAILE: IndexOutOfRangeException: Index was outside the bounds of the array.
---
int[] nums = { 5, 8, 7, 9 };
for (int i = 0; i [[<]] nums.Length; i++)
{
    Console.WriteLine(nums[i]);
}
KQ: 5
KQ: 8
KQ: 7
KQ: 9
:::
Rider **không** báo đỏ, nhưng khi chạy chương trình dừng với:
Dịch: "Chỉ số nằm ngoài phạm vi mảng". Mảng 4 ngăn chỉ có ngăn 0 tới 3. Lỗi này hay xảy ra khi viết `i <= nums.Length` thay vì `i < nums.Length`.

### 2. In mảng bằng WriteLine trực tiếp
:::doi In thẳng cả mảng
int[] nums = { 5, 8, 7, 9 };
Console.WriteLine([[nums]]);
KQ: System.Int32[]
---
int[] nums = { 5, 8, 7, 9 };
Console.WriteLine([[string.Join(" ", nums)]]);
KQ: 5 8 7 9
:::
In ra `System.Int32[]` chứ không phải các số. `WriteLine` không tự liệt kê mảng. Dùng `string.Join(" ", nums)` hoặc vòng lặp.

### 3. Tạo mảng bằng new mà quên số ngăn
:::doi new mà không có số ngăn
int[] a = new int⟦[]⟧;
Console.WriteLine(a.Length);
LOI: Array creation must have array size or array initializer
---
int[] a = new int⟦[5]⟧;
Console.WriteLine(a.Length);
KQ: 5
:::
`int[] a = new int[];` → lỗi **CS1586**: *Array creation must have array size or array initializer* ("Tạo mảng phải có kích thước hoặc danh sách giá trị"). Viết `new int[5]`.

### 4. Gán biến trong foreach
:::doi Gán biến của foreach
int[] nums = { 1, 2, 3 };
foreach (int x in nums)
{
    [[x = 0;]]
}
Console.WriteLine(string.Join(" ", nums));
LOI: Cannot assign to 'x' because it is a 'foreach iteration variable'
---
int[] nums = { 1, 2, 3 };
[[for (int i = 0; i < nums.Length; i++)]]
{
    [[nums⟧⟦[i] = 0;]]
}
Console.WriteLine(string.Join(" ", nums));
KQ: 0 0 0
:::
`foreach (int x in nums) x = 0;` → lỗi **CS1656**: *Cannot assign to 'x' because it is a 'foreach iteration variable'* ("Không gán được cho x vì nó là biến duyệt của foreach"). Dùng `for`.

### 5. Viết Length()
:::doi Length có ngoặc ()
int[] nums = { 5, 8, 7, 9 };
Console.WriteLine(nums.Length[[()]]);
LOI: Non-invocable member 'Array.Length' cannot be used like a method.
---
int[] nums = { 5, 8, 7, 9 };
Console.WriteLine(nums.Length);
KQ: 4
:::
`nums.Length()` → lỗi. `Length` không có ngoặc.

## Tóm tắt bài học
```csharp
int[] nums = { 5, 8, 2, 9 };      // khoi tao truc tiep
string[] names = new string[3];   // 3 phan tu rong
names[0] = "An";

Console.WriteLine(nums[0]);       // 5
Console.WriteLine(nums.Length);   // 4
nums[2] = 7;                      // sua phan tu

for (int i = 0; i < nums.Length; i++)
    Console.Write(nums[i] + " ");

foreach (int x in nums)           // duyet, chi doc
    Console.Write(x + " ");

Array.Sort(nums);       // sap xep tang
Array.Reverse(nums);    // dao nguoc
int idx = Array.IndexOf(nums, 9); // vi tri, -1 neu khong co
```
- Chỉ số từ **0** tới **Length − 1**.
- `for` khi cần vị trí hoặc cần sửa; `foreach` khi chỉ đọc.

## Tự kiểm tra
:::reveal Câu 1. int[] a = new int[5]; thì a[2] bằng bao nhiêu? a có chỉ số lớn nhất là mấy?
`a[2]` là `0` (giá trị mặc định). Chỉ số lớn nhất là `4`.
:::

:::reveal Câu 2. string[] s = { "An", "Binh", "Chi" }; s[s.Length - 1] là gì?
`s.Length` là 3, nên `s[2]` là `"Chi"`, phần tử cuối.
:::

:::reveal Câu 3. Muốn nhân đôi mọi phần tử của mảng, dùng for hay foreach?
`for`, vì phải gán `a[i] = a[i] * 2`. `foreach` không cho sửa.
:::

## Thử thay đổi trong Rider
1. Tạo mảng 5 tên bạn bè, in từng tên trên một dòng bằng `foreach`.
2. Dùng `for` in mảng **ngược** từ cuối về đầu (`i` bắt đầu từ `Length - 1`, giảm dần).
3. Cố tình in `nums[10]` để xem thông báo lỗi khi chạy.
