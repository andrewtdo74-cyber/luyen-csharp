# Kịch bản video – Level 0 · Bài học 2: Cài công cụ trên Windows

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 0 · Cài công cụ trên Windows (mã `s0b`) |
| Người xem | Đã xem bài "Chương trình là gì?", máy Windows chưa cài gì |
| Mục tiêu sau video | Tự cài .NET SDK 10, kiểm tra bằng lệnh dotnet --version, cài Rider và chọn bản quyền Non-Commercial |
| Thời lượng ước tính | khoảng 14 phút |
| Bài tập cuối video | Bài tập 0.2 "Cài xong công cụ" (đánh dấu 3 bước) |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo "Luyện C#", dòng "Level 0 · Bài 2", tiêu đề "Cài công cụ trên Windows". Hiện 2 thẻ: ".NET SDK" và "JetBrains Rider".

**Lời thoại:**

> Chào bạn. Ở bài trước, bạn đã biết chương trình là danh sách chỉ dẫn. Hôm nay mình sẽ cài hai công cụ để bạn tự viết và chạy chương trình trên máy của mình: .NET SDK và Rider. Việc này chỉ làm một lần duy nhất, mất khoảng hai mươi đến ba mươi phút. Bạn mở máy tính bên cạnh và làm theo từng bước nhé.

**Hiệu ứng:** Logo mờ vào, tiêu đề trượt lên. Hai thẻ công cụ bật ra lần lượt.

### Cảnh 2 · Nhắc lại bài trước (00:35 – 01:20)

**Màn hình:** Chương trình hai dòng của bài trước và khung kết quả:

```csharp
Console.WriteLine("Xin chao!");
Console.WriteLine("Toi dang hoc C#");
```

**Lời thoại:**

> Nhắc lại một chút: ở bài trước, mình xem chương trình hai dòng này. Máy làm lần lượt từ trên xuống, mỗi dòng in ra phần chữ nằm trong dấu nháy kép. Mình cũng xem trước cảnh chương trình chạy trong Rider. Hôm nay, bạn sẽ cài chính những công cụ đó.

**Hiệu ứng:** Mũi tên vàng chạy từ dòng 1 xuống dòng 2, kết quả hiện ra bên phải.

### Cảnh 3 · Đặt vấn đề (01:20 – 02:10)

**Màn hình:** Máy tính Windows trống trơn; bong bóng: "Code viết ra rồi… máy đọc bằng cách nào?"

**Lời thoại:**

> Máy tính của bạn hiện chưa hiểu C Sharp. Nếu bạn gõ code vào một file văn bản bình thường, máy chỉ coi đó là chữ, không biết phải chạy nó. Mình cần hai thứ. Một là bộ công cụ biến code C Sharp thành thứ máy chạy được. Hai là một phần mềm để viết code cho thuận tiện và bấm chạy chỉ bằng một nút.

**Hiệu ứng:** Một file văn bản chứa code; máy tính hiện dấu hỏi. Sau đó hai ô trống "Công cụ 1" và "Công cụ 2" xuất hiện.

### Cảnh 4 · Hai công cụ để làm gì (02:10 – 03:30)

**Màn hình:** Bảng so sánh:

| Công cụ | Vai trò | Ví dụ đời thường |
|---|---|---|
| .NET SDK | Biên dịch và chạy code C# | Người phiên dịch |
| Rider | Nơi viết code, bấm chạy, xem kết quả | Cuốn vở và cây bút |

**Lời thoại:**

> Công cụ thứ nhất là .NET SDK. Bạn có thể hiểu nó như một người phiên dịch: nó đọc code C Sharp của bạn, dịch sang ngôn ngữ máy hiểu được, rồi cho máy chạy. Thiếu nó thì không chương trình C Sharp nào chạy được.
>
> Công cụ thứ hai là Rider, của hãng JetBrains. Rider giống như cuốn vở và cây bút: nơi bạn viết code, có tô màu cho dễ đọc, có gạch đỏ khi gõ sai, và có nút tam giác xanh để chạy. Khi bạn bấm chạy, Rider sẽ nhờ .NET SDK làm phần phiên dịch.
>
> Thứ tự cài rất quan trọng: cài .NET SDK trước, sau đó mới cài Rider, để Rider tìm thấy .NET ngay từ đầu.

**Hiệu ứng:** Hai ô trống ở cảnh 3 được điền bằng hai biểu tượng. Một mũi tên từ Rider sang .NET SDK có nhãn "nhờ chạy". Số thứ tự 1 và 2 hiện cạnh hai công cụ.

### Cảnh 5 · Đoán trước (03:30 – 04:10)

**Màn hình:** Câu hỏi: "Nếu chỉ cài Rider mà quên cài .NET SDK, chuyện gì sẽ xảy ra?" Đồng hồ đếm ngược 5 giây.

**Lời thoại:**

> Trước khi cài, bạn thử đoán: nếu chỉ cài Rider mà quên cài .NET SDK, thì điều gì sẽ xảy ra khi bạn muốn tạo chương trình? Bạn nghĩ một chút nhé. [dừng 5 giây]

**Hiệu ứng:** Biểu tượng .NET SDK mờ đi, chỉ còn Rider; dấu hỏi nhấp nháy.

### Cảnh 6 · Cài và kiểm tra .NET SDK (04:10 – 06:30)

**Màn hình:** Mô phỏng trình duyệt và cửa sổ Terminal, theo 3 bước:

1. Trang dotnet.microsoft.com/download, nút tải SDK của .NET 10 (Long Term Support), bản Windows x64.
2. Trình cài đặt: nút Install, thanh tiến trình, nút Close.
3. Terminal gõ lệnh và kết quả:

```text
dotnet --version
10.0.403
```

**Lời thoại:**

> Câu trả lời cho câu hỏi vừa rồi: Rider sẽ không có gì để nhờ chạy code, nên bạn sẽ không tạo được chương trình. Vì vậy mình cài .NET SDK trước.
>
> Bước một: mở trình duyệt, vào trang dotnet chấm microsoft chấm com gạch chéo download. Chọn bản .NET 10, có ghi Long Term Support, nghĩa là bản được hỗ trợ lâu dài. Bấm nút tải SDK cho Windows x64. Chú ý chọn đúng chữ SDK, không phải chữ Runtime. Runtime chỉ để chạy chương trình người khác viết, còn SDK mới có đủ công cụ để bạn tự viết.
>
> Bước hai: mở file vừa tải, bấm Install, chờ thanh tiến trình chạy hết rồi bấm Close.
>
> Bước ba: kiểm tra xem đã cài đúng chưa. Bấm phím Windows, gõ chữ terminal, mở ứng dụng hiện ra. Đây là một cửa sổ chữ, nơi bạn gõ lệnh cho máy. Gõ dotnet, dấu cách, hai dấu gạch ngang, rồi chữ version, bấm Enter. Nếu thấy một con số bắt đầu bằng mười chấm, ví dụ mười chấm không chấm bốn trăm linh ba, là đã cài thành công.

**Hiệu ứng:** Phóng to vào chữ "SDK" và gạch mờ chữ "Runtime". Thanh tiến trình chạy nhanh. Trong Terminal, lệnh được gõ từng ký tự; con số kết quả được khoanh vàng.

### Cảnh 7 · Cài Rider và chọn bản quyền miễn phí (06:30 – 08:30)

**Màn hình:** Mô phỏng 3 bước:

1. Trang jetbrains.com/rider/download, nút tải bản Windows.
2. Trình cài đặt Rider: Next, Next, Install, giữ mặc định.
3. Hộp thoại bản quyền khi mở Rider lần đầu: chọn Non-Commercial Use, đăng nhập tài khoản JetBrains, đồng ý điều khoản.

**Lời thoại:**

> Tiếp theo là Rider. Bước một: vào trang jetbrains chấm com gạch chéo rider gạch chéo download, tải bản cho Windows. File này khá nặng, bạn chờ một chút.
>
> Bước hai: mở file vừa tải, bấm Next liên tục rồi bấm Install. Bạn cứ giữ nguyên các lựa chọn mặc định, không cần đổi gì.
>
> Bước ba: mở Rider lần đầu. Rider sẽ hỏi về bản quyền. Bạn chọn Non-Commercial Use, nghĩa là dùng phi thương mại, miễn phí khi dùng để học và làm dự án cá nhân. Rider sẽ yêu cầu đăng nhập hoặc tạo tài khoản JetBrains; bạn có thể đăng nhập bằng email. Cuối cùng đồng ý điều khoản là xong.
>
> Lưu ý: bản miễn phí này dành cho việc học, không dùng cho công việc kiếm tiền.

**Hiệu ứng:** Phóng to vào ô "Non-Commercial Use" và khoanh vàng. Nút Next nhấp liên tục có vòng tròn vàng mỗi lần nhấp.

### Cảnh 8 · Thử lại để chắc chắn (08:30 – 09:20)

**Màn hình:** Terminal mở lại, gõ lại lệnh `dotnet --version`, ra số 10. Bên cạnh là màn hình chào của Rider với nút "New Solution".

**Lời thoại:**

> Cài xong cả hai, bạn thử kiểm tra lại một lần nữa. Mở một cửa sổ terminal mới, gõ lại lệnh dotnet gạch gạch version. Vẫn thấy số mười là ổn. Sau đó mở Rider: nếu bạn thấy màn hình chào có nút New Solution, nghĩa là Rider đã sẵn sàng. Bài sau, mình sẽ bấm chính nút này để tạo chương trình đầu tiên.

**Hiệu ứng:** Hai dấu tích xanh hiện cạnh Terminal và Rider. Nút New Solution sáng lên.

### Cảnh 9 · Ba lỗi hay gặp (09:20 – 10:40)

**Màn hình:** Ba thẻ:

| Triệu chứng | Cách xử lý |
|---|---|
| dotnet is not recognized | Đóng terminal mở lại; vẫn lỗi thì khởi động lại máy; vẫn lỗi thì cài lại đúng bản SDK |
| Rider chỉ cho dùng thử 30 ngày | Help → Manage Licenses… → chọn Non-Commercial use, đăng nhập |
| Máy công ty không cho cài | Cài trên máy cá nhân; tiến độ chuyển bằng Xuất / Nhập ở tab Thống kê |

**Lời thoại:**

> Có ba lỗi hay gặp khi cài. Thứ nhất, gõ lệnh dotnet mà terminal báo "is not recognized", nghĩa là máy chưa nhận ra lệnh. Bạn đóng terminal rồi mở lại, vì terminal cần mở lại để nhận lệnh mới. Vẫn lỗi thì khởi động lại máy. Vẫn lỗi nữa thì cài lại .NET, nhớ tải đúng SDK chứ không phải Runtime.
>
> Thứ hai, Rider đòi mua bản quyền hoặc chỉ cho dùng thử ba mươi ngày. Bạn vào menu Help, chọn Manage Licenses, chọn Non-Commercial use rồi đăng nhập.
>
> Thứ ba, máy công ty không cho cài phần mềm. Đây là chặn từ phía công ty, không phải lỗi của bạn. Hãy cài trên máy cá nhân. Dashboard thì mở được trên mọi máy, và tiến độ chuyển qua lại bằng nút Xuất, Nhập ở tab Thống kê.

**Hiệu ứng:** Mỗi thẻ lật ra khi giọng đọc tới; thẻ đang nói có viền vàng.

### Cảnh 10 · Làm mẫu toàn bộ quy trình (10:40 – 12:40)

**Màn hình:** Mô phỏng liền mạch, 6 bước có nhãn "Bước N/6":

1. Trình duyệt mở trang tải .NET, bấm tải SDK.
2. Chạy trình cài .NET, Install, Close.
3. Mở Terminal, cố ý gõ sai `dotnet -version` (một gạch): hiện thông báo lỗi; gõ lại đúng `dotnet --version`: ra số 10.
4. Trình duyệt mở trang tải Rider, bấm tải.
5. Chạy trình cài Rider, Next… Install.
6. Mở Rider, chọn Non-Commercial Use, đăng nhập, tới màn hình chào có New Solution.

**Lời thoại:**

> Bây giờ mình đi lại toàn bộ quy trình một mạch, để bạn đối chiếu với máy của mình.
>
> Bước một: mở trang tải .NET, chọn .NET 10, bấm tải SDK cho Windows x64.
>
> Bước hai: mở file vừa tải, bấm Install, chờ xong rồi bấm Close.
>
> Bước ba: mở terminal. Mình thử cố ý gõ sai: dotnet, dấu cách, chỉ một dấu gạch ngang rồi version. Terminal báo lỗi, vì lệnh này cần hai dấu gạch ngang liền nhau. Mình gõ lại cho đúng, hai dấu gạch ngang, bấm Enter, và thấy con số bắt đầu bằng mười. Khi gặp lỗi, bạn cứ đọc kỹ từng ký tự đã gõ.
>
> Bước bốn: mở trang tải Rider, tải bản cho Windows.
>
> Bước năm: mở file cài đặt, bấm Next liên tục, rồi Install.
>
> Bước sáu: mở Rider, chọn Non-Commercial Use, đăng nhập tài khoản JetBrains, đồng ý điều khoản. Khi thấy màn hình chào có nút New Solution là bạn đã hoàn thành bài hôm nay.

**Hiệu ứng:** Nhãn "Bước N/6" ở góc. Phóng to vào nút tải, ô lệnh trong Terminal, thông báo lỗi (khung đỏ) và ô Non-Commercial Use. Phím tắt và phím Enter hiện thành biểu tượng phím. Con trỏ chuột có vòng tròn vàng mỗi lần nhấp.

### Cảnh 11 · Bài tập 0.2 (12:40 – 13:20)

**Màn hình:** Bài tập 0.2 "Cài xong công cụ", 3 ô đánh dấu:

- Đã cài .NET SDK 10
- Gõ dotnet --version thấy số bắt đầu bằng 10.
- Đã cài Rider và chọn bản quyền Non-Commercial Use

Cuối cảnh: màn "Tạm dừng và tự làm", bên dưới ghi "Cần xem lại: nút Bài giải của bài tập 0.2 trên dashboard".

**Lời thoại:**

> Bài tập hôm nay là tự cài trên máy của bạn. Mở dashboard, vào bài tập 0.2. Có ba ô: đã cài .NET SDK 10, gõ lệnh kiểm tra thấy số mười, và đã cài Rider với bản quyền Non-Commercial. Làm xong bước nào thì đánh dấu bước đó.
>
> Bạn tạm dừng video và tự làm nhé. Nếu cần xem lại, hãy bấm nút Bài giải ngay bên cạnh bài tập trên dashboard.

**Hiệu ứng:** Ba ô đánh dấu để trống, không tự tích. Cuối cảnh hiện nhãn "Tạm dừng và tự làm" kèm biểu tượng nút tạm dừng.

### Cảnh 12 · Tổng kết (13:20 – 13:55)

**Màn hình:** Thẻ tóm tắt:

- .NET SDK: phiên dịch và chạy code C#
- Rider: nơi viết và bấm chạy
- Cài .NET trước, Rider sau

Bên dưới: "Bài sau: Tạo project đầu tiên".

**Lời thoại:**

> Tóm lại, .NET SDK là người phiên dịch giúp máy chạy được code C Sharp, còn Rider là nơi bạn viết code và bấm chạy. Cài .NET trước, Rider sau, và kiểm tra bằng lệnh dotnet gạch gạch version. Hẹn gặp bạn ở bài sau: mình sẽ tạo project đầu tiên trong Rider.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây cuối; logo "Luyện C#" mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| .NET SDK | Đốt nét ét đi kây |
| .NET | Đốt nét |
| SDK | ét đi kây |
| Runtime | Ran tham |
| dotnet | đốt nét |
| version | vơ sần |
| Long Term Support | Long Tơm Sơ pót |
| Windows | Uyn đâu |
| x64 | ích sáu tư |
| Install | In xtôn |
| Close | Clâu |
| Next | Néc |
| Non-Commercial Use | Non cơ mơ xồ diu |
| Non-Commercial use | Non cơ mơ xồ diu |
| Non-Commercial | Non cơ mơ xồ |
| JetBrains | Dét brên |
| terminal | tơ mi nồ |
| microsoft | mai crô xốp |
| jetbrains | dét brên |
| download | đao lốt |
| rider | rai đờ |
| Help | Heo |
| Manage Licenses | Ma nịch lai xen |
| New Solution | Niu xô lu sần |
| is not recognized | ít nót rê cốc nai |

## Thông tin dựng video

- The one message: "Cai .NET SDK truoc, Rider sau, kiem tra bang dotnet --version."
- Thư mục: `kich-ban/Level 00 - Bai hoc 2 - Cai cong cu tren Windows`
