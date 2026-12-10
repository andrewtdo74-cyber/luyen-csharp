# Kịch bản video – Level 13 · Bài học 1: try / catch / finally — bắt lỗi khi chạy

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 13 · try / catch / finally (mã `t13a`) |
| Người xem | Đã gặp crash: FormatException, IndexOutOfRangeException, DivideByZeroException |
| Mục tiêu sau video | Hiểu exception là lỗi khi chạy; bọc code bằng try; bắt đúng loại lỗi bằng catch; dùng nhiều catch; dùng finally; biết catch (Exception ex) và ex.Message |
| Thời lượng ước tính | khoảng 15 phút |
| Bài tập cuối video | Bài tập 13.1 "Chia an toàn"; bài về nhà 13.2, 13.3 |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 13 · Bài 1", tiêu đề "try / catch / finally". Mục tiêu:

- Hiểu lỗi khi chạy là gì
- Bắt lỗi để chương trình không sập
- Luôn dọn dẹp dù có lỗi hay không

**Lời thoại:**

> Chào bạn, chào mừng đến Level 13. Trong suốt khóa học, bạn đã gặp không ít lần chương trình dừng đột ngột với dòng chữ đỏ: nhập chữ thay vì số, chia cho 0, vượt chỉ số mảng. Hôm nay bạn học cách bắt những lỗi đó, để chương trình báo lỗi nhẹ nhàng và tiếp tục chạy, thay vì sập.

**Hiệu ứng:** Logo mờ vào; một chiếc lưới hứng một quả bóng đỏ đang rơi.

### Cảnh 2 · Nhắc lại những lần crash (00:35 – 01:20)

**Màn hình:** Ba khung Run có chữ đỏ:

```text
Unhandled exception. System.FormatException: ...
Unhandled exception. System.IndexOutOfRangeException: ...
Unhandled exception. System.DivideByZeroException: ...
```

**Lời thoại:**

> Nhớ lại: ở Level 4, int chấm Parse gặp chữ thì ném FormatException. Ở Level 7, truy cập ngoài mảng thì ném IndexOutOfRangeException. Và chia một số nguyên cho 0 thì ném DivideByZeroException. Lúc đó, mình né lỗi bằng TryParse hoặc kiểm tra điều kiện. Nhưng không phải lỗi nào cũng né trước được.

**Hiệu ứng:** Ba khung đỏ hiện lần lượt, mỗi khung rung nhẹ.

### Cảnh 3 · Đặt vấn đề (01:20 – 02:05)

**Màn hình:** Một chương trình tính toán dài 30 dòng; một lỗi ở dòng 12 làm cả chương trình dừng, 18 dòng sau không chạy, kể cả dòng "Cam on ban da su dung".

**Lời thoại:**

> Hãy tưởng tượng một chương trình dài, và một lỗi xảy ra ở giữa. Toàn bộ chương trình dừng lại, người dùng chỉ thấy chữ đỏ khó hiểu, các bước phía sau không bao giờ chạy. Mình muốn: nếu đoạn này lỗi, hãy báo cho người dùng một câu dễ hiểu, rồi tiếp tục phần còn lại. C Sharp làm được điều đó bằng try và catch.

**Hiệu ứng:** Mũi tên chạy dọc chương trình, dừng ở dòng 12 (đỏ); phần dưới mờ đi với nhãn "không bao giờ chạy".

### Cảnh 4 · Exception và cấu trúc try / catch / finally (02:05 – 04:00)

**Màn hình:**

```csharp
try
{
    // doan code co the loi
}
catch (FormatException)
{
    // chay khi gap FormatException
}
finally
{
    // luon chay
}
```

**Lời thoại:**

> Trước hết, exception là lỗi xảy ra khi đang chạy. Nó khác lỗi gạch đỏ lúc viết code: code gạch đỏ thì không chạy được, còn exception xảy ra khi code đã chạy, thường do dữ liệu bất ngờ.
>
> Cấu trúc bắt lỗi có ba khối. Khối try, nghĩa là "thử", bọc đoạn code có thể gây lỗi. Nếu lỗi xảy ra ở một dòng nào đó trong try, phần còn lại của try bị bỏ qua ngay.
>
> Khối catch, nghĩa là "bắt", có tên loại lỗi trong ngoặc tròn. Nó chỉ bắt đúng loại lỗi đó. Khi bắt được, máy chạy code trong catch thay vì làm sập chương trình.
>
> Khối finally, nghĩa là "cuối cùng", luôn chạy, dù có lỗi hay không. Rất hợp để dọn dẹp hoặc in thông báo kết thúc. finally không bắt buộc phải có.

**Hiệu ứng:** Ba khối tô ba màu: try (vùng thử), catch (lưới hứng có nhãn loại lỗi), finally (vạch đích luôn đi qua).

### Cảnh 5 · Đoán trước (04:00 – 04:45)

**Màn hình:**

```csharp
try
{
    Console.WriteLine("A");
    int n = int.Parse("abc");
    Console.WriteLine("B");
}
catch (FormatException)
{
    Console.WriteLine("C");
}
finally
{
    Console.WriteLine("D");
}
Console.WriteLine("E");
```

Đếm ngược 5 giây.

**Lời thoại:**

> Bạn thử đoán: trong năm chữ A, B, C, D, E, chữ nào được in, chữ nào bị bỏ qua? [dừng 5 giây]

**Hiệu ứng:** Năm lệnh in nhấp nháy lần lượt.

### Cảnh 6 · Giải thích từng bước (04:45 – 06:20)

**Màn hình:** Kết quả:

```text
A
C
D
E
```

**Lời thoại:**

> Kết quả là A, C, D, E. Chữ B bị bỏ qua.
>
> Máy vào try, in A. Dòng tiếp theo, int chấm Parse của "abc", ném ra FormatException. Ngay lập tức, phần còn lại của try bị bỏ qua, nên dòng in B không bao giờ chạy.
>
> Lỗi bay ra ngoài try và tìm khối catch phù hợp. catch FormatException khớp đúng loại lỗi, nên máy chạy nó, in C.
>
> Sau đó finally luôn chạy, in D. Và vì lỗi đã được bắt, chương trình không sập mà tiếp tục chạy bình thường, in E.

**Hiệu ứng:** Mũi tên đi qua A; tại int.Parse một quả bóng đỏ "FormatException" bật ra, nhảy qua dòng B (mờ), rơi vào lưới catch có nhãn trùng khớp; mũi tên tiếp tục qua finally và E.

### Cảnh 7 · Nhiều catch và catch (Exception ex) (06:20 – 08:00)

**Màn hình:**

```csharp
try
{
    int a = int.Parse(Console.ReadLine());
    int b = int.Parse(Console.ReadLine());
    Console.WriteLine(a / b);
}
catch (FormatException)
{
    Console.WriteLine("Phai nhap so nguyen");
}
catch (DivideByZeroException)
{
    Console.WriteLine("Khong chia duoc cho 0");
}
catch (Exception ex)
{
    Console.WriteLine($"Loi khac: {ex.Message}");
}
```

**Lời thoại:**

> Một đoạn code có thể gây nhiều loại lỗi. Bạn viết nhiều khối catch liên tiếp, mỗi khối một loại. Máy xét từ trên xuống và chạy khối đầu tiên khớp, giống else if.
>
> Khối cuối cùng bắt Exception, loại lỗi chung nhất. Mọi loại lỗi đều thuộc về Exception, nên khối này bắt tất cả những gì các khối trên chưa bắt. Biến ex chứa thông tin lỗi, và ex chấm Message là câu mô tả lỗi.
>
> Lưu ý: khối Exception chung phải đặt cuối cùng. Và chỉ dùng nó khi thật sự không biết trước loại lỗi; bắt đúng loại lỗi cụ thể giúp bạn báo cho người dùng câu dễ hiểu hơn.

**Hiệu ứng:** Ba tầng lưới xếp chồng: FormatException, DivideByZeroException, Exception (lưới to nhất ở dưới). Các quả bóng lỗi khác nhau rơi vào đúng tầng của mình.

### Cảnh 8 · Thử thay đổi (08:00 – 09:00)

**Màn hình:** Ví dụ cảnh 5, đổi `"abc"` thành `"12"`.

**Lời thoại:**

> Thử đổi chữ "abc" thành "12" trong ví dụ lúc nãy. Bạn đoán lần này chữ nào được in? [dừng 3 giây] A, B, D, E. Không có lỗi, nên try chạy hết, in cả B. Khối catch bị bỏ qua vì không có gì để bắt. Còn finally vẫn chạy, in D, đúng như tên gọi: luôn luôn chạy.

**Hiệu ứng:** Mũi tên chạy thẳng qua try không có bóng đỏ; lưới catch mờ đi; finally sáng lên.

### Cảnh 9 · Ba lỗi hay gặp (09:00 – 10:10)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| Có try/catch mà vẫn sập | catch bắt sai loại lỗi; đọc tên lỗi trong chữ đỏ |
| Gạch đỏ: a previous catch clause already catches | catch (Exception) đặt trước các catch cụ thể |
| Biến khai báo trong try không dùng được ở ngoài | Biến trong { } chỉ sống trong { }; khai báo trước try |

**Lời thoại:**

> Ba lỗi hay gặp. Thứ nhất, đã có try catch mà chương trình vẫn sập: khối catch bắt sai loại lỗi. Hãy đọc tên lỗi trong dòng chữ đỏ và viết đúng loại đó. Thứ hai, Rider báo một khối catch trước đó đã bắt rồi: bạn đặt catch Exception chung lên trước các catch cụ thể, nên các khối sau không bao giờ được chạy. Thứ ba, biến tạo bên trong try không dùng được bên ngoài: biến chỉ tồn tại trong cặp ngoặc nhọn của nó; hãy khai báo biến trước khối try.

**Hiệu ứng:** Mỗi thẻ lật ra khi giọng đọc tới; thẻ đang nói có viền vàng.

### Cảnh 10 · Làm mẫu trong Rider (10:10 – 13:20)

**Màn hình:** Mô phỏng Rider, 6 bước "Bước N/6":

1. Mở Program.cs, Ctrl + A, Delete.
2. Gõ hai dòng đọc a, b bằng int.Parse và `Console.WriteLine($"{a} / {b} = {a / b}");`. Chạy, nhập 10 và 0: crash DivideByZeroException.
3. Chọn 3 dòng code, bấm Ctrl + Alt + T (Surround With), chọn try / catch: Rider bọc sẵn.
4. Sửa catch thành `catch (DivideByZeroException)` in "Khong chia duoc cho 0". Chạy, nhập 10 và 0: in thông báo, không crash.
5. Chạy lại, nhập `abc`: vẫn crash FormatException (catch bắt sai loại). Thêm `catch (FormatException)` in "Phai nhap so nguyen".
6. Thêm `finally { Console.WriteLine("Ket thuc"); }`. Chạy 3 lần với 10/3, 10/0, abc: lần nào cũng in "Ket thuc".

**Lời thoại:**

> Bây giờ mình làm trong Rider.
>
> Bước một: mở Program chấm xi ét, Control cộng A rồi Delete.
>
> Bước hai: viết hai dòng đọc a và b bằng int chấm Parse, và một dòng in a chia b. Chạy, nhập 10 rồi 0. Chương trình crash với DivideByZeroException.
>
> Bước ba: chọn cả ba dòng code, bấm Control cộng Alt cộng T. Rider hiện menu bọc code; chọn try catch. Rider tự bọc ba dòng vào khối try và tạo sẵn khối catch.
>
> Bước bốn: sửa khối catch thành bắt DivideByZeroException, in "Không chia được cho 0". Chạy, nhập 10 và 0: chương trình in thông báo dễ hiểu và kết thúc bình thường.
>
> Bước năm: chạy lại, lần này nhập chữ abc. Chương trình vẫn crash, lần này là FormatException, vì khối catch hiện có chỉ bắt lỗi chia cho 0. Mình thêm một khối catch FormatException, in "Phải nhập số nguyên".
>
> Bước sáu: thêm khối finally in "Kết thúc". Chạy ba lần: 10 và 3, 10 và 0, rồi abc. Cả ba lần đều in "Kết thúc", dù có lỗi hay không.

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào khung Run với lỗi đỏ, menu Surround With, các khối catch, ba lần chạy đặt cạnh nhau. Phím Ctrl + Alt + T hiện thành biểu tượng phím.

### Cảnh 11 · Bài tập 13.1 (13:20 – 14:10)

**Màn hình:** Đề bài tập 13.1 "Chia an toàn": nhập hai số nguyên a và b, in `a / b = ...`. Dùng try/catch để: nhập chữ thì in `Phai nhap so nguyen`, chia cho 0 thì in `Khong chia duoc cho 0`. Chạy thử 3 lần: `10` và `3`, `10` và `0`, `abc` và `2`.

```text
a = 10
b = 0
Khong chia duoc cho 0
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải của bài tập 13.1 trên dashboard".

**Lời thoại:**

> Giờ đến bài tập 13.1. Bạn nhập hai số nguyên a và b, in kết quả a chia b. Dùng try catch để xử lý hai tình huống: nhập chữ thì in "Phải nhập số nguyên", chia cho 0 thì in "Không chia được cho 0". Chạy thử đủ ba trường hợp như đề bài ghi.
>
> Video không giải bài này. Bạn tạm dừng và tự làm. Cần xem lời giải thì bấm nút Bài giải bên cạnh bài tập trên dashboard.

**Hiệu ứng:** Đề bài giữ yên. Cuối cảnh hiện "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết (14:10 – 14:50)

**Màn hình:** Thẻ tóm tắt:

- Exception = lỗi khi đang chạy
- try: lỗi ở đâu thì phần còn lại bị bỏ qua
- catch (LoaiLoi): bắt đúng loại · nhiều catch xét từ trên xuống
- catch (Exception ex) đặt cuối · ex.Message
- finally: luôn chạy

Bên dưới: "Bài về nhà: 13.2 Đọc code: finally luôn chạy · 13.3 Sửa lỗi: catch không bắt được".

**Lời thoại:**

> Tóm lại, exception là lỗi khi đang chạy. try bọc code có thể lỗi; khi lỗi xảy ra, phần còn lại của try bị bỏ qua và máy tìm khối catch đúng loại lỗi. catch Exception bắt mọi lỗi và phải đặt cuối. finally luôn chạy. Sau bài tập 13.1, bạn làm bài về nhà 13.2 và 13.3. Hẹn gặp bạn ở bài sau: tự ném lỗi và tạo loại lỗi riêng.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| a previous catch clause already catches | ơ pri vi ợt kéch clô ôn rét đi kéch chịt |
| Unhandled exception | Ăn hen đồ ích xép sần |
| IndexOutOfRangeException | In đéc ao ốp rên ích xép sần |
| DivideByZeroException | Đi vai Bai Di rô ích xép sần |
| FormatException | Pho mát ích xép sần |
| Surround With | Xơ rao Uýt |
| ex.Message | e ích chấm Mét xịt |
| Exception | Ích xép sần |
| exception | ích xép sần |
| Message | Mét xịt |
| try | trai |
| catch | kéch |
| finally | phai nồ li |
| TryParse | Trai pác |
| int.Parse | in chấm Pác |
| abc | a bê xê |
| ex | e ích |
| Ctrl + Alt + T | Con trôn cộng An cộng Ti |

## Thông tin dựng video

- The one message: "try boc code co the loi, catch bat dung loai loi, finally luon chay."
- Thư mục: `kich-ban/Level 13 - Bai hoc 1 - try catch finally`
