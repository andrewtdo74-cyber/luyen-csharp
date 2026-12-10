# Kịch bản video – Level 3 · Bài học 1: Toán tử số học

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 3 · Toán tử số học (mã `t3a`) |
| Người xem | Đã biết biến, kiểu int/double, $"..." |
| Mục tiêu sau video | Dùng + - * / %; hiểu bẫy chia hai số nguyên; ép kiểu (double); biết thứ tự ưu tiên; dùng % và / để lấy chữ số |
| Thời lượng ước tính | khoảng 15 phút |
| Bài tập cuối video | Bài tập 3.1 "Máy tính mini", 3.2 "Bẫy chia số nguyên"; bài về nhà 3.3 (nhiệm vụ bắt buộc), 3.4 |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 3 · Bài 1", tiêu đề "Toán tử số học". Mục tiêu:

- Cộng, trừ, nhân, chia, chia lấy dư
- Tránh bẫy chia số nguyên
- Tách các chữ số của một số

**Lời thoại:**

> Chào bạn, chào mừng đến Level 3. Máy tính sinh ra để tính toán, và hôm nay bạn sẽ cho chương trình của mình làm toán. Phần lớn rất giống toán ở trường, nhưng có một cái bẫy mà gần như ai mới học cũng rơi vào. Mình sẽ chỉ rõ cái bẫy đó.

**Hiệu ứng:** Logo mờ vào; năm ký hiệu + - * / % bay vào xếp hàng ngang.

### Cảnh 2 · Nhắc lại Level 2 (00:35 – 01:20)

**Màn hình:**

```csharp
int soBan = 3;
Console.WriteLine($"Con {soBan} ban, gap doi la {soBan * 2}");
```

**Lời thoại:**

> Ở Level 2, bạn đã tạo biến và điền giá trị biến vào câu bằng dấu đô la và ngoặc nhọn. Bạn cũng đã thấy trong ngoặc nhọn có thể viết phép tính, như soBan nhân 2. Hôm nay mình đi sâu vào các phép tính đó.

**Hiệu ứng:** Phần `{soBan * 2}` sáng lên, hiện "3 * 2 = 6".

### Cảnh 3 · Đặt vấn đề (01:20 – 02:05)

**Màn hình:** Bài toán: "Có 17 cái kẹo, chia đều cho 5 bạn. Mỗi bạn được mấy cái? Còn dư mấy cái?"

**Lời thoại:**

> Hãy bắt đầu bằng một bài toán lớp ba: có 17 cái kẹo, chia đều cho 5 bạn. Mỗi bạn được mấy cái, và còn dư mấy cái? Bạn biết ngay: mỗi bạn 3 cái, dư 2 cái. Câu hỏi là: làm sao để máy tính ra được cả hai con số đó?

**Hiệu ứng:** 17 viên kẹo chia thành 5 nhóm 3 viên, 2 viên còn lại tô vàng.

### Cảnh 4 · Năm toán tử (02:05 – 04:00)

**Màn hình:**

```csharp
int a = 17, b = 5;
Console.WriteLine(a + b);   // 22
Console.WriteLine(a - b);   // 12
Console.WriteLine(a * b);   // 85
Console.WriteLine(a / b);   // 3
Console.WriteLine(a % b);   // 2
```

**Lời thoại:**

> C Sharp có năm toán tử số học cơ bản. Dấu cộng, dấu trừ thì giống hệt toán học. Phép nhân dùng dấu sao, vì trên bàn phím không có dấu nhân. Phép chia dùng dấu gạch chéo.
>
> Và toán tử thứ năm có thể lạ với bạn: dấu phần trăm. Trong lập trình, nó không có nghĩa là phần trăm, mà là chia lấy dư. 17 phần trăm 5 nghĩa là: chia 17 cho 5, phần dư là bao nhiêu? Kết quả là 2.
>
> Để ý dòng đầu: int a bằng 17, phẩy, b bằng 5. Bạn có thể tạo nhiều biến cùng kiểu trên một dòng, cách nhau bằng dấu phẩy.
>
> Vậy bài toán chia kẹo: a chia b ra 3, mỗi bạn 3 cái; a phần trăm b ra 2, dư 2 cái.

**Hiệu ứng:** Mỗi dòng sáng lên kèm kết quả. Ở dòng `/` và `%`, hình kẹo cảnh 3 hiện lại: 3 viên mỗi nhóm cho phép chia, 2 viên dư cho phép %.

### Cảnh 5 · Đoán trước (04:00 – 04:45)

**Màn hình:**

```csharp
Console.WriteLine(17 / 5);
Console.WriteLine(17.0 / 5);
```

Đếm ngược 5 giây.

**Lời thoại:**

> Bây giờ là câu hỏi quan trọng. Hai dòng này đều chia 17 cho 5. Dòng thứ hai chỉ khác ở chỗ viết 17 chấm 0. Bạn đoán hai dòng in ra có giống nhau không? [dừng 5 giây]

**Hiệu ứng:** Phần ".0" nhấp nháy vàng.

### Cảnh 6 · Bẫy chia số nguyên và ép kiểu (04:45 – 06:45)

**Màn hình:** Kết quả:

```text
3
3.4
```

Sau đó:

```csharp
int total = 7, count = 2;
Console.WriteLine(total / count);          // 3
Console.WriteLine((double)total / count);  // 3.5
```

**Lời thoại:**

> Không giống nhau. Dòng một in 3, dòng hai in 3 chấm 4.
>
> Đây là bẫy kinh điển. Khi chia hai số nguyên cho nhau, C Sharp cho ra kết quả cũng là số nguyên: nó bỏ hẳn phần lẻ, không làm tròn. 17 chia 5 bằng 3 chấm 4, bỏ phần lẻ còn 3.
>
> Muốn có kết quả có phần lẻ, ít nhất một trong hai số phải là kiểu double. Viết 17 chấm 0 là một cách, vì 17 chấm 0 là số double.
>
> Nhưng khi hai số nằm trong biến kiểu int thì sao? Bạn dùng ép kiểu: viết chữ double trong ngoặc tròn đứng trước biến. Nó báo cho máy: hãy coi giá trị này là double trước khi chia. Vậy double total chia count ra 3 chấm 5 đúng như mong muốn.

**Hiệu ứng:** Phần lẻ ".4" bị cắt đi như bị kéo cắt. Ở dòng ép kiểu, nhãn "(double)" bọc quanh biến total như một chiếc áo, biến thành 7.0.

### Cảnh 7 · Thứ tự ưu tiên (06:45 – 07:50)

**Màn hình:**

```csharp
Console.WriteLine(2 + 3 * 4);     // 14
Console.WriteLine((2 + 3) * 4);   // 20
```

Nhãn: "* / % trước — + - sau — ( ) trước tất cả".

**Lời thoại:**

> Giống toán học, nhân, chia và chia lấy dư được tính trước, cộng và trừ tính sau. 2 cộng 3 nhân 4: máy tính 3 nhân 4 bằng 12 trước, rồi cộng 2, ra 14.
>
> Muốn cộng trước, bạn đặt phép cộng trong ngoặc tròn: 2 cộng 3 trong ngoặc, nhân 4, ra 20. Lời khuyên: khi không chắc, cứ thêm ngoặc. Ngoặc vừa làm đúng thứ tự, vừa giúp người đọc dễ hiểu.

**Hiệu ứng:** Phép tính được ưu tiên tô vàng và tính trước, rồi kết quả gộp lại từng bước.

### Cảnh 8 · Thử thay đổi: tách chữ số bằng % và / (07:50 – 09:20)

**Màn hình:**

```csharp
int n = 472;
Console.WriteLine(n % 10);   // 2
Console.WriteLine(n / 10);   // 47
Console.WriteLine(n % 2 == 0);  // True
```

**Lời thoại:**

> Phép chia lấy dư và phép chia nguyên kết hợp lại rất hữu ích với các chữ số. Cho n bằng 472.
>
> n phần trăm 10 là phần dư khi chia cho 10, chính là chữ số cuối cùng: 2. Còn n chia 10, chia nguyên nên bỏ phần lẻ, là con số sau khi bỏ chữ số cuối: 47.
>
> Bạn thử đoán: muốn lấy chữ số hàng chục, tức số 7, thì viết thế nào? [dừng 3 giây] Lấy n chia 10 được 47, rồi phần trăm 10 được 7.
>
> Một mẹo nữa: n phần trăm 2 bằng 0 nghĩa là n chia hết cho 2, tức n là số chẵn. Hai dấu bằng liền nhau là phép so sánh, mình sẽ học kỹ ở Level 5.

**Hiệu ứng:** Con số 472 tách thành ba ô chữ số; % 10 nhặt ô cuối; / 10 cắt bỏ ô cuối. Ở câu hỏi hàng chục, hai bước được nối mũi tên.

### Cảnh 9 · Ba lỗi hay gặp (09:20 – 10:20)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| Kết quả chia mất phần lẻ | Cả hai vế là int → ép (double) một vế |
| Kết quả sai thứ tự tính | Thêm ngoặc ( ) |
| Gán double vào biến int báo lỗi | Đổi biến thành double |

**Lời thoại:**

> Ba lỗi hay gặp. Thứ nhất, kết quả phép chia mất phần lẻ: cả hai vế đều là int, hãy ép một vế sang double. Thứ hai, kết quả sai vì thứ tự tính khác ý bạn: thêm ngoặc tròn. Thứ ba, viết int kết quả bằng 17 chấm 0 chia 5 và Rider báo lỗi: kết quả là số double, không cất được vào hộp int, hãy đổi biến thành double.

**Hiệu ứng:** Mỗi thẻ lật ra khi giọng đọc tới; thẻ đang nói có viền vàng.

### Cảnh 10 · Làm mẫu trong Rider (10:20 – 13:20)

**Màn hình:** Mô phỏng Rider, 6 bước "Bước N/6":

1. Mở Program.cs, Ctrl + A, Delete.
2. Gõ `int a = 17, b = 5;` và 5 lệnh in `a + b`, `a - b`, `a * b`, `a / b`, `a % b` dạng `$"{a} + {b} = {a + b}"`.
3. Bấm Shift + F10: khung Run hiện 5 dòng.
4. Gõ `double tb = a / b;` và in `tb`: khung Run hiện 3, không phải 3.4.
5. Cố ý gõ `int kq = 17.0 / 5;`: Rider gạch đỏ; rê chuột thấy thông báo không chuyển double sang int. Xóa dòng này.
6. Sửa thành `double tb = (double)a / b;`, chạy lại: 3.4.

**Lời thoại:**

> Bây giờ mình làm trong Rider.
>
> Bước một: mở Program chấm xi ét, Control cộng A rồi Delete.
>
> Bước hai: tạo hai biến a bằng 17, b bằng 5 trên cùng một dòng. Rồi viết năm lệnh in, dùng dấu đô la để in cả phép tính lẫn kết quả, ví dụ: ngoặc nhọn a, dấu cộng, ngoặc nhọn b, dấu bằng, ngoặc nhọn a cộng b.
>
> Bước ba: bấm Shift cộng F10. Khung Run hiện năm dòng, từ phép cộng tới phép chia lấy dư.
>
> Bước bốn: mình tạo biến double tb bằng a chia b, và in tb. Kết quả là 3, không phải 3 chấm 4. Dù biến tb là double, phép chia a cho b đã được tính xong trước, giữa hai số int, nên phần lẻ đã mất từ trước khi cất vào hộp.
>
> Bước năm: mình cố ý gõ int kq bằng 17 chấm 0 chia 5. Rider gạch đỏ, báo không thể chuyển double sang int. Mình xóa dòng này đi.
>
> Bước sáu: sửa dòng tb thành double trong ngoặc, a, chia b. Chạy lại, kết quả là 3 chấm 4, hoặc 3 phẩy 4 nếu máy bạn đặt vùng Việt Nam.

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào khung Run ở bước 3 và 4, đường gạch đỏ ở bước 5, phần "(double)" ở bước 6. Phím tắt hiện thành biểu tượng phím.

### Cảnh 11 · Bài tập 3.1 và 3.2 (13:20 – 14:20)

**Màn hình:**

- Bài tập 3.1 "Máy tính mini": cho `a = 20`, `b = 6`, in đúng mẫu:

```text
20 + 6 = 26
20 - 6 = 14
20 * 6 = 120
20 / 6 = 3
20 % 6 = 2
```

- Bài tập 3.2 "Bẫy chia số nguyên": giá trị của avg là bao nhiêu?

```csharp
int total = 7;
int count = 2;
double avg = total / count;
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải của từng bài tập trên dashboard".

**Lời thoại:**

> Giờ đến bài tập. Bài tập 3.1: cho a bằng 20, b bằng 6, in ra năm dòng tổng, hiệu, tích, thương nguyên và số dư, đúng như mẫu trên màn hình. Bài tập 3.2: đọc ba dòng code và cho biết biến avg bằng bao nhiêu, chọn một trong bốn đáp án.
>
> Video không giải hai bài này. Bạn tạm dừng và tự làm. Cần xem lời giải thì bấm nút Bài giải bên cạnh từng bài tập trên dashboard.

**Hiệu ứng:** Hai đề hiện lần lượt, không có lời giải. Cuối cảnh hiện "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết (14:20 – 15:00)

**Màn hình:** Thẻ tóm tắt:

- + - * / % (% là chia lấy dư)
- int / int bỏ phần lẻ → ép (double)
- * / % trước, + - sau, ( ) khi cần
- n % 10 chữ số cuối · n / 10 bỏ chữ số cuối

Bên dưới: "Bài về nhà: 3.3 Đổi giây sang giờ:phút:giây (nhiệm vụ bắt buộc) · 3.4 Tổng chữ số".

**Lời thoại:**

> Tóm lại, có năm toán tử: cộng, trừ, nhân, chia và chia lấy dư. Chia hai số nguyên thì mất phần lẻ, muốn giữ thì ép một vế sang double. Nhân chia tính trước, cộng trừ tính sau, và cứ thêm ngoặc khi cần. Sau hai bài tập, bạn làm bài về nhà 3.3 và 3.4. Bài 3.3 là nhiệm vụ bắt buộc của Level 3. Hẹn gặp bạn ở bài sau: gán kết hợp, tăng giảm và thư viện Math.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| int | in |
| double | đấp bồ |
| total | tâu tồ |
| count | cao |
| avg | a vê giê |
| soBan | số bản |
| True | Tru |

## Thông tin dựng video

- The one message: "% la chia lay du; int / int bo phan le, muon giu thi ep (double)."
- Thư mục: `kich-ban/Level 03 - Bai hoc 1 - Toan tu so hoc`
