# Kịch bản video – Level 3 · Bài học 2: Gán kết hợp, ++/-- và Math

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 3 · Gán kết hợp, ++/-- và Math (mã `t3b`) |
| Người xem | Đã biết + - * / %, bẫy chia số nguyên |
| Mục tiêu sau video | Dùng += -= *= /= %=; dùng ++ và --; gọi Math.Sqrt, Math.Pow, Math.Abs, Math.Round, Math.Max, Math.Min |
| Thời lượng ước tính | khoảng 14 phút |
| Bài tập cuối video | Bài tập 3.5 "Định lý Pytago"; bài về nhà 3.6 |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 3 · Bài 2", tiêu đề "Gán kết hợp, ++/-- và Math". Mục tiêu:

- Viết phép tính trên biến gọn hơn
- Tăng, giảm 1 nhanh
- Dùng các hàm toán có sẵn

**Lời thoại:**

> Chào bạn. Ở bài trước, bạn đã dùng năm toán tử số học. Hôm nay mình học ba công cụ giúp code gọn hơn và mạnh hơn: cách viết tắt khi cập nhật biến, cách tăng giảm một đơn vị, và thư viện Math với các hàm toán học có sẵn như căn bậc hai và lũy thừa.

**Hiệu ứng:** Logo mờ vào; ba mục tiêu hiện lần lượt.

### Cảnh 2 · Nhắc lại bài trước (00:35 – 01:15)

**Màn hình:**

```csharp
int a = 17, b = 5;
Console.WriteLine(a / b);           // 3
Console.WriteLine((double)a / b);   // 3.4
```

**Lời thoại:**

> Nhắc lại bài trước: chia hai số nguyên thì bỏ phần lẻ, nên 17 chia 5 ra 3. Muốn ra 3 chấm 4 thì ép một vế sang double. Còn dấu phần trăm là chia lấy dư. Hôm nay mình sẽ dùng các phép tính này để thay đổi giá trị của biến.

**Hiệu ứng:** Hai kết quả 3 và 3.4 đặt cạnh nhau.

### Cảnh 3 · Đặt vấn đề (01:15 – 02:00)

**Màn hình:**

```csharp
int diem = 10;
diem = diem + 5;
```

Bong bóng: "diem bằng diem cộng 5? Toán học đâu có vậy!"

**Lời thoại:**

> Hãy nhìn dòng thứ hai: diem bằng diem cộng 5. Trong toán học, câu này vô lý, vì không số nào bằng chính nó cộng 5. Nhưng trong lập trình, nó hoàn toàn hợp lý. Vì sao? Và có cách nào viết ngắn hơn không, khi việc cộng thêm vào biến xảy ra rất thường xuyên?

**Hiệu ứng:** Bong bóng nghi vấn nổ ra; dấu "=" phóng to có nhãn "cất vào, không phải bằng nhau".

### Cảnh 4 · Gán kết hợp (02:00 – 03:45)

**Màn hình:**

```csharp
int x = 10;
x += 5;   // x = x + 5  -> 15
x -= 3;   // x = x - 3  -> 12
x *= 2;   // x = x * 2  -> 24
x /= 4;   // x = x / 4  -> 6
```

**Lời thoại:**

> Nhớ lại: dấu bằng nghĩa là cất vào. Máy luôn tính vế phải trước, rồi mới cất kết quả vào biến ở vế trái. diem bằng diem cộng 5 nghĩa là: lấy giá trị hiện tại của diem, cộng thêm 5, rồi cất lại vào chính hộp diem. Từ 10 thành 15.
>
> Vì việc này rất phổ biến, C Sharp có cách viết tắt: x cộng bằng 5. Nó y hệt x bằng x cộng 5. Tương tự với trừ bằng, nhân bằng, chia bằng, và cả phần trăm bằng.
>
> Theo dõi đoạn code trên màn hình: x bắt đầu là 10. Cộng bằng 5 thành 15. Trừ bằng 3 thành 12. Nhân bằng 2 thành 24. Chia bằng 4 thành 6.

**Hiệu ứng:** Mỗi dòng sáng lên; hộp x đổi giá trị theo; chú thích dạng dài hiện mờ cạnh dạng tắt.

### Cảnh 5 · Đoán trước (03:45 – 04:30)

**Màn hình:**

```csharp
int x = 4;
x += 6;
x *= 2;
x--;
```

Đếm ngược 5 giây.

**Lời thoại:**

> Bạn thử đoán: sau bốn dòng này, x bằng bao nhiêu? Dòng cuối có hai dấu trừ liền nhau, mình chưa giải thích, bạn cứ đoán theo cảm nhận. [dừng 5 giây]

**Hiệu ứng:** Dòng `x--;` nhấp nháy.

### Cảnh 6 · Tăng giảm một: ++ và -- (04:30 – 05:50)

**Màn hình:** Bảng theo dõi:

| Sau dòng | x |
|---|---|
| int x = 4; | 4 |
| x += 6; | 10 |
| x *= 2; | 20 |
| x--; | 19 |

**Lời thoại:**

> Kết quả là 19. Mình theo dõi từng dòng: x bắt đầu là 4, cộng bằng 6 thành 10, nhân bằng 2 thành 20.
>
> Dòng cuối, x trừ trừ, nghĩa là giảm x đi đúng 1 đơn vị. 20 giảm 1 còn 19. Ngược lại, x cộng cộng nghĩa là tăng x thêm 1.
>
> Tăng giảm 1 là việc cực kỳ phổ biến, ví dụ đếm số lượt, đếm số sách còn lại. Ở Level 6 về vòng lặp, bạn sẽ gặp cộng cộng gần như ở mọi chương trình.

**Hiệu ứng:** Bảng điền từng dòng. Ở dòng `x--`, hộp x có mũi tên "-1".

### Cảnh 7 · Thư viện Math (05:50 – 07:40)

**Màn hình:**

```csharp
Math.Sqrt(16)        // 4    can bac hai
Math.Pow(2, 10)      // 1024 luy thua
Math.Abs(-7)         // 7    tri tuyet doi
Math.Round(3.456, 2) // 3.46 lam tron
Math.Max(3, 9)       // 9    so lon hon
Math.Min(3, 9)       // 3    so nho hon
```

**Lời thoại:**

> Với những phép toán phức tạp hơn, C Sharp có sẵn một hộp dụng cụ tên là Math. Bạn gọi một dụng cụ bằng cách viết Math, dấu chấm, tên dụng cụ, rồi đưa số vào trong ngoặc tròn. Mỗi dụng cụ như vậy gọi là một hàm, và nó trả lại cho bạn một kết quả.
>
> Math chấm Sqrt là căn bậc hai: căn của 16 là 4. Math chấm Pow là lũy thừa, nhận hai số: 2 mũ 10 bằng 1024. Math chấm Abs là trị tuyệt đối, bỏ dấu âm: âm 7 thành 7. Math chấm Round là làm tròn: số thứ hai trong ngoặc là số chữ số sau dấu chấm muốn giữ, 3 chấm 456 làm tròn 2 chữ số thành 3 chấm 46. Math chấm Max và Math chấm Min cho số lớn hơn và số nhỏ hơn trong hai số.
>
> Các hàm này thường trả về số double, nên bạn hãy cất kết quả vào biến double.

**Hiệu ứng:** Hộp dụng cụ "Math" mở ra; mỗi hàm là một dụng cụ bay ra khi được nhắc, số đầu vào đi vào và kết quả đi ra.

### Cảnh 8 · Thử thay đổi (07:40 – 08:50)

**Màn hình:**

```csharp
double canh = 5;
double dienTich = Math.Pow(canh, 2);
Console.WriteLine(dienTich);
```

**Lời thoại:**

> Thử kết hợp: tính diện tích hình vuông cạnh 5 bằng Math chấm Pow, cạnh mũ 2. Bạn đoán kết quả là bao nhiêu? [dừng 3 giây] Là 25. Giờ đổi cạnh thành 1 chấm 5 và chạy lại. Kết quả là 2 chấm 25. Thay số đầu vào, kết quả tự đổi theo, không cần sửa công thức.

**Hiệu ứng:** Số 5 đổi thành 1.5; kết quả cập nhật.

### Cảnh 9 · Ba lỗi hay gặp (08:50 – 09:50)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| Gõ math.sqrt báo lỗi | Viết hoa: Math.Sqrt |
| Cất Math.Sqrt vào int báo lỗi | Kết quả là double → dùng biến double |
| Viết 2^10 ra kết quả lạ | ^ không phải lũy thừa trong C#; dùng Math.Pow(2, 10) |

**Lời thoại:**

> Ba lỗi hay gặp. Thứ nhất, gõ math chấm sqrt viết thường: phải viết hoa chữ M và chữ S. Thứ hai, cất kết quả Math chấm Sqrt vào biến int: Rider báo lỗi vì kết quả là double. Thứ ba, viết 2 dấu mũ 10 để tính lũy thừa. Trong C Sharp, dấu mũ không phải lũy thừa mà là một phép toán khác, nên ra kết quả lạ mà không báo lỗi. Hãy dùng Math chấm Pow.

**Hiệu ứng:** Mỗi thẻ lật ra; ở thẻ 3, "2^10" ra số 8 kèm dấu X, "Math.Pow(2, 10)" ra 1024 kèm dấu tích.

### Cảnh 10 · Làm mẫu trong Rider (09:50 – 12:40)

**Màn hình:** Mô phỏng Rider, 6 bước "Bước N/6":

1. Mở Program.cs, Ctrl + A, Delete.
2. Gõ `int x = 10;` rồi `x += 5;`, `x *= 2;`, `x++;`, in x: 31.
3. Gõ `Math.` — Rider hiện danh sách các hàm của Math; gõ `Sq`, chọn Sqrt.
4. Gõ `double c = Math.Sqrt(16);` và `Console.WriteLine(c);`; chạy: 4.
5. Cố ý gõ `int r = Math.Sqrt(16);`: gạch đỏ; rê chuột thấy lỗi không chuyển double sang int.
6. Đổi `int` thành `double`; thêm `Console.WriteLine(Math.Round(3.456, 2));`; chạy: 3.46.

**Lời thoại:**

> Bây giờ mình làm trong Rider.
>
> Bước một: mở Program chấm xi ét, Control cộng A rồi Delete.
>
> Bước hai: tạo int x bằng 10. Viết x cộng bằng 5, x nhân bằng 2, x cộng cộng, rồi in x. Trước khi chạy, bạn tự tính: 10 cộng 5 là 15, nhân 2 là 30, tăng 1 là 31. Chạy lên, đúng 31.
>
> Bước ba: gõ Math rồi dấu chấm. Rider hiện danh sách tất cả các hàm có trong Math. Gõ thêm S, q, danh sách lọc còn Sqrt, bấm Enter để chọn.
>
> Bước bốn: viết double c bằng Math chấm Sqrt của 16, rồi in c. Chạy, ra 4.
>
> Bước năm: mình cố ý viết int r bằng Math chấm Sqrt của 16. Rider gạch đỏ, báo không thể chuyển double sang int, dù kết quả nhìn như số nguyên.
>
> Bước sáu: đổi int thành double, hết lỗi. Thêm một lệnh in Math chấm Round của 3 chấm 456, làm tròn 2 chữ số. Chạy, ra 3 chấm 46.

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào danh sách hàm của Math, khung Run, đường gạch đỏ. Phím tắt hiện thành biểu tượng phím.

### Cảnh 11 · Bài tập 3.5 (12:40 – 13:25)

**Màn hình:** Đề bài tập 3.5 "Định lý Pytago": cho hai cạnh góc vuông `a = 3`, `b = 4`. Công thức cạnh huyền c = √(a² + b²). Dùng Math.Sqrt và Math.Pow để tính, in:

```text
Canh huyen = 5
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải của bài tập 3.5 trên dashboard".

**Lời thoại:**

> Giờ đến bài tập 3.5. Cho hai cạnh góc vuông của tam giác vuông, a bằng 3 và b bằng 4. Cạnh huyền bằng căn bậc hai của a bình phương cộng b bình phương. Bạn dùng Math chấm Sqrt và Math chấm Pow để tính, rồi in ra đúng dòng "Cạnh huyền bằng 5".
>
> Video không giải bài này. Bạn tạm dừng và tự làm. Cần xem lời giải thì bấm nút Bài giải bên cạnh bài tập trên dashboard.

**Hiệu ứng:** Hình tam giác vuông với cạnh 3, 4 và cạnh huyền dấu hỏi; không có code. Cuối cảnh hiện "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết (13:25 – 14:00)

**Màn hình:** Thẻ tóm tắt:

- x += 5 nghĩa là x = x + 5
- x++ tăng 1 · x-- giảm 1
- Math.Sqrt, Math.Pow, Math.Abs, Math.Round, Math.Max, Math.Min

Bên dưới: "Bài về nhà: 3.6 Theo dấu biến".

**Lời thoại:**

> Tóm lại, x cộng bằng 5 là cách viết tắt của x bằng x cộng 5; cộng cộng tăng một, trừ trừ giảm một; và thư viện Math có sẵn các hàm căn, lũy thừa, trị tuyệt đối, làm tròn, lớn nhất, nhỏ nhất. Sau bài tập 3.5, bạn làm bài về nhà 3.6. Hẹn gặp bạn ở Level 4: nhập dữ liệu từ bàn phím.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| Math.Sqrt | Mát chấm Squa rút |
| Math.Pow | Mát chấm Pao |
| Math.Abs | Mát chấm Áp |
| Math.Round | Mát chấm Rao |
| Math.Max | Mát chấm Mác |
| Math.Min | Mát chấm Min |
| Math | Mát |
| Sqrt | Squa rút |
| Pow | Pao |
| Abs | Áp |
| Round | Rao |
| Max | Mác |
| diem | điểm |
| dienTich | diện tích |
| canh | cạnh |
| int | in |
| double | đấp bồ |

## Thông tin dựng video

- The one message: "x += 5 la x = x + 5; x++ tang 1; Math co san can, luy thua, lam tron."
- Thư mục: `kich-ban/Level 03 - Bai hoc 2 - Gan ket hop tang giam va Math`
