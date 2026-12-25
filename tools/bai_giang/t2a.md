--- LESSON t2a | Biến — chiếc hộp có tên
VIDEO: https://youtu.be/dAacFmlIkWQ
## Bạn sẽ học được gì
- Hiểu **biến** là gì và vì sao chương trình cần biến.
- Tạo biến, đổi giá trị của biến, in biến ra màn hình.
- Chọn đúng **kiểu** cho biến: `int`, `double`, `string`, `bool`, `char`, `decimal`.
- Đọc code có nhiều phép gán bằng cách kẻ bảng theo dõi giá trị.

## 1. Vì sao cần biến?
Đến giờ, chương trình của bạn chỉ in ra những chữ viết sẵn. Nhưng chương trình thật cần **nhớ** thông tin: tên người dùng, số sách còn lại, điểm số… và dùng lại thông tin đó nhiều lần.

**Biến** là cách chương trình nhớ thông tin. Hãy hình dung biến là một **chiếc hộp có dán nhãn tên**. Bạn cất một giá trị vào hộp, khi cần thì gọi tên hộp để lấy ra.

## 2. Tạo biến
```csharp
int soBan = 3;
```
:::fig Hình 1. Các phần của lệnh tạo biến
{{parts}}
:::

Cú pháp chung: `kieu ten = gia_tri;`
- **Kiểu** (`int`): loại hộp, quyết định hộp đựng được loại dữ liệu nào. `int` là số nguyên.
- **Tên** (`soBan`): nhãn dán trên hộp, do bạn tự đặt.
- **Dấu `=`**: nghĩa là "cất giá trị bên phải vào hộp bên trái". Trong lập trình, `=` là **gán**, không phải "bằng" như trong toán.
- **Giá trị** (`3`): thứ được cất vào hộp.

## 3. Các loại hộp (kiểu dữ liệu)
:::fig Hình 2. Năm loại hộp hay dùng nhất
{{kinds}}
:::

| Kiểu | Chứa gì | Ví dụ | Lưu ý |
|---|---|---|---|
| `int` | số nguyên | `int tuoi = 25;` | không có phần lẻ |
| `double` | số có phần lẻ | `double gia = 19.5;` | dùng **dấu chấm**, không dùng dấu phẩy |
| `string` | chữ (chuỗi) | `string ten = "An";` | đặt trong **nháy kép**, chữ `string` viết thường |
| `bool` | đúng / sai | `bool daXong = true;` | chỉ có `true` hoặc `false`, viết thường |
| `char` | một ký tự | `char hang = 'A';` | đặt trong **nháy đơn** |
| `decimal` | tiền, cần chính xác tuyệt đối | `decimal tien = 9.99m;` | thêm chữ `m` ở cuối số |

Chọn kiểu thế nào? Hỏi: "thứ này là số đếm được (nguyên), số đo có lẻ, hay chữ?". Tuổi, số sách: `int`. Chiều cao, cân nặng: `double`. Tên, địa chỉ: `string`. Tiền: `decimal`.

## 4. In biến
```csharp
int soBan = 3;
Console.WriteLine(soBan);
```
In ra `3`. Chú ý: **không** có nháy kép quanh `soBan`.

:::fig Hình 3. Có nháy kép là chữ, không có nháy kép là tên hộp
{{quote}}
:::

## 5. Đổi giá trị của biến
```csharp
int soBan = 3;
Console.WriteLine(soBan);
soBan = 5;
Console.WriteLine(soBan);
```
**Đoán trước:** chương trình in ra hai số nào?

:::reveal Xem kết quả
```text
3
5
```
:::

:::fig Hình 4. Gán lại: giá trị mới thay giá trị cũ
{{overwrite}}
:::

Bấm từng bước và nhìn chiếc hộp `soBan` đổi giá trị:

:::chay Một chiếc hộp, hai giá trị
int soBan = 3;
Console.WriteLine(soBan);
soBan = 5;
Console.WriteLine(soBan);
:::

- Dòng `soBan = 5;` **không** có chữ `int` ở đầu, vì hộp `soBan` đã được tạo ở dòng 1. Chỉ ghi kiểu **một lần**, lúc tạo hộp.
- Một hộp chỉ chứa **một** giá trị. Cất giá trị mới vào thì giá trị cũ mất.

## 6. Theo dõi giá trị từng dòng
Khi đọc code có nhiều phép gán, hãy kẻ bảng ghi giá trị **sau mỗi dòng**:
```csharp
int a = 2;
int b = a;
a = 7;
```
| Sau dòng | a | b |
|---|---|---|
| 1 | 2 | (chưa có) |
| 2 | 2 | 2 |
| 3 | 7 | 2 |

:::fig Hình 5. b = a chỉ chép giá trị tại thời điểm đó
{{copy}}
:::

**Đoán trước:** sau dòng `a = 7;`, hộp `b` chứa số mấy? Bấm từng bước để kiểm tra.

:::chay Đổi a thì b có đổi theo không?
int a = 2;
int b = a;
a = 7;   //? Hộp `b` vẫn giữ bản chép cũ, không đổi theo.
Console.WriteLine(b);
:::

`b = a` nghĩa là "mở hộp `a`, chép số bên trong, cất bản chép vào hộp `b`". Hai hộp hoàn toàn riêng biệt: đổi `a` sau này không làm `b` đổi theo.

## 7. Đặt tên biến
- Viết liền, không dấu, không khoảng trắng: `soBan`, `tenSach`, `diemToan`.
- Chữ đầu viết thường, mỗi từ sau viết hoa chữ đầu (gọi là **camelCase**, vì các chữ hoa nhô lên như bướu lạc đà).
- Không bắt đầu bằng số: `2so` là sai, `so2` thì đúng.
- Đặt tên **có nghĩa**: `tuoi` dễ hiểu hơn nhiều so với `x`.
- C# phân biệt chữ hoa thường: `tuoi` và `Tuoi` là hai tên **khác nhau**.

:::tip Máy in 1,72 thay vì 1.72?
Windows đặt vùng Việt Nam dùng dấu phẩy cho phần thập phân, nên `double height = 1.72;` có thể in ra `1,72`. Không phải lỗi. Trong code bạn vẫn luôn viết dấu chấm: `1.72`.
:::

:::note bool in ra chữ hoa
`bool daXong = true;` rồi `Console.WriteLine(daXong);` in ra `True` (chữ T hoa). Trong code vẫn phải viết `true` thường.
:::

## Lỗi hay gặp
Kéo thanh giữa mỗi khung để so bản sai (bên trái) với bản đã sửa (bên phải).

### 1. Cất sai loại dữ liệu vào hộp
:::doi Số lẻ cất vào hộp int
int x = [[2.5]];
Console.WriteLine(x);
LOI: Cannot implicitly convert type 'double' to 'int'
---
[[double]] x = 2.5;
Console.WriteLine(x);
KQ: 2,5
:::
:::doi Ký tự dùng nhầm nháy kép
char c = [["A"]];
Console.WriteLine(c);
LOI: Cannot implicitly convert type 'string' to 'char'
---
char c = [['A']];
Console.WriteLine(c);
KQ: A
:::
Rider báo `Cannot implicitly convert type 'double' to 'int'` (hay `'int' to 'string'`...): "không tự đổi được loại này sang loại kia". Sửa: chọn đúng kiểu (`double x = 2.5;`), hoặc đúng dấu nháy (`string s = "5";`, `char c = 'A';`).

### 2. Dùng biến chưa tạo, hoặc gõ sai tên
:::doi Gõ sai chữ hoa trong tên biến
int Tuoi = 25;
Console.WriteLine([[tuoi]]);
LOI: The name 'tuoi' does not exist in the current context
---
int Tuoi = 25;
Console.WriteLine([[Tuoi]]);
KQ: 25
:::
Rider báo `The name 'tuoi' does not exist in the current context`: "không có biến nào tên 'tuoi'". Kiểm tra lại chính tả và chữ hoa thường.

### 3. Tạo cùng một biến hai lần
:::doi Tạo biến a lần thứ hai
int a = 1;
[[int]] a = 2;
Console.WriteLine(a);
LOI: named 'a' is already defined
---
int a = 1;
[[a = 2;]]
Console.WriteLine(a);
KQ: 2
:::
Rider báo `A local variable ... named 'a' is already defined`: "biến 'a' đã có rồi". Lần sau chỉ cần `a = 2;` (bỏ `int`).

### 4. Dùng biến chưa có giá trị
:::doi Biến chưa có giá trị
int dem;
Console.WriteLine([[dem]]);
LOI: Use of unassigned local variable 'dem'
---
int dem[[ = 0]];
Console.WriteLine(dem);
KQ: 0
:::
`int dem;` rồi `Console.WriteLine(dem);` → `Use of unassigned local variable 'dem'`: "dùng biến chưa được gán giá trị". Luôn cho biến một giá trị ban đầu: `int dem = 0;`.

### 5. Quên chữ m khi dùng decimal
:::doi Thiếu chữ m sau số decimal
decimal tien = [[9.99]];
Console.WriteLine(tien);
LOI: use an 'M' suffix
---
decimal tien = 9.99[[m]];
Console.WriteLine(tien);
KQ: 9,99
:::
`decimal tien = 9.99;` → Rider báo lỗi và gợi ý `use an 'M' suffix`. Sửa: `9.99m`.

## Tóm tắt bài học
```csharp
int soBan = 3;          // tao hop + cat gia tri
soBan = 5;              // doi gia tri (khong ghi lai int)
Console.WriteLine(soBan);   // in gia tri: 5
```
- Biến = chiếc hộp có tên. Kiểu quyết định hộp chứa được gì.
- `=` là **gán**: cất giá trị bên phải vào biến bên trái.
- In biến thì **không** đặt trong nháy kép.
- Gán lại thì giá trị cũ mất. `b = a` chỉ chép giá trị lúc đó.

## Tự kiểm tra
:::reveal Câu 1. Chọn kiểu cho: số học sinh trong lớp, chiều cao (m), tên trường, đã nộp bài hay chưa.
`int`, `double`, `string`, `bool`.
:::

:::reveal Câu 2. Sau đoạn int x = 4; int y = x; x = 10; thì y bằng mấy?
`4`. `y` chép giá trị của `x` lúc đó (4). Đổi `x` thành 10 sau đó không ảnh hưởng `y`.
:::

:::reveal Câu 3. Console.WriteLine("tuoi"); và Console.WriteLine(tuoi); khác nhau thế nào?
Cái đầu in đúng chữ `tuoi`. Cái sau in **giá trị** đang cất trong biến `tuoi`.
:::

## Thử thay đổi trong Rider
1. Thêm dòng `Console.WriteLine("soBan");` và so với `Console.WriteLine(soBan);`.
2. Thử `int x = 2.5;`: đọc lỗi Rider báo, rồi đổi kiểu thành `double`.
3. Tạo 4 biến mô tả bản thân (tên, tuổi, chiều cao, đã đi làm chưa) và in từng biến ra.
