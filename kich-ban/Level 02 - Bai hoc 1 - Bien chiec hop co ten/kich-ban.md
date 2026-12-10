# Kịch bản video – Level 2 · Bài học 1: Biến — chiếc hộp có tên

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 2 · Biến — chiếc hộp có tên (mã `t2a`) |
| Người xem | Đã xong Level 1 (in chữ, Write/WriteLine, ký tự đặc biệt) |
| Mục tiêu sau video | Tạo biến theo cú pháp kieu ten = gia_tri; chọn kiểu int, double, string, bool, char, decimal; đổi giá trị; in biến không có nháy kép; theo dõi giá trị bằng bảng |
| Thời lượng ước tính | khoảng 15 phút |
| Bài tập cuối video | Bài tập 2.1 "Hộp chứa thông tin", 2.2 "Đọc code: giá trị cuối cùng"; bài về nhà 2.4, 2.5, 2.6 |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 2 · Bài 1", tiêu đề "Biến — chiếc hộp có tên". Mục tiêu:

- Tạo biến để lưu dữ liệu
- Chọn đúng kiểu dữ liệu
- Đổi giá trị và in biến ra

**Lời thoại:**

> Chào bạn, chào mừng đến Level 2. Ở Level 1, mọi thứ bạn in ra đều được viết cứng trong dấu nháy kép. Từ hôm nay, chương trình của bạn sẽ biết ghi nhớ dữ liệu, nhờ một khái niệm quan trọng bậc nhất trong lập trình: biến.

**Hiệu ứng:** Logo mờ vào; một chiếc hộp có nhãn tên bật ra cạnh tiêu đề.

### Cảnh 2 · Nhắc lại Level 1 (00:35 – 01:15)

**Màn hình:**

```csharp
Console.WriteLine("So ban con: 3");
```

**Lời thoại:**

> Ở Level 1, nếu muốn in số sách còn lại, bạn viết thẳng con số vào trong chuỗi như thế này. Cách này chạy được, nhưng con số bị "đóng đinh" trong code. Hãy xem vì sao điều đó gây rắc rối.

**Hiệu ứng:** Con số 3 trong chuỗi có biểu tượng chiếc đinh ghim.

### Cảnh 3 · Đặt vấn đề (01:15 – 02:05)

**Màn hình:** Chương trình in số 3 ở năm chỗ khác nhau; mũi tên chỉ vào cả năm chỗ với nhãn "phải sửa hết".

**Lời thoại:**

> Giả sử chương trình thư viện của bạn in số bản sách còn lại ở năm chỗ khác nhau. Hôm nay có người mượn, số sách giảm từ ba xuống hai. Bạn phải tìm và sửa đủ năm chỗ, sót một chỗ là in sai. Sẽ tiện hơn nhiều nếu con số này được cất vào một chỗ có tên, ví dụ "số bản", rồi mọi nơi chỉ cần gọi tên đó. Muốn đổi, bạn chỉ sửa đúng một chỗ.

**Hiệu ứng:** Năm số 3 lần lượt nhấp nháy đỏ; sau đó cả năm được thay bằng chữ "soBan" nối về một chiếc hộp duy nhất.

### Cảnh 4 · Biến và cú pháp tạo biến (02:05 – 04:00)

**Màn hình:** Chiếc hộp có nhãn `soBan`, bên trong là số 3, trên nắp ghi "int". Cú pháp:

```text
kieu  ten  =  gia_tri ;
int   soBan = 3;
```

Bảng kiểu dữ liệu:

| Kiểu | Chứa gì | Ví dụ |
|---|---|---|
| int | số nguyên | int tuoi = 25; |
| double | số có phần lẻ | double gia = 19.5; |
| string | chữ (chuỗi) | string ten = "An"; |
| bool | đúng / sai | bool daXong = true; |
| char | một ký tự, nháy đơn | char hang = 'A'; |
| decimal | tiền, cần chính xác | decimal tien = 9.99m; |

**Lời thoại:**

> Biến là một chiếc hộp có tên, dùng để chứa dữ liệu. Khi tạo biến, bạn cho máy biết ba thứ theo đúng thứ tự: kiểu, tên, và giá trị ban đầu.
>
> Ví dụ: int soBan bằng 3, chấm phẩy. Chữ int là kiểu, nói rằng hộp này chỉ chứa số nguyên. soBan là tên hộp. Dấu bằng nghĩa là "cất vào", không phải "bằng nhau" như trong toán. Và số 3 là giá trị được cất vào hộp.
>
> Mỗi loại dữ liệu có một kiểu riêng. int cho số nguyên như tuổi, số lượng. double cho số có phần lẻ như chiều cao, giá tiền thông thường. string cho chữ, đặt trong dấu nháy kép. bool chỉ có hai giá trị true là đúng và false là sai. char cho đúng một ký tự, đặt trong dấu nháy đơn. Còn decimal dùng cho tiền khi cần chính xác tuyệt đối, có chữ m ở cuối số. Bạn không cần thuộc hết ngay; hôm nay mình dùng nhiều nhất là int, double và string.

**Hiệu ứng:** Ba phần của cú pháp tô ba màu khác nhau, mũi tên nối với nắp hộp (kiểu), nhãn hộp (tên), đồ trong hộp (giá trị). Bảng kiểu hiện từng dòng; ba dòng int, double, string có viền vàng.

### Cảnh 5 · Đoán trước (04:00 – 04:45)

**Màn hình:**

```csharp
int soBan = 3;
Console.WriteLine(soBan);
soBan = 5;
Console.WriteLine(soBan);
```

Khung kết quả trống, đếm ngược 5 giây.

**Lời thoại:**

> Bạn thử đoán: chương trình bốn dòng này in ra hai số nào? Chú ý dòng thứ ba, không có chữ int ở đầu. [dừng 5 giây]

**Hiệu ứng:** Dòng 3 nhấp nháy nhẹ trong lúc đếm ngược.

### Cảnh 6 · Giải thích từng dòng (04:45 – 06:30)

**Màn hình:** Kết quả:

```text
3
5
```

Bên cạnh là chiếc hộp soBan thay đổi theo từng dòng.

**Lời thoại:**

> Kết quả là ba, rồi năm. Mình đi từng dòng.
>
> Dòng một tạo hộp tên soBan kiểu int và cất số 3 vào.
>
> Dòng hai in biến soBan. Để ý trong ngoặc là tên biến, không có dấu nháy kép. Máy mở hộp ra xem bên trong có gì, và in số 3.
>
> Dòng ba không có chữ int, vì hộp đã có rồi, không cần tạo lại. Dòng này lấy số 3 ra và cất số 5 vào thay. Mỗi hộp chỉ chứa một giá trị tại một thời điểm, nên giá trị cũ bị thay thế.
>
> Dòng bốn in soBan lần nữa, lúc này trong hộp là 5.

**Hiệu ứng:** Hộp soBan: dòng 1 số 3 rơi vào hộp; dòng 2 nắp mở, số 3 bay ra khung kết quả (bản sao); dòng 3 số 3 bị lấy ra, số 5 rơi vào; dòng 4 số 5 bay ra khung kết quả.

### Cảnh 7 · Có nháy kép hay không và cách đặt tên (06:30 – 08:00)

**Màn hình:**

```csharp
Console.WriteLine(soBan);    // in 5
Console.WriteLine("soBan");  // in chu soBan
```

Bảng đặt tên: đúng `soBan`, `tenSach` · sai `so ban`, `2ban`, `sốBản`.

**Lời thoại:**

> Một điểm rất hay nhầm: có nháy kép hay không. Không có nháy kép, máy hiểu soBan là tên biến và in giá trị bên trong, tức số 5. Có nháy kép, máy hiểu đó là chữ, và in đúng năm chữ cái s, o, B, a, n.
>
> Về cách đặt tên biến: viết liền, chữ đầu tiên viết thường, các từ sau viết hoa chữ đầu, ví dụ soBan, tenSach. Không dấu tiếng Việt, không có dấu cách, và không được bắt đầu bằng chữ số. Tên nên nói rõ hộp chứa gì, để sau này đọc lại bạn hiểu ngay.

**Hiệu ứng:** Hai dòng code với hai kết quả khác nhau đặt cạnh nhau. Bảng tên: tên đúng có dấu tích, tên sai có dấu X và lý do nhỏ.

### Cảnh 8 · Theo dõi giá trị bằng bảng (08:00 – 09:30)

**Màn hình:**

```csharp
int a = 2;
int b = a;
a = 7;
```

| Sau dòng | a | b |
|---|---|---|
| 1 | 2 | — |
| 2 | 2 | 2 |
| 3 | 7 | 2 |

**Lời thoại:**

> Khi đọc code có nhiều lệnh gán, cách chắc chắn nhất là kẻ một bảng, ghi giá trị của từng biến sau mỗi dòng.
>
> Sau dòng một, a bằng 2, b chưa có. Sau dòng hai, b bằng a, nghĩa là máy chép giá trị hiện tại của a, tức số 2, cất vào b. Sau dòng ba, a được đổi thành 7. Bạn đoán b bằng bao nhiêu? [dừng 3 giây] b vẫn là 2. Vì ở dòng hai, máy chỉ chép giá trị lúc đó. Đổi a sau này không làm b đổi theo. Hai hộp là hai hộp riêng biệt.

**Hiệu ứng:** Bảng điền từng dòng theo giọng đọc. Ở dòng 2, số 2 được "photocopy" từ hộp a sang hộp b. Ở dòng 3, chỉ hộp a thay đổi, hộp b có khóa nhỏ.

### Cảnh 9 · Ba lỗi hay gặp (09:30 – 10:40)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| In ra tên biến thay vì giá trị | Bỏ nháy kép quanh tên biến |
| int x = 2.5; báo lỗi | Số có phần lẻ dùng double |
| Máy in 1,72 thay vì 1.72 | Do cài đặt vùng Việt Nam của Windows, không phải lỗi; trong code vẫn viết 1.72 |

**Lời thoại:**

> Ba lỗi hay gặp. Thứ nhất, in ra chữ tên biến thay vì giá trị: bạn đã để tên biến trong dấu nháy kép. Thứ hai, viết int x bằng 2 chấm 5 và Rider báo lỗi: hộp int chỉ chứa số nguyên, số có phần lẻ phải dùng double. Thứ ba, bạn viết 1 chấm 72 nhưng máy in ra 1 phẩy 72. Đó không phải lỗi: Windows đặt vùng Việt Nam dùng dấu phẩy cho phần thập phân. Trong code, bạn vẫn luôn viết dấu chấm.

**Hiệu ứng:** Mỗi thẻ lật ra khi giọng đọc tới; thẻ đang nói có viền vàng.

### Cảnh 10 · Làm mẫu trong Rider (10:40 – 13:30)

**Màn hình:** Mô phỏng Rider, 6 bước "Bước N/6":

1. Mở Program.cs, Ctrl + A, Delete.
2. Gõ `int soBan = 3;` rồi `Console.WriteLine(soBan);` — Rider gợi ý tên soBan khi gõ vài chữ đầu.
3. Gõ `soBan = 5;` và `Console.WriteLine(soBan);`.
4. Thêm `Console.WriteLine("soBan");`, bấm Shift + F10: khung Run hiện 3, 5, soBan.
5. Cố ý gõ `int x = 2.5;`: Rider gạch đỏ dưới 2.5; rê chuột thấy thông báo không chuyển được double sang int.
6. Đổi `int` thành `double`: hết gạch đỏ; thêm dòng in x, chạy lại.

**Lời thoại:**

> Bây giờ mình làm trong Rider, bạn làm theo nhé.
>
> Bước một: mở Program chấm xi ét, Control cộng A rồi Delete để xóa code cũ.
>
> Bước hai: gõ int, dấu cách, soBan, dấu bằng, 3, chấm phẩy. Xuống dòng, gõ Console chấm WriteLine, trong ngoặc gõ vài chữ đầu s, o. Rider gợi ý ngay tên soBan, vì nó nhớ bạn vừa tạo biến này. Bấm Enter để chọn.
>
> Bước ba: xuống dòng, gõ soBan bằng 5, chấm phẩy, và một lệnh in soBan nữa.
>
> Bước bốn: thêm một dòng in chữ soBan nhưng có dấu nháy kép, để so sánh. Bấm Shift cộng F10. Khung Run hiện ba dòng: 3, 5, và chữ soBan.
>
> Bước năm: mình cố ý làm sai, gõ int x bằng 2 chấm 5. Rider gạch đỏ ngay dưới số 2 chấm 5. Rê chuột vào, Rider báo không thể chuyển kiểu double sang int, tức là không thể nhét số có phần lẻ vào hộp số nguyên.
>
> Bước sáu: đổi chữ int thành double. Gạch đỏ biến mất. Thêm một dòng in x, chạy lại, thấy 2 chấm 5, hoặc 2 phẩy 5 nếu máy bạn đặt vùng Việt Nam.

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào danh sách gợi ý tên biến, khung Run, đường gạch đỏ và chữ int được sửa thành double. Phím tắt hiện thành biểu tượng phím.

### Cảnh 11 · Bài tập 2.1 và 2.2 (13:30 – 14:25)

**Màn hình:** Hai đề:

- Bài tập 2.1 "Hộp chứa thông tin": tạo 3 biến `name` (string), `age` (int), `height` (double) với giá trị của bạn; in mỗi biến một dòng. Kết quả mẫu:

```text
Andrew
25
1.72
```

- Bài tập 2.2 "Đọc code: giá trị cuối cùng": kẻ bảng theo dõi; sau khi chạy hết, x và y bằng bao nhiêu?

```csharp
int x = 4;
int y = x;
x = 10;
y = y + 1;
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải của từng bài tập trên dashboard".

**Lời thoại:**

> Giờ đến bài tập. Bài tập 2.1: tạo ba biến, name kiểu string, age kiểu int, height kiểu double, với thông tin của bạn, rồi in mỗi biến trên một dòng. Bài tập 2.2: đọc bốn dòng code trên màn hình, kẻ bảng theo dõi như mình vừa làm, và cho biết cuối cùng x và y bằng bao nhiêu.
>
> Video không giải hai bài này. Bạn tạm dừng và tự làm nhé. Cần xem lời giải thì bấm nút Bài giải bên cạnh từng bài tập trên dashboard.

**Hiệu ứng:** Hai đề hiện lần lượt, không có lời giải. Cuối cảnh hiện "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết (14:25 – 15:00)

**Màn hình:** Thẻ tóm tắt:

- Biến = hộp có tên: kieu ten = gia_tri;
- Gán lại: ten = gia_tri_moi; (không viết lại kiểu)
- In biến: không có nháy kép

Bên dưới: "Bài về nhà: 2.4 Chọn kiểu dữ liệu · 2.5 Hoán đổi hai biến · 2.6 Sửa lỗi: sai kiểu dữ liệu".

**Lời thoại:**

> Tóm lại, biến là chiếc hộp có tên, tạo bằng kiểu, tên, dấu bằng và giá trị. Muốn đổi giá trị thì gán lại mà không viết lại kiểu. Và in biến thì không có dấu nháy kép. Sau hai bài tập, bạn mở tab Bài về nhà để làm bài 2.4, 2.5 và 2.6. Hẹn gặp bạn ở bài sau: ghép biến vào câu.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây cuối; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| int | in |
| double | đấp bồ |
| string | x trinh |
| bool | bun |
| char | cha |
| decimal | đê xi mồ |
| true | tru |
| false | phôn |
| soBan | số bản |
| tenSach | tên sách |
| name | nêm |
| age | ết |
| height | hai |

## Thông tin dựng video

- The one message: "Bien la chiec hop co ten: kieu ten = gia_tri; in bien khong co nhay kep."
- Thư mục: `kich-ban/Level 02 - Bai hoc 1 - Bien chiec hop co ten`
