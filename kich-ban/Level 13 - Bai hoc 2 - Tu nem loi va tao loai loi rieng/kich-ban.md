# Kịch bản video – Level 13 · Bài học 2: Tự ném lỗi và tạo loại lỗi riêng

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 13 · Tự ném lỗi và tạo loại lỗi riêng (mã `t13b`) |
| Người xem | Đã biết try / catch / finally, kế thừa |
| Mục tiêu sau video | Ném lỗi bằng throw new ArgumentException("..."); hiểu lỗi bay ra chỗ gọi hàm; tạo loại lỗi riêng kế thừa Exception; đặt tên kết thúc bằng Exception |
| Thời lượng ước tính | khoảng 14 phút |
| Bài tập cuối video | Bài tập 13.4 "Tuổi không được âm"; bài về nhà 13.5 |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 13 · Bài 2", tiêu đề "Tự ném lỗi và tạo loại lỗi riêng". Mục tiêu:

- Báo lỗi khi nhận dữ liệu vô lý
- Hiểu lỗi đi đâu sau khi ném
- Tạo loại lỗi mang tên riêng

**Lời thoại:**

> Chào bạn. Ở bài trước, bạn đã bắt những lỗi mà C Sharp ném ra, như FormatException. Hôm nay bạn đổi vai: chính code của bạn sẽ ném lỗi, khi nhận dữ liệu vô lý như tuổi âm hay rút tiền quá số dư. Và bạn sẽ tạo được loại lỗi mang tên riêng của mình.

**Hiệu ứng:** Logo mờ vào; một bàn tay ném quả bóng đỏ có nhãn tự đặt.

### Cảnh 2 · Nhắc lại bài trước (00:35 – 01:15)

**Màn hình:**

```csharp
try { int n = int.Parse("abc"); }
catch (FormatException) { Console.WriteLine("Phai nhap so"); }
```

**Lời thoại:**

> Nhắc lại: int chấm Parse không đổi được "abc" nên nó ném FormatException, và khối catch của mình bắt lấy. Câu hỏi là: ai đã quyết định ném lỗi đó? Chính là người viết hàm Parse. Họ kiểm tra dữ liệu, thấy vô lý thì ném lỗi. Hôm nay bạn sẽ làm điều tương tự.

**Hiệu ứng:** Bên trong hộp int.Parse hiện một người gác kiểm tra "abc", rồi ném bóng đỏ ra ngoài.

### Cảnh 3 · Đặt vấn đề (01:15 – 02:05)

**Màn hình:**

```csharp
static void SetAge(int age)
{
    Console.WriteLine($"Tuoi: {age}");
}
SetAge(-3);   // Tuoi: -3 ???
```

**Lời thoại:**

> Hàm SetAge này nhận tuổi và dùng luôn. Gọi SetAge với âm 3, nó vui vẻ in "Tuổi âm 3". Dữ liệu sai lọt vào mà không ai biết, và có thể gây lỗi khó hiểu ở chỗ khác sau này. Cách tốt hơn là: phát hiện ngay tại cửa, và báo lỗi thật to cho nơi gọi hàm biết.

**Hiệu ứng:** Số -3 trôi qua cánh cửa không người gác, đi sâu vào chương trình, để lại vệt đỏ.

### Cảnh 4 · throw: ném lỗi (02:05 – 04:00)

**Màn hình:**

```csharp
static void SetAge(int age)
{
    if (age < 0) throw new ArgumentException("Tuoi khong the am");
    Console.WriteLine($"Tuoi: {age}");
}
```

**Lời thoại:**

> Để ném lỗi, bạn viết throw, nghĩa là "ném", rồi new và một loại lỗi, kèm câu mô tả trong ngoặc. ArgumentException là loại lỗi có sẵn, dùng khi tham số truyền vào không hợp lệ. Câu "Tuổi không thể âm" sẽ trở thành ex chấm Message ở nơi bắt lỗi.
>
> Khi gặp throw, hàm dừng ngay lập tức, các dòng phía sau không chạy. Lỗi bay ra khỏi hàm, tới đúng chỗ đã gọi hàm. Nếu chỗ đó có try catch đúng loại thì lỗi được bắt. Nếu không, lỗi tiếp tục bay ra ngoài nữa, cho tới khi làm sập chương trình.
>
> Bạn đã viết throw một lần ở Level 11, trong setter của property giá tiền. Giờ bạn hiểu rõ nó làm gì.

**Hiệu ứng:** Trong hàm SetAge, người gác kiểm tra -3, ném bóng đỏ "ArgumentException: Tuoi khong the am"; quả bóng bay ngược theo đường gọi hàm về chỗ gọi.

### Cảnh 5 · Đoán trước (04:00 – 04:45)

**Màn hình:**

```csharp
try
{
    SetAge(20);
    SetAge(-1);
    SetAge(30);
}
catch (ArgumentException ex)
{
    Console.WriteLine($"Loi: {ex.Message}");
}
```

Đếm ngược 5 giây.

**Lời thoại:**

> Bạn thử đoán: ba lời gọi SetAge nằm trong cùng một try. Màn hình in ra những dòng nào? Lời gọi SetAge 30 có chạy không? [dừng 5 giây]

**Hiệu ứng:** Ba lời gọi nhấp nháy lần lượt.

### Cảnh 6 · Giải thích (04:45 – 06:10)

**Màn hình:** Kết quả:

```text
Tuoi: 20
Loi: Tuoi khong the am
```

**Lời thoại:**

> Kết quả có hai dòng. SetAge 20 hợp lệ, in "Tuổi 20". SetAge âm 1 ném lỗi. Giống bài trước, khi lỗi xảy ra trong try, phần còn lại của try bị bỏ qua, nên SetAge 30 không bao giờ được gọi. Lỗi bay vào catch, in "Lỗi", kèm câu mô tả mà mình đã viết khi ném.
>
> Nếu muốn mỗi lời gọi được xử lý riêng, bạn phải bọc từng lời gọi trong try riêng, hoặc dùng vòng lặp với try bên trong.

**Hiệu ứng:** Mũi tên qua SetAge(20) (xanh), tới SetAge(-1) bóng đỏ bật ra, SetAge(30) mờ đi; bóng rơi vào lưới catch, ex.Message hiện thành dòng kết quả.

### Cảnh 7 · Tạo loại lỗi riêng (06:10 – 07:50)

**Màn hình:**

```csharp
class InsufficientFundsException : Exception
{
    public InsufficientFundsException(string message) : base(message) { }
}

// trong class BankAccount:
if (amount > Balance)
    throw new InsufficientFundsException("So du khong du");
```

**Lời thoại:**

> Ngoài các loại lỗi có sẵn, bạn có thể tạo loại lỗi riêng, mang ý nghĩa đúng với chương trình của bạn. Cách làm là kế thừa class Exception, đúng như bạn đã học ở Level 12.
>
> Class InsufficientFundsException, nghĩa là lỗi không đủ tiền, kế thừa Exception. Constructor của nó nhận câu thông báo và chuyển lên cho constructor của Exception bằng base message. Chỉ cần vậy.
>
> Quy ước đặt tên: tên loại lỗi luôn kết thúc bằng chữ Exception, để ai đọc cũng biết ngay đây là một loại lỗi.
>
> Lợi ích lớn nhất: nơi bắt lỗi có thể viết catch InsufficientFundsException để xử lý riêng đúng tình huống không đủ tiền, tách biệt với các lỗi khác.

**Hiệu ứng:** Class mới mọc ra từ "Exception" trên sơ đồ kế thừa. Quả bóng đỏ mới có nhãn "InsufficientFundsException".

### Cảnh 8 · Thử thay đổi (07:50 – 08:50)

**Màn hình:**

```csharp
try
{
    acc.Withdraw(1000);
}
catch (InsufficientFundsException ex)
{
    Console.WriteLine($"Khong rut duoc: {ex.Message}");
}
catch (Exception ex)
{
    Console.WriteLine($"Loi khac: {ex.Message}");
}
```

**Lời thoại:**

> Thử rút 1000 khi tài khoản chỉ có 300. Bạn đoán khối catch nào chạy? [dừng 3 giây] Khối đầu tiên, catch InsufficientFundsException, in "Không rút được: Số dư không đủ". Nhờ có loại lỗi riêng, chương trình biết chính xác chuyện gì đã xảy ra và báo đúng câu cho người dùng. Những lỗi bất ngờ khác vẫn rơi vào khối Exception chung ở cuối.

**Hiệu ứng:** Bóng đỏ "InsufficientFundsException" rơi vào tầng lưới đầu tiên có nhãn trùng khớp.

### Cảnh 9 · Ba lỗi hay gặp (08:50 – 09:50)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| Gạch đỏ ở throw | Thiếu chữ new: throw new ...Exception(...) |
| ex.Message rỗng hoặc là câu mặc định tiếng Anh | Constructor lỗi riêng chưa chuyển message lên : base(message) |
| Ném lỗi mà chương trình vẫn sập | Chỗ gọi hàm không có try/catch đúng loại |

**Lời thoại:**

> Ba lỗi hay gặp. Thứ nhất, Rider gạch đỏ ở lệnh throw: thường là quên chữ new. Thứ hai, ex chấm Message không phải câu bạn viết mà là một câu mặc định bằng tiếng Anh: constructor của loại lỗi riêng chưa chuyển message lên base. Thứ ba, ném lỗi rồi mà chương trình vẫn sập: đó là đúng thiết kế, vì nơi gọi hàm chưa có try catch bắt loại lỗi đó. Ném lỗi là việc của hàm, bắt lỗi là việc của nơi gọi hàm.

**Hiệu ứng:** Mỗi thẻ lật ra khi giọng đọc tới; thẻ đang nói có viền vàng.

### Cảnh 10 · Làm mẫu trong Rider (09:50 – 12:50)

**Màn hình:** Mô phỏng Rider, 6 bước "Bước N/6":

1. Mở Program.cs, Ctrl + A, Delete.
2. Gõ hàm `static void SetAge(int age)` có `if (age < 0) throw new ArgumentException("Tuoi khong the am");` và lệnh in.
3. Code chính gọi `SetAge(20); SetAge(-3);` không có try. Chạy: in "Tuoi: 20" rồi crash ArgumentException với câu "Tuoi khong the am".
4. Chọn 2 dòng gọi, Ctrl + Alt + T → try/catch, sửa thành `catch (ArgumentException ex)` in `$"Loi: {ex.Message}"`. Chạy: không crash.
5. Tạo class `InsufficientFundsException : Exception`; cố ý viết constructor không có `: base(message)`; ném và bắt thử: ex.Message là câu mặc định tiếng Anh.
6. Thêm `: base(message)`; chạy lại: ex.Message đúng câu đã viết.

**Lời thoại:**

> Bây giờ mình làm trong Rider.
>
> Bước một: mở Program chấm xi ét, Control cộng A rồi Delete.
>
> Bước hai: viết hàm SetAge. Dòng đầu kiểm tra: nếu age nhỏ hơn 0 thì throw new ArgumentException, kèm câu "Tuổi không thể âm". Dòng sau in tuổi.
>
> Bước ba: ở code chính, gọi SetAge 20 rồi SetAge âm 3, chưa có try. Chạy: in "Tuổi 20", rồi chương trình crash. Để ý dòng chữ đỏ có đúng câu "Tuổi không thể âm" mà mình đã viết: lỗi của mình đã bay ra tới tận ngoài cùng.
>
> Bước bốn: chọn hai dòng gọi hàm, bấm Control cộng Alt cộng T, chọn try catch. Sửa khối catch thành bắt ArgumentException ex, in "Lỗi" kèm ex chấm Message. Chạy: chương trình báo lỗi nhẹ nhàng, không sập.
>
> Bước năm: tạo class InsufficientFundsException kế thừa Exception. Mình cố ý viết constructor nhận message nhưng quên phần base message. Ném thử lỗi này với câu "Số dư không đủ" và bắt nó. Chạy: ex chấm Message lại là một câu mặc định bằng tiếng Anh, không phải câu mình viết.
>
> Bước sáu: thêm hai chấm base message vào constructor. Chạy lại: ex chấm Message hiện đúng "Số dư không đủ".

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào lệnh throw, câu thông báo trong dòng chữ đỏ, menu Surround With, phần ": base(message)". Ở bước 5 và 6, hai kết quả đặt cạnh nhau để so sánh. Phím tắt hiện thành biểu tượng phím.

### Cảnh 11 · Bài tập 13.4 (12:50 – 13:45)

**Màn hình:** Đề bài tập 13.4 "Tuổi không được âm": tạo class `Person` có property `Age` (chỉ đọc từ bên ngoài) và method `SetAge(int age)`: tuổi âm thì `throw new ArgumentException("Tuoi khong the am")`. Code chính có sẵn:

```csharp
var p = new Person();
try
{
    p.SetAge(25);
    Console.WriteLine($"Tuoi: {p.Age}");
    p.SetAge(-3);
    Console.WriteLine("Dong nay khong duoc in");
}
catch (ArgumentException ex)
{
    Console.WriteLine($"Loi: {ex.Message}");
}
```

```text
Tuoi: 25
Loi: Tuoi khong the am
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải của bài tập 13.4 trên dashboard".

**Lời thoại:**

> Giờ đến bài tập 13.4. Bạn viết class Person có property Age, bên ngoài chỉ đọc được, và method SetAge. Nếu tuổi âm thì ném ArgumentException với câu "Tuổi không thể âm", ngược lại thì gán tuổi. Code chính trên dashboard đã có sẵn try catch.
>
> Video không giải bài này. Bạn tạm dừng và tự làm. Cần xem lời giải thì bấm nút Bài giải bên cạnh bài tập trên dashboard.

**Hiệu ứng:** Đề bài giữ yên. Cuối cảnh hiện "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết (13:45 – 14:25)

**Màn hình:** Thẻ tóm tắt:

- throw new ArgumentException("..."): hàm dừng, lỗi bay về chỗ gọi
- Câu trong ngoặc → ex.Message
- Lỗi riêng: class TenException : Exception, constructor : base(message)
- Ném là việc của hàm, bắt là việc của nơi gọi

Bên dưới: "Bài về nhà: 13.5 Lỗi riêng: không đủ tiền".

**Lời thoại:**

> Tóm lại, throw new kèm loại lỗi và câu mô tả giúp hàm từ chối dữ liệu vô lý; hàm dừng ngay và lỗi bay về chỗ gọi. Bạn có thể tạo loại lỗi riêng bằng cách kế thừa Exception, nhớ chuyển message lên base, và đặt tên kết thúc bằng Exception. Sau bài tập 13.4, bạn làm bài về nhà 13.5. Hẹn gặp bạn ở bài sau: đọc và ghi file văn bản.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| InsufficientFundsException | In xờ phi sần Phăn ích xép sần |
| ArgumentException | A guy mần ích xép sần |
| FormatException | Pho mát ích xép sần |
| Surround With | Xơ rao Uýt |
| ex.Message | e ích chấm Mét xịt |
| BankAccount | Banh Ơ cao |
| Withdraw | Uýt đrô |
| Exception | Ích xép sần |
| Message | Mét xịt |
| message | mét xịt |
| SetAge | Xét Ết |
| Person | Pơ xần |
| Balance | Ba lần |
| amount | ơ mao |
| int.Parse | in chấm Pác |
| Parse | Pác |
| Age | Ết |
| age | ết |
| acc | ác |
| try | trai |
| catch | kéch |
| throw | thrâu |
| base | bết |
| new | niu |
| abc | a bê xê |
| ex | e ích |
| Ctrl + Alt + T | Con trôn cộng An cộng Ti |

## Thông tin dựng video

- The one message: "throw new ... de tu choi du lieu vo ly; loi rieng ke thua Exception."
- Thư mục: `kich-ban/Level 13 - Bai hoc 2 - Tu nem loi va tao loai loi rieng`
