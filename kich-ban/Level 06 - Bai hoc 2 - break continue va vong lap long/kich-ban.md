# Kịch bản video – Level 6 · Bài học 2: break, continue và vòng lặp lồng

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 6 · break, continue và vòng lặp lồng (mã `t6b`) |
| Người xem | Đã biết for, while, do-while, cộng dồn |
| Mục tiêu sau video | Dùng break để thoát vòng lặp sớm; dùng continue để bỏ qua phần còn lại của một lượt; hiểu vòng lặp lồng: vòng ngoài chạy 1 lần thì vòng trong chạy hết |
| Thời lượng ước tính | khoảng 15 phút |
| Bài tập cuối video | Bài tập 6.6 "Số nguyên tố"; bài về nhà 6.7, 6.8 |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 6 · Bài 2", tiêu đề "break, continue và vòng lặp lồng". Mục tiêu:

- Thoát vòng lặp sớm
- Bỏ qua một lượt
- Vòng lặp nằm trong vòng lặp

**Lời thoại:**

> Chào bạn. Ở bài trước, vòng lặp luôn chạy đủ cho tới khi điều kiện sai. Hôm nay bạn sẽ điều khiển vòng lặp tinh tế hơn: thoát ra sớm khi đã tìm thấy thứ cần tìm, bỏ qua những lượt không cần làm, và đặt vòng lặp bên trong vòng lặp để vẽ hình hoặc tạo bảng.

**Hiệu ứng:** Logo mờ vào; ba mục tiêu hiện lần lượt.

### Cảnh 2 · Nhắc lại bài trước (00:35 – 01:15)

**Màn hình:**

```csharp
for (int i = 1; i <= 5; i++)
{
    Console.WriteLine($"Lan {i}");
}
```

Sơ đồ: khởi tạo → điều kiện? → khối lệnh → bước nhảy → điều kiện?

**Lời thoại:**

> Nhắc lại: vòng lặp for gồm khởi tạo, điều kiện, bước nhảy. Trước mỗi lượt, máy kiểm tra điều kiện; còn đúng thì chạy khối lệnh, rồi bước nhảy, rồi kiểm tra lại. Hôm nay mình thêm hai từ khóa để can thiệp vào vòng quay này từ bên trong khối lệnh.

**Hiệu ứng:** Sơ đồ vòng tròn quay một vòng.

### Cảnh 3 · Đặt vấn đề (01:15 – 02:00)

**Màn hình:** Bài toán: "Tìm ước đầu tiên của 91 trong các số từ 2 đến 90." Dãy số 2, 3, 4, 5, 6, 7… với số 7 tô vàng.

**Lời thoại:**

> Giả sử bạn tìm xem 91 có chia hết cho số nào từ 2 tới 90 không. Bạn thử 2, 3, 4, 5, 6, và tới 7 thì thấy 91 chia hết cho 7. Đến đây đã có câu trả lời, nhưng vòng for vẫn tiếp tục thử 8, 9, cho tới tận 90, lãng phí rất nhiều lượt. Mình cần một cách để nói: "tìm thấy rồi, dừng lại đi".

**Hiệu ứng:** Mũi tên đi qua dãy số, dừng ở 7 (đèn xanh), rồi các số sau 7 vẫn sáng lần lượt với nhãn "thừa".

### Cảnh 4 · break và continue (02:00 – 04:00)

**Màn hình:**

| Từ khóa | Làm gì |
|---|---|
| break | Thoát hẳn khỏi vòng lặp, chạy tiếp lệnh sau vòng |
| continue | Bỏ qua phần còn lại của lượt này, sang lượt kế tiếp |

Sơ đồ vòng tròn của for, có hai lối: "break" thoát ra ngoài, "continue" nhảy thẳng tới "bước nhảy".

**Lời thoại:**

> Từ khóa break nghĩa là "phá ra". Khi máy gặp break bên trong vòng lặp, nó thoát hẳn khỏi vòng lặp ngay lập tức, không kiểm tra điều kiện nữa, và chạy tiếp những lệnh nằm sau vòng lặp. Bạn đã gặp break trong switch; ở đây ý nghĩa tương tự.
>
> Từ khóa continue nghĩa là "tiếp tục". Khi gặp continue, máy bỏ qua những lệnh còn lại của lượt hiện tại, nhảy tới bước nhảy, rồi sang lượt kế tiếp. Vòng lặp không dừng, chỉ có lượt này bị cắt ngắn.
>
> Hình dung vòng lặp là một vòng chạy bộ quanh sân. break là rời khỏi sân về nhà. continue là đi tắt về vạch xuất phát để bắt đầu vòng mới.
>
> Hai từ khóa này hầu như luôn đặt bên trong một câu if, vì bạn chỉ muốn thoát hoặc bỏ qua khi một điều kiện nào đó xảy ra.

**Hiệu ứng:** Sơ đồ vòng tròn; một chấm vàng chạy theo vòng. Khi gặp "break", chấm vàng văng ra khỏi vòng. Khi gặp "continue", chấm vàng đi tắt tới "bước nhảy".

### Cảnh 5 · Đoán trước (04:00 – 04:45)

**Màn hình:**

```csharp
for (int i = 1; i <= 10; i++)
{
    if (i % 3 == 0) continue;
    if (i > 8) break;
    Console.Write(i + " ");
}
```

Đếm ngược 5 giây.

**Lời thoại:**

> Bạn thử đoán: vòng lặp này in ra những số nào? Có hai câu if: một câu dùng continue với số chia hết cho 3, một câu dùng break khi i lớn hơn 8. [dừng 5 giây]

**Hiệu ứng:** Hai dòng if nhấp nháy luân phiên.

### Cảnh 6 · Chạy từng lượt (04:45 – 06:30)

**Màn hình:** Kết quả: `1 2 4 5 7 8`. Bảng:

| i | i % 3 == 0? | i > 8? | Kết quả |
|---|---|---|---|
| 1, 2 | không | không | in |
| 3 | có | — | continue, bỏ qua |
| 4, 5 | không | không | in |
| 6 | có | — | continue |
| 7, 8 | không | không | in |
| 9 | có | — | continue |
| 10 | không | có | break |

**Lời thoại:**

> Kết quả là 1, 2, 4, 5, 7, 8. Mình đi từng lượt.
>
> i bằng 1 và 2: không chia hết cho 3, không lớn hơn 8, nên được in.
>
> i bằng 3: chia hết cho 3, gặp continue. Lệnh in phía dưới bị bỏ qua, máy sang lượt i bằng 4. Vì vậy số 3 không xuất hiện. Tương tự, 6 và 9 cũng bị bỏ qua.
>
> 4, 5, 7, 8 được in bình thường.
>
> i bằng 10: không chia hết cho 3, nên qua được câu if đầu. Nhưng 10 lớn hơn 8, gặp break, vòng lặp kết thúc ngay. Số 10 không được in.
>
> Để ý thứ tự hai câu if: với i bằng 9, continue chạy trước, nên câu if có break chưa kịp được xét.

**Hiệu ứng:** Bảng điền từng dòng đồng bộ với khung kết quả. Các số 3, 6, 9 hiện mờ rồi biến mất kèm nhãn "continue"; ở 10, biểu tượng cửa thoát "break".

### Cảnh 7 · Vòng lặp lồng (06:30 – 08:30)

**Màn hình:**

```csharp
for (int row = 1; row <= 3; row++)
{
    for (int col = 1; col <= row; col++)
        Console.Write("*");
    Console.WriteLine();
}
```

Kết quả:

```text
*
**
***
```

**Lời thoại:**

> Phần thứ hai của bài: vòng lặp lồng, tức là một vòng lặp nằm bên trong một vòng lặp khác.
>
> Quy tắc chỉ có một: vòng ngoài chạy một lượt thì vòng trong chạy hết từ đầu tới cuối.
>
> Ví dụ trên màn hình vẽ một tam giác bằng dấu sao. Vòng ngoài dùng biến row, nghĩa là hàng, chạy từ 1 tới 3. Vòng trong dùng biến col, nghĩa là cột, chạy từ 1 tới row.
>
> Khi row bằng 1, vòng trong chạy một lượt, in một dấu sao. Sau đó lệnh WriteLine rỗng xuống dòng. Khi row bằng 2, vòng trong chạy hai lượt, in hai dấu sao, rồi xuống dòng. Khi row bằng 3, in ba dấu sao.
>
> Để ý: lệnh WriteLine rỗng nằm trong vòng ngoài nhưng ngoài vòng trong, nên mỗi hàng xuống dòng đúng một lần.

**Hiệu ứng:** Hai vòng tròn lồng nhau: vòng ngoài to (row), vòng trong nhỏ (col). Vòng ngoài nhích một nấc thì vòng trong quay hết. Kết quả vẽ dần từng dấu sao. Lệnh `Console.WriteLine();` có nhãn "xuống dòng sau mỗi hàng".

### Cảnh 8 · Thử thay đổi (08:30 – 09:30)

**Màn hình:** Đổi `col <= row` thành `col <= 3`:

```csharp
for (int row = 1; row <= 3; row++)
{
    for (int col = 1; col <= 3; col++)
        Console.Write("*");
    Console.WriteLine();
}
```

**Lời thoại:**

> Thử đổi điều kiện vòng trong thành col nhỏ hơn hoặc bằng 3. Bạn đoán hình vẽ thay đổi thế nào? [dừng 3 giây] Mỗi hàng giờ có đúng ba dấu sao, thành một hình vuông ba nhân ba. Vì vòng trong không còn phụ thuộc vào row nữa. Tổng cộng lệnh in dấu sao chạy ba nhân ba, bằng chín lần.

**Hiệu ứng:** Tam giác biến thành hình vuông; bộ đếm "9 lần" hiện ở góc.

### Cảnh 9 · Ba lỗi hay gặp (09:30 – 10:30)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| break chỉ thoát vòng trong | break chỉ thoát vòng lặp gần nhất chứa nó |
| Hình vẽ nằm hết trên một dòng | WriteLine() đặt sai chỗ (trong vòng trong hoặc thiếu) |
| Vòng while + continue chạy mãi | continue nhảy qua lệnh tăng biến đếm |

**Lời thoại:**

> Ba lỗi hay gặp. Thứ nhất, break trong vòng lặp lồng chỉ thoát vòng lặp gần nhất chứa nó, tức vòng trong; vòng ngoài vẫn chạy tiếp. Thứ hai, hình vẽ nằm hết trên một dòng hoặc mỗi dấu sao một dòng: kiểm tra lệnh xuống dòng có nằm đúng giữa hai vòng không. Thứ ba, dùng continue trong while mà chương trình chạy mãi: continue đã nhảy qua dòng tăng biến đếm nằm phía dưới, nên biến không bao giờ thay đổi.

**Hiệu ứng:** Mỗi thẻ lật ra; ở thẻ 1, mũi tên break chỉ văng ra vòng tròn nhỏ, vòng tròn lớn vẫn quay.

### Cảnh 10 · Làm mẫu trong Rider (10:30 – 13:30)

**Màn hình:** Mô phỏng Rider, 6 bước "Bước N/6":

1. Mở Program.cs, Ctrl + A, Delete.
2. Gõ vòng for 1–10 có `continue` và `break` như cảnh 5. Chạy: `1 2 4 5 7 8`.
3. Đặt điểm dừng (breakpoint): bấm vào lề trái cạnh dòng `Console.Write`, hiện chấm đỏ. Bấm Debug (con bọ) và bấm F8 vài lần, quan sát giá trị i trong khung Debug.
4. Gỡ breakpoint. Viết vòng lặp lồng vẽ tam giác 3 hàng. Chạy: tam giác.
5. Cố ý chuyển `Console.WriteLine();` vào trong vòng trong: mỗi dấu sao một dòng. Đưa lại ra ngoài.
6. Đổi `row <= 3` thành `row <= 5`, chạy: tam giác 5 hàng.

**Lời thoại:**

> Bây giờ mình làm trong Rider.
>
> Bước một: mở Program chấm xi ét, Control cộng A rồi Delete.
>
> Bước hai: viết vòng for từ 1 tới 10 có hai câu if, một với continue và một với break, như ví dụ. Chạy: 1, 2, 4, 5, 7, 8.
>
> Bước ba: mình giới thiệu một công cụ rất hữu ích để xem vòng lặp chạy từng lượt. Bấm chuột vào lề trái, cạnh dòng Console chấm Write, sẽ hiện một chấm đỏ. Đó là điểm dừng, tiếng Anh là breakpoint. Bấm nút hình con bọ để chạy ở chế độ Debug. Chương trình dừng ngay tại chấm đỏ, và khung Debug ở dưới cho bạn thấy giá trị hiện tại của i. Bấm F8 để chạy từng dòng một, bạn sẽ thấy rõ lúc nào continue nhảy qua lệnh in. Đây chính là bảng theo dõi, nhưng do Rider làm giúp.
>
> Bước bốn: bấm lại vào chấm đỏ để gỡ nó. Viết vòng lặp lồng vẽ tam giác ba hàng. Chạy: tam giác dấu sao.
>
> Bước năm: mình cố ý chuyển lệnh xuống dòng vào bên trong vòng trong. Chạy lại: mỗi dấu sao nằm một dòng riêng, tổng cộng sáu dòng. Mình đưa lệnh đó lại ra ngoài vòng trong.
>
> Bước sáu: đổi row nhỏ hơn hoặc bằng 3 thành 5. Chạy: tam giác năm hàng. Chỉ đổi một con số, hình vẽ to ra.

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào chấm đỏ breakpoint, nút con bọ Debug, khung Debug với giá trị i đổi theo mỗi lần bấm F8. Phím F8 hiện thành biểu tượng phím. Ở bước 5, khung Run hiện 6 dòng một dấu sao, kèm nhãn "sai chỗ".

### Cảnh 11 · Bài tập 6.6 (13:30 – 14:15)

**Màn hình:** Đề bài tập 6.6 "Số nguyên tố": nhập n, kiểm tra n có phải số nguyên tố. Dùng `break` để dừng sớm khi tìm thấy ước.

```text
Nhap n: 29
29 la so nguyen to
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải của bài tập 6.6 trên dashboard".

**Lời thoại:**

> Giờ đến bài tập 6.6. Số nguyên tố là số lớn hơn 1, chỉ chia hết cho 1 và chính nó. Bạn nhập n, kiểm tra n có phải số nguyên tố không, và dùng break để dừng vòng lặp ngay khi tìm thấy một ước. In kết quả theo mẫu trên màn hình.
>
> Video không giải bài này. Bạn tạm dừng và tự làm. Cần xem lời giải thì bấm nút Bài giải bên cạnh bài tập trên dashboard.

**Hiệu ứng:** Đề bài giữ yên. Cuối cảnh hiện "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết Level 6 (14:15 – 14:55)

**Màn hình:** Thẻ tóm tắt:

- break: thoát hẳn vòng lặp gần nhất
- continue: bỏ phần còn lại của lượt, sang lượt kế
- Lồng: vòng ngoài 1 lượt → vòng trong chạy hết
- Breakpoint + F8: xem vòng lặp chạy từng dòng

Bên dưới: "Bài về nhà: 6.7 Tam giác sao · 6.8 Đếm số lần chạy".

**Lời thoại:**

> Tóm lại, break thoát hẳn vòng lặp, continue bỏ qua phần còn lại của lượt hiện tại. Với vòng lặp lồng, vòng ngoài chạy một lượt thì vòng trong chạy hết. Và khi bối rối, hãy đặt breakpoint rồi bấm F8 để xem từng bước. Sau bài tập 6.6, bạn làm bài về nhà 6.7 và 6.8. Hẹn gặp bạn ở Level 7: mảng.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| break | brếch |
| continue | con tin niu |
| breakpoint | brếch poi |
| Debug | Đi bấc |
| row | râu |
| col | côn |
| for | pho |
| while | oai |
| switch | xuýt |
| F8 | ép tám |

## Thông tin dựng video

- The one message: "break thoat vong lap, continue bo qua mot luot; vong ngoai 1 luot thi vong trong chay het."
- Thư mục: `kich-ban/Level 06 - Bai hoc 2 - break continue va vong lap long`
