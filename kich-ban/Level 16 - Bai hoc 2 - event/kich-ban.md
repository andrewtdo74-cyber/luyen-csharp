# Kịch bản video – Level 16 · Bài học 2: event — báo cho nơi khác biết "có chuyện xảy ra"

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 16 · event (mã `t16b`) |
| Người xem | Đã biết class, Action, lambda, toán tử ?. |
| Mục tiêu sau video | Khai báo event bằng public event Action? Ten; đăng ký bằng +=, hủy bằng -=; phát event bằng Ten?.Invoke(); dùng event có tham số Action<int>; biết mẫu chuẩn EventHandler<T> |
| Thời lượng ước tính | khoảng 15 phút |
| Bài tập cuối video | Bài tập 16.4 "Đếm ngược bằng event"; bài về nhà 16.5 |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 16 · Bài 2", tiêu đề "event". Mục tiêu:

- Cho một class phát thông báo
- Nơi khác tự đăng ký để nhận
- Class không cần biết ai đang nghe

**Lời thoại:**

> Chào bạn. Hôm nay mình học event, nghĩa là sự kiện: cách để một đối tượng thông báo "có chuyện vừa xảy ra", và những nơi quan tâm sẽ tự phản ứng theo cách của mình. Đây là cách các nút bấm trong ứng dụng, các cảm biến hay hệ thống thông báo hoạt động.

**Hiệu ứng:** Logo mờ vào; một chiếc chuông rung, sóng âm lan ra tới nhiều biểu tượng xung quanh.

### Cảnh 2 · Nhắc lại (00:35 – 01:15)

**Màn hình:**

```csharp
Action<string> hello = name => Console.WriteLine($"Chao {name}");
hello("Binh");
string? note = null;
Console.WriteLine(note?.Length);
```

**Lời thoại:**

> Nhắc lại hai thứ bạn sẽ dùng hôm nay. Ở Level 14, Action là biến chứa một hàm không trả về, và bạn gán lambda cho nó. Ở Level 15, dấu chấm hỏi chấm giúp không crash khi gặp null. Event được xây trên chính hai thứ này.

**Hiệu ứng:** Action và ?. được khoanh vàng.

### Cảnh 3 · Đặt vấn đề (01:15 – 02:05)

**Màn hình:**

```csharp
class Door
{
    public void Open()
    {
        Console.WriteLine("Cua mo");
        Light.TurnOn();     // Door phai biet Light
        Bell.Ring();        // Door phai biet Bell
        Camera.Record();    // them thiet bi -> sua Door
    }
}
```

**Lời thoại:**

> Giả sử bạn làm hệ thống nhà thông minh. Khi cửa mở, đèn phải bật, chuông phải reo. Nếu viết thẳng vào method Open của class Door, thì Door phải biết đèn, biết chuông. Mai thêm camera, lại phải sửa Door. Cánh cửa bị buộc chặt vào mọi thiết bị. Sẽ tốt hơn nếu cửa chỉ cần thông báo "tôi vừa mở", còn thiết bị nào quan tâm thì tự đăng ký nghe.

**Hiệu ứng:** Door có nhiều sợi dây buộc chặt vào đèn, chuông, camera; mỗi thiết bị mới thêm một sợi dây đỏ.

### Cảnh 4 · Khai báo, đăng ký và phát event (02:05 – 04:10)

**Màn hình:**

```csharp
var door = new Door();
door.Opened += () => Console.WriteLine("Den bat");
door.Opened += () => Console.WriteLine("Chuong reo");
door.Open();

class Door
{
    public event Action? Opened;
    public void Open()
    {
        Console.WriteLine("Cua mo");
        Opened?.Invoke();
    }
}
```

**Lời thoại:**

> Event có ba phần.
>
> Phần một, khai báo trong class: public event Action chấm hỏi Opened. Chữ event cho biết đây là một sự kiện. Action là kiểu của những hàm sẽ được gọi khi sự kiện xảy ra. Dấu chấm hỏi vì ban đầu chưa ai đăng ký, nên nó có thể là null.
>
> Phần hai, bên ngoài đăng ký bằng dấu cộng bằng: door chấm Opened cộng bằng một lambda. Mỗi lần cộng bằng là thêm một người nghe. Muốn hủy đăng ký thì dùng trừ bằng.
>
> Phần ba, trong class, phát sự kiện bằng Opened chấm hỏi chấm Invoke. Invoke nghĩa là gọi: gọi lần lượt tất cả các hàm đã đăng ký. Dấu chấm hỏi để không crash nếu chưa ai đăng ký.
>
> Bạn có thể hình dung event như một kênh phát thanh. Cửa là đài phát, chỉ việc phát tin. Đèn và chuông là thính giả, tự bật radio để nghe.

**Hiệu ứng:** Door có một chiếc loa "Opened"; hai lambda "Den bat", "Chuong reo" cắm dây vào loa bằng biểu tượng +=. Khi Invoke, sóng âm phát ra tới cả hai.

### Cảnh 5 · Đoán trước (04:10 – 04:50)

**Màn hình:** Code cảnh 4, khung kết quả trống, đếm ngược 5 giây.

**Lời thoại:**

> Bạn thử đoán: khi gọi door chấm Open, màn hình in ra những dòng nào, theo thứ tự nào? [dừng 5 giây]

**Hiệu ứng:** Hai dòng đăng ký và dòng door.Open() nhấp nháy.

### Cảnh 6 · Giải thích (04:50 – 06:10)

**Màn hình:** Kết quả:

```text
Cua mo
Den bat
Chuong reo
```

**Lời thoại:**

> Kết quả là "Cửa mở", "Đèn bật", "Chuông reo". Method Open in "Cửa mở" trước, rồi phát sự kiện Opened. Hai hàm đã đăng ký được gọi theo đúng thứ tự đăng ký: đèn trước, chuông sau.
>
> Điều quan trọng nhất: class Door không hề biết có đèn hay chuông. Nó chỉ biết phát sự kiện. Mai muốn thêm camera, bạn chỉ cần thêm một dòng cộng bằng ở bên ngoài; class Door giữ nguyên không sửa một chữ.

**Hiệu ứng:** Kết quả hiện từng dòng đồng bộ với sóng âm tới từng thính giả. Cuối cảnh, một thính giả "Camera" cắm thêm dây vào loa, Door không đổi.

### Cảnh 7 · Event có dữ liệu kèm theo (06:10 – 07:50)

**Màn hình:**

```csharp
class Countdown
{
    public event Action<int>? Tick;
    public event Action? Finished;
    public void Start(int from)
    {
        for (int i = from; i >= 1; i--) Tick?.Invoke(i);
        Finished?.Invoke();
    }
}

var cd = new Countdown();
cd.Tick += n => Console.WriteLine($"Con {n}...");
cd.Finished += () => Console.WriteLine("Het gio!");
cd.Start(3);
```

**Lời thoại:**

> Event có thể gửi kèm dữ liệu cho người nghe. Event Tick có kiểu Action int, nghĩa là mỗi lần phát, nó gửi kèm một số nguyên. Khi phát bằng Tick chấm hỏi chấm Invoke i, giá trị i được truyền tới mọi người nghe. Người nghe nhận số đó qua tham số n của lambda.
>
> Class Countdown đếm ngược từ một số về 1, mỗi bước phát Tick kèm số còn lại, và cuối cùng phát Finished. Bạn đoán: Start 3 in ra mấy dòng? [dừng 3 giây] Bốn dòng: Còn 3, còn 2, còn 1, và Hết giờ.

**Hiệu ứng:** Loa "Tick" phát ra các tấm thẻ số 3, 2, 1 tới người nghe; loa "Finished" phát ra chuông báo cuối.

### Cảnh 8 · Mẫu chuẩn EventHandler<T> (07:50 – 09:00)

**Màn hình:**

```csharp
class BankAccount
{
    public event EventHandler<decimal>? LowBalance;
    public decimal Balance { get; private set; }
    public void Withdraw(decimal amount)
    {
        Balance -= amount;
        if (Balance < 100) LowBalance?.Invoke(this, Balance);
    }
}
acc.LowBalance += (sender, balance) => Console.WriteLine($"Canh bao: con {balance}");
```

**Lời thoại:**

> Trong thư viện của .NET, các event thường theo một mẫu chuẩn: EventHandler kèm kiểu dữ liệu. Người nghe nhận hai tham số: sender là đối tượng phát sự kiện, và tham số thứ hai là dữ liệu kèm theo.
>
> Ví dụ tài khoản ngân hàng phát LowBalance mỗi khi số dư xuống dưới 100. Khi phát, nó truyền this, chính tài khoản đó, và số dư hiện tại. Người nghe in cảnh báo kèm số dư. Bài về nhà 16.5 dùng đúng mẫu này.

**Hiệu ứng:** Loa "LowBalance" phát một phong bì có hai ô: "sender" (hình tài khoản) và "balance" (số tiền).

### Cảnh 9 · Ba lỗi hay gặp (09:00 – 10:10)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| Crash NullReferenceException khi phát | Dùng Ten?.Invoke() thay vì Ten.Invoke() |
| Gạch đỏ khi viết door.Opened = ... | Bên ngoài chỉ được += hoặc -= |
| Gạch đỏ ở lambda đăng ký | Lambda phải khớp kiểu event (số tham số) |

**Lời thoại:**

> Ba lỗi hay gặp. Thứ nhất, chương trình crash khi phát event: chưa ai đăng ký nên event là null, và bạn gọi Invoke không có dấu chấm hỏi. Thứ hai, viết door chấm Opened bằng một lambda với một dấu bằng: Rider gạch đỏ, vì bên ngoài class chỉ được cộng bằng hoặc trừ bằng, không được gán đè. Điều này bảo vệ để không ai xóa mất người nghe của người khác. Thứ ba, lambda đăng ký bị gạch đỏ: số tham số không khớp với kiểu event, ví dụ event Action int thì lambda phải nhận một tham số.

**Hiệu ứng:** Mỗi thẻ lật ra khi giọng đọc tới; thẻ đang nói có viền vàng.

### Cảnh 10 · Làm mẫu trong Rider (10:10 – 13:20)

**Màn hình:** Mô phỏng Rider, 6 bước "Bước N/6":

1. Mở Program.cs, Ctrl + A, Delete.
2. Viết class `Door` với `public event Action? Opened;` và method `Open()` có `Opened.Invoke();` (cố ý thiếu ?).
3. Code chính: `var door = new Door(); door.Open();` chưa đăng ký. Chạy: crash NullReferenceException. Sửa thành `Opened?.Invoke();`, chạy lại: chỉ in "Cua mo".
4. Thêm hai dòng `door.Opened += ...` cho đèn và chuông. Chạy: 3 dòng.
5. Cố ý viết `door.Opened = () => ...;`: gạch đỏ (chỉ += / -=). Xóa dòng đó.
6. Tạo biến `Action chuong = () => Console.WriteLine("Chuong reo");`, đăng ký bằng `+=`, rồi `door.Opened -= chuong;` trước khi gọi Open. Chạy: chuông không reo.

**Lời thoại:**

> Bây giờ mình làm trong Rider.
>
> Bước một: mở Program chấm xi ét, Control cộng A rồi Delete.
>
> Bước hai: viết class Door với public event Action chấm hỏi Opened. Method Open in "Cửa mở" rồi gọi Opened chấm Invoke. Mình cố ý quên dấu chấm hỏi.
>
> Bước ba: ở code chính, tạo door và gọi door chấm Open khi chưa ai đăng ký. Chạy: crash với NullReferenceException, vì Opened đang là null. Sửa thành Opened chấm hỏi chấm Invoke. Chạy lại: chỉ in "Cửa mở", không crash.
>
> Bước bốn: thêm hai dòng door chấm Opened cộng bằng: một lambda in "Đèn bật", một lambda in "Chuông reo". Chạy: ba dòng.
>
> Bước năm: mình cố ý viết door chấm Opened bằng một lambda khác, với một dấu bằng. Rider gạch đỏ, báo event chỉ được dùng ở vế trái của cộng bằng hoặc trừ bằng. Xóa dòng đó.
>
> Bước sáu: để hủy đăng ký được, bạn cần giữ lambda trong một biến. Mình tạo biến chuong kiểu Action, đăng ký bằng cộng bằng, rồi hủy bằng trừ bằng trước khi gọi Open. Chạy: chỉ còn "Cửa mở" và "Đèn bật", chuông đã thôi nghe.

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào lỗi đỏ NullReferenceException, dấu ? được thêm vào, các dòng +=, gạch đỏ khi dùng =, và dòng -=. Phím tắt hiện thành biểu tượng phím.

### Cảnh 11 · Bài tập 16.4 (13:20 – 14:10)

**Màn hình:** Đề bài tập 16.4 "Đếm ngược bằng event": class `Countdown` có 2 event: `Tick` (kiểu `Action<int>`, báo số còn lại) và `Finished` (kiểu `Action`). Method `Start(int from)` phát `Tick` từ `from` về 1 rồi phát `Finished`. Code chính có sẵn:

```csharp
var cd = new Countdown();
cd.Tick += n => Console.WriteLine($"Con {n}...");
cd.Finished += () => Console.WriteLine("Het gio!");
cd.Start(3);
```

```text
Con 3...
Con 2...
Con 1...
Het gio!
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải của bài tập 16.4 trên dashboard".

**Lời thoại:**

> Giờ đến bài tập 16.4. Code chính trên dashboard đã đăng ký sẵn hai event của Countdown. Bạn tự viết class Countdown với hai event Tick và Finished, và method Start phát Tick từ số bắt đầu về 1, rồi phát Finished, sao cho kết quả đúng như mẫu.
>
> Video không giải bài này. Bạn tạm dừng và tự làm. Cần xem lời giải thì bấm nút Bài giải bên cạnh bài tập trên dashboard.

**Hiệu ứng:** Đề bài giữ yên. Cuối cảnh hiện "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết (14:10 – 14:50)

**Màn hình:** Thẻ tóm tắt:

- public event Action? Ten; — khai báo
- doiTuong.Ten += lambda; · -= để hủy
- Ten?.Invoke(...) — phát cho mọi người nghe
- Action<int>: gửi kèm dữ liệu · EventHandler<T>: (sender, data)
- Class phát không cần biết ai đang nghe

Bên dưới: "Bài về nhà: 16.5 Cảnh báo số dư thấp".

**Lời thoại:**

> Tóm lại, event giúp một đối tượng phát thông báo khi có chuyện xảy ra. Bên ngoài đăng ký bằng cộng bằng, hủy bằng trừ bằng, và trong class phát bằng chấm hỏi chấm Invoke. Event có thể gửi kèm dữ liệu. Nhờ event, class phát không cần biết ai đang nghe. Sau bài tập 16.4, bạn làm bài về nhà 16.5. Hẹn gặp bạn ở bài cuối cùng của khóa học: dự án tổng hợp quản lý thư viện.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| NullReferenceException | Nồ Re phơ rần ích xép sần |
| EventHandler<decimal> | I ven Hen đơ đê xi mồ |
| EventHandler<T> | I ven Hen đơ Ti |
| EventHandler | I ven Hen đơ |
| Action<string> | Ác sần x trinh |
| Action<int> | Ác sần in |
| Camera.Record | Ca mơ ra chấm Ri cót |
| Light.TurnOn | Lai chấm Tơn On |
| Bell.Ring | Beo chấm Ring |
| LowBalance | Lâu Ba lần |
| Countdown | Cao đao |
| Withdraw | Uýt đrô |
| Finished | Phi nít |
| Balance | Ba lần |
| Invoke | In vâu |
| Opened | Âu pần |
| sender | xen đơ |
| balance | ba lần |
| amount | ơ mao |
| Action | Ác sần |
| event | i ven |
| Door | Đo |
| Open | Âu pần |
| Tick | Tích |
| Start | Xtát |
| door | đo |
| chuong | chuông |
| hello | hé lô |
| note | nốt |
| Length | Leng |
| name | nêm |
| this | đít |
| cd | xi đi |
| acc | ác |
| .NET | Đốt nét |
| null | nồ |
| string | x trinh |
| decimal | đê xi mồ |
| int | in |
| var | va |

## Thông tin dựng video

- The one message: "Event: class phat thong bao bang ?.Invoke(), noi khac dang ky bang +=."
- Thư mục: `kich-ban/Level 16 - Bai hoc 2 - event`
