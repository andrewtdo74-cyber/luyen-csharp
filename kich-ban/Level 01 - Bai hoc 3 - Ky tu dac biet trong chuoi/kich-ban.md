# Kịch bản video – Level 1 · Bài học 3: Ký tự đặc biệt trong chuỗi

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 1 · Ký tự đặc biệt trong chuỗi (mã `t1c`) |
| Người xem | Đã biết WriteLine, Write |
| Mục tiêu sau video | In được xuống dòng \n, tab \t, dấu nháy kép \", dấu \\ ; biết cách dùng @ cho đường dẫn |
| Thời lượng ước tính | khoảng 14 phút |
| Bài tập cuối video | Bài tập 1.4 "Vẽ khung bằng ký tự"; bài về nhà 1.10 (nhiệm vụ bắt buộc), 1.11 |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 1 · Bài 3", tiêu đề "Ký tự đặc biệt trong chuỗi". Mục tiêu:

- Xuống dòng ngay giữa một chuỗi
- In dấu nháy kép và dấu \
- Viết đường dẫn thư mục Windows

**Lời thoại:**

> Chào bạn, đây là bài cuối của Level 1. Đến giờ, bạn in được những câu chữ bình thường. Nhưng có vài ký tự không thể gõ thẳng vào giữa hai dấu nháy kép, ví dụ chính dấu nháy kép, hoặc dấu gạch chéo ngược trong đường dẫn thư mục. Hôm nay mình học cách in những ký tự đặc biệt đó.

**Hiệu ứng:** Logo mờ vào; ba mục tiêu hiện lần lượt; ký tự " và \ được tô vàng.

### Cảnh 2 · Nhắc lại bài trước (00:35 – 01:20)

**Màn hình:**

```csharp
Console.Write("Xin ");
Console.WriteLine("chao");
```

**Lời thoại:**

> Ở bài trước, bạn đã biết Write in xong thì ở lại cùng dòng, còn WriteLine in xong thì xuống dòng. Mỗi lệnh xuống dòng tối đa một lần, ở cuối. Hôm nay bạn sẽ thấy một cách xuống dòng khác: ngay ở giữa một chuỗi chữ.

**Hiệu ứng:** Cây bút vàng di chuyển như ở bài trước: đứng sau "Xin ", rồi xuống dòng sau "chao".

### Cảnh 3 · Đặt vấn đề (01:20 – 02:10)

**Màn hình:** Hai yêu cầu cần in:

```text
Anh ay noi "Hello"
C:\Users\Andrew
```

Bên dưới là thử viết thẳng, bị gạch đỏ:

```csharp
Console.WriteLine("Anh ay noi "Hello"");
```

**Lời thoại:**

> Giả sử bạn cần in câu: Anh ấy nói, mở nháy kép, Hello, đóng nháy kép. Nếu gõ thẳng như dòng code bên dưới, Rider sẽ gạch đỏ ngay. Vì sao? Vì máy hiểu dấu nháy kép là chỗ bắt đầu và kết thúc chuỗi. Gặp dấu nháy kép thứ hai trước chữ Hello, máy tưởng chuỗi đã kết thúc ở đó, và phần còn lại trở thành thứ nó không hiểu.
>
> Đường dẫn thư mục trên Windows cũng có vấn đề tương tự với dấu gạch chéo ngược.

**Hiệu ứng:** Trong dòng code sai, dấu nháy kép thứ hai được khoanh đỏ, phần sau nó chuyển màu lạ, có nhãn "máy tưởng chuỗi kết thúc ở đây".

### Cảnh 4 · Dấu \ và escape sequence (02:10 – 03:50)

**Màn hình:** Bảng:

| Viết trong chuỗi | In ra |
|---|---|
| \n | xuống dòng |
| \t | một khoảng tab |
| \" | dấu nháy kép " |
| \\ | một dấu \ |

**Lời thoại:**

> Cách giải quyết là dùng dấu gạch chéo ngược. Trong chuỗi, dấu gạch chéo ngược báo cho máy biết: ký tự ngay sau tôi là ký tự đặc biệt, đừng hiểu theo nghĩa bình thường. Cặp hai ký tự này có tên tiếng Anh là escape sequence.
>
> Gạch chéo ngược và chữ n nghĩa là xuống dòng; chữ n là viết tắt của new line, dòng mới. Gạch chéo ngược và chữ t nghĩa là một khoảng tab, một khoảng trắng rộng, hay dùng để căn thẳng cột. Gạch chéo ngược và dấu nháy kép nghĩa là in ra chính dấu nháy kép, chứ không kết thúc chuỗi. Và hai dấu gạch chéo ngược liền nhau nghĩa là in ra một dấu gạch chéo ngược.
>
> Hãy nhớ: trên màn hình, mỗi cặp này chỉ hiện thành một ký tự, hoặc một lần xuống dòng.

**Hiệu ứng:** Dấu \ trong mỗi dòng bảng tô vàng, có nhãn "ký tự sau là đặc biệt". Mỗi dòng bảng có minh họa nhỏ: mũi tên xuống dòng, khoảng tab, dấu nháy, dấu \.

### Cảnh 5 · Đoán trước (03:50 – 04:40)

**Màn hình:**

```csharp
Console.WriteLine("Dong 1\nDong 2");
Console.WriteLine("Ten:\tAndrew");
Console.WriteLine("Anh ay noi \"Hello\"");
Console.WriteLine("C:\\Users\\Andrew");
```

Khung kết quả trống, đếm ngược 5 giây.

**Lời thoại:**

> Bốn dòng code này dùng đủ bốn ký tự đặc biệt. Bạn thử đoán: màn hình sẽ hiện ra mấy dòng, và từng dòng trông thế nào? Tạm dừng và viết ra giấy nhé. [dừng 5 giây]

**Hiệu ứng:** Các cặp \n, \t, \", \\ nhấp nháy vàng trong lúc đếm ngược.

### Cảnh 6 · Giải thích từng dòng (04:40 – 06:30)

**Màn hình:** Kết quả hiện dần:

```text
Dong 1
Dong 2
Ten:	Andrew
Anh ay noi "Hello"
C:\Users\Andrew
```

**Lời thoại:**

> Mình đi từng dòng. Lệnh một in "Dòng 1", gặp gạch chéo ngược n thì xuống dòng ngay giữa chuỗi, rồi in tiếp "Dòng 2". Vậy một lệnh WriteLine này cho ra hai dòng.
>
> Lệnh hai in "Tên" và dấu hai chấm, gặp gạch chéo ngược t thì chèn một khoảng tab, rồi in "Andrew".
>
> Lệnh ba in câu "Anh ấy nói", và hai chỗ gạch chéo ngược nháy kép được in thành hai dấu nháy kép bao quanh chữ Hello. Chuỗi chỉ thật sự kết thúc ở dấu nháy kép cuối cùng, không có gạch chéo ngược đứng trước.
>
> Lệnh bốn có hai cặp gạch chéo ngược đôi, mỗi cặp in ra một dấu gạch chéo ngược. Kết quả là đường dẫn C, hai chấm, gạch chéo ngược, Users, gạch chéo ngược, Andrew.
>
> Tổng cộng bốn lệnh cho ra năm dòng, vì lệnh đầu có thêm một lần xuống dòng ở giữa.

**Hiệu ứng:** Dòng code đang giảng sáng lên; mỗi cặp ký tự đặc biệt "biến hình" thành ký tự in ra tương ứng (cặp \" co lại thành ", cặp \\ co lại thành \).

### Cảnh 7 · Cách khác cho đường dẫn: dấu @ (06:30 – 07:40)

**Màn hình:**

```csharp
Console.WriteLine("C:\\Users\\Andrew");
Console.WriteLine(@"C:\Users\Andrew");
```

Cả hai cho kết quả `C:\Users\Andrew`.

**Lời thoại:**

> Với đường dẫn có nhiều dấu gạch chéo ngược, viết đôi từng dấu khá mệt và dễ sót. C Sharp có một cách khác: đặt ký tự a còng ngay trước dấu nháy kép mở. Khi có a còng, dấu gạch chéo ngược trong chuỗi được in nguyên, không còn là ký tự đặc biệt nữa. Hai dòng code trên cho ra cùng một kết quả. Bạn dùng cách nào cũng được; với đường dẫn thì cách a còng dễ đọc hơn.

**Hiệu ứng:** Ký tự @ tô vàng; các dấu \\ ở dòng 1 lần lượt gộp thành \ ở dòng 2. Dấu "=" giữa hai kết quả.

### Cảnh 8 · Thử thay đổi (07:40 – 08:50)

**Màn hình:** Bỏ một dấu \ trong đường dẫn:

```csharp
Console.WriteLine("C:\Users\Andrew");
```

Rider gạch đỏ ở `\U`. Sau đó, ví dụ thứ hai: một lệnh in 3 dòng:

```csharp
Console.WriteLine("A\nB\nC");
```

**Lời thoại:**

> Thử thay đổi thứ nhất: bỏ bớt một dấu gạch chéo ngược, chỉ còn một dấu trước chữ U. Bạn đoán xem chuyện gì xảy ra? [dừng 3 giây] Rider gạch đỏ. Vì máy coi gạch chéo ngược U là đầu một ký tự đặc biệt, nhưng phần phía sau không đúng định dạng nó mong đợi. Với các chữ khác, đôi khi không báo lỗi mà in ra kết quả lạ, càng khó phát hiện hơn. Vì vậy, thấy dấu gạch chéo ngược trong chuỗi, hãy luôn kiểm tra.
>
> Thử thay đổi thứ hai: dùng một lệnh WriteLine duy nhất để in ba dòng A, B, C. Bạn chỉ cần chèn gạch chéo ngược n giữa các chữ.

**Hiệu ứng:** Đường gạch đỏ dưới `\U`, khung đỏ nhấp nháy. Ví dụ thứ hai: mỗi \n biến thành mũi tên xuống dòng, kết quả hiện 3 dòng.

### Cảnh 9 · Ba lỗi hay gặp (08:50 – 09:50)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| Gạch đỏ sau dấu nháy kép giữa câu | Nháy kép bên trong chuỗi phải viết \" |
| Đường dẫn lỗi hoặc in ra lạ | Dấu \ phải viết \\, hoặc dùng @ trước chuỗi |
| Gõ /n thay vì \n | Xuống dòng là gạch chéo ngược \, không phải gạch chéo xuôi / |

**Lời thoại:**

> Ba lỗi hay gặp. Thứ nhất, Rider gạch đỏ ngay sau một dấu nháy kép giữa câu: dấu nháy kép bên trong chuỗi phải có gạch chéo ngược đứng trước. Thứ hai, đường dẫn bị lỗi hoặc in ra lạ: dấu gạch chéo ngược phải viết đôi, hoặc dùng a còng trước chuỗi. Thứ ba, gõ nhầm gạch chéo xuôi n thay cho gạch chéo ngược n. Gạch chéo xuôi không phải ký tự đặc biệt, nên máy sẽ in nguyên hai ký tự đó ra màn hình.

**Hiệu ứng:** Mỗi thẻ lật ra khi giọng đọc tới; ở thẻ 3, dấu / và \ đặt cạnh nhau, \ có dấu tích.

### Cảnh 10 · Làm mẫu trong Rider (09:50 – 12:40)

**Màn hình:** Mô phỏng Rider, 6 bước "Bước N/6":

1. Mở Program.cs, Ctrl + A, Delete.
2. Gõ `Console.WriteLine("Dong 1\nDong 2");` — Rider tô màu khác cho `\n`.
3. Gõ dòng tab và dòng nháy kép: `"Ten:\tAndrew"`, `"Anh ay noi \"Hello\""`.
4. Gõ dòng đường dẫn bằng @: `@"C:\Users\Andrew"`; bấm Shift + F10, khung Run hiện kết quả.
5. Cố ý xóa dấu \ trước nháy kép đầu tiên của Hello: Rider gạch đỏ phần sau.
6. Gõ lại dấu \: hết gạch đỏ; chạy lại đúng.

**Lời thoại:**

> Bây giờ mình làm trong Rider, bạn làm theo nhé.
>
> Bước một: mở Program chấm xi ét, Control cộng A rồi Delete để xóa code cũ.
>
> Bước hai: gõ lệnh in "Dòng 1", gạch chéo ngược n, "Dòng 2". Để ý: Rider tô cặp gạch chéo ngược n bằng một màu khác hẳn phần chữ. Đó là Rider báo cho bạn biết đây là ký tự đặc biệt.
>
> Bước ba: gõ tiếp lệnh in "Tên", gạch chéo ngược t, "Andrew". Rồi lệnh in câu "Anh ấy nói", có hai cặp gạch chéo ngược nháy kép quanh chữ Hello.
>
> Bước bốn: gõ lệnh in đường dẫn, lần này dùng a còng trước dấu nháy kép, và viết đường dẫn với dấu gạch chéo ngược đơn. Bấm Shift cộng F10, khung Run hiện đúng kết quả.
>
> Bước năm: mình cố ý xóa dấu gạch chéo ngược đứng trước dấu nháy kép đầu tiên của chữ Hello. Rider gạch đỏ ngay, và phần chữ phía sau đổi màu, vì máy tưởng chuỗi đã kết thúc.
>
> Bước sáu: gõ lại dấu gạch chéo ngược, mọi thứ trở lại bình thường. Chạy lại, kết quả đúng.

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào các cặp ký tự đặc biệt được tô màu khác, ký tự @, khung Run, đường gạch đỏ. Phím tắt hiện thành biểu tượng phím.

### Cảnh 11 · Bài tập 1.4 (12:40 – 13:25)

**Màn hình:** Đề bài tập 1.4 "Vẽ khung bằng ký tự": dùng **một lệnh** Console.WriteLine duy nhất để in hình:

```text
*****
*   *
*****
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải của bài tập 1.4 trên dashboard".

**Lời thoại:**

> Giờ đến bài tập 1.4. Bạn dùng một lệnh Console chấm WriteLine duy nhất để in ra hình cái khung ba dòng như trên màn hình: dòng đầu năm dấu sao, dòng giữa một dấu sao, ba khoảng trắng, một dấu sao, và dòng cuối năm dấu sao.
>
> Video không giải bài này. Bạn tạm dừng và tự làm nhé. Nếu cần xem lời giải, bấm nút Bài giải ngay bên cạnh bài tập trên dashboard.

**Hiệu ứng:** Đề bài giữ yên, không có code. Cuối cảnh hiện "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết Level 1 (13:25 – 14:05)

**Màn hình:** Thẻ tóm tắt:

- \n xuống dòng · \t tab · \" nháy kép · \\ dấu \
- @ trước chuỗi: \ được in nguyên

Bên dưới: "Bài về nhà: 1.10 Đường dẫn và trích dẫn (nhiệm vụ bắt buộc) · 1.11 Đọc code: có mấy dòng?"

**Lời thoại:**

> Tóm lại: gạch chéo ngược n để xuống dòng, gạch chéo ngược t để chèn tab, gạch chéo ngược nháy kép để in dấu nháy kép, hai gạch chéo ngược để in một dấu gạch chéo ngược, và a còng trước chuỗi để in đường dẫn cho dễ.
>
> Sau bài tập 1.4, bạn mở tab Bài về nhà để làm bài 1.10 và 1.11. Bài 1.10 là nhiệm vụ bắt buộc: tự làm được bài này là bạn mở khóa Level 2. Phần về nhà không có trợ giúp sẵn; nếu xem Bài giải thì bài đó tính 0 điểm. Hẹn gặp bạn ở Level 2: biến và kiểu dữ liệu.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây; huy hiệu "Level 1" bật lên; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| escape sequence | ít xkếp xi quần |
| new line | niu lai |
| Users | Diu dơ |
| Hello | Hé lô |
| Andrew | En đru |

## Thông tin dựng video

- The one message: "Dau \\ bao ky tu sau la dac biet: \\n xuong dong, \\\" nhay kep, \\\\ dau \\."
- Thư mục: `kich-ban/Level 01 - Bai hoc 3 - Ky tu dac biet trong chuoi`
