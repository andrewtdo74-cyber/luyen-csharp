# Kịch bản video – Level 13 · Bài học 3: Đọc và ghi file văn bản

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 13 · Đọc và ghi file văn bản (mã `t13c`) |
| Người xem | Đã biết chuỗi, mảng, try / catch |
| Mục tiêu sau video | Dùng File.WriteAllText, WriteAllLines, AppendAllText, ReadAllText, ReadAllLines, Exists; biết file được tạo ở đâu khi chạy trong Rider; đọc số thập phân từ file bằng CultureInfo.InvariantCulture |
| Thời lượng ước tính | khoảng 15 phút |
| Bài tập cuối video | Bài tập 13.6 "Nhật ký học tập"; bài về nhà 13.7, 13.8 (nhiệm vụ bắt buộc: Dự án thư viện mốc 4) |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 13 · Bài 3", tiêu đề "Đọc và ghi file văn bản". Mục tiêu:

- Lưu dữ liệu ra file
- Đọc lại ở lần chạy sau
- Kiểm tra file có tồn tại không

**Lời thoại:**

> Chào bạn. Đến giờ, mọi dữ liệu trong chương trình của bạn đều biến mất ngay khi chương trình kết thúc. Thêm mười cuốn sách vào thư viện, tắt chương trình, mở lại thì trống trơn. Hôm nay bạn học cách lưu dữ liệu ra file trên ổ cứng, để lần chạy sau vẫn còn nguyên.

**Hiệu ứng:** Logo mờ vào; dữ liệu từ chương trình chảy vào một biểu tượng file trên ổ cứng.

### Cảnh 2 · Nhắc lại (00:35 – 01:15)

**Màn hình:**

```csharp
var books = new List<string> { "Clean Code", "Refactoring" };
books.Add("Design Patterns");
```

**Lời thoại:**

> Nhớ lại dự án thư viện ở Level 10: bạn lưu tên sách trong một List. List nằm trong bộ nhớ của máy, gọi là RAM. RAM rất nhanh, nhưng mọi thứ trong đó mất đi khi chương trình kết thúc. Muốn giữ lâu dài, dữ liệu phải được ghi ra ổ cứng, dưới dạng file.

**Hiệu ứng:** List trong một ô "RAM"; khi bấm dừng chương trình, ô RAM trống trơn.

### Cảnh 3 · Đặt vấn đề (01:15 – 02:00)

**Màn hình:** Hai lần chạy chương trình nhật ký: lần 1 ghi "Hoc try/catch"; lần 2 mở lên thấy trống.

**Lời thoại:**

> Giả sử bạn viết chương trình nhật ký học tập. Hôm nay ghi "Học try catch". Ngày mai mở lên, bạn muốn thấy lại dòng đó và ghi thêm dòng mới. Với List, ngày mai sẽ trống. Mình cần một cách ghi ra file văn bản, và đọc lại từ file đó.

**Hiệu ứng:** Hai khung chạy cạnh nhau; khung thứ hai có dấu hỏi "dòng hôm qua đâu?".

### Cảnh 4 · Các lệnh của File (02:00 – 04:00)

**Màn hình:**

| Lệnh | Làm gì |
|---|---|
| File.WriteAllText(path, text) | Ghi đè cả file bằng text |
| File.WriteAllLines(path, mang) | Ghi đè, mỗi phần tử một dòng |
| File.AppendAllText(path, text) | Ghi thêm vào cuối file |
| File.ReadAllText(path) | Đọc cả file thành một chuỗi |
| File.ReadAllLines(path) | Đọc thành mảng, mỗi dòng một phần tử |
| File.Exists(path) | File có tồn tại không |

**Lời thoại:**

> C Sharp có sẵn class File với các lệnh làm việc với file văn bản. Tham số đầu tiên luôn là path, đường dẫn tới file.
>
> Ba lệnh ghi. WriteAllText ghi một chuỗi vào file; nếu file đã có, nội dung cũ bị xóa sạch và thay bằng nội dung mới. WriteAllLines cũng ghi đè, nhưng nhận một mảng, mỗi phần tử thành một dòng. AppendAllText thì khác: giữ nguyên nội dung cũ và ghi thêm vào cuối.
>
> Hai lệnh đọc. ReadAllText đọc cả file thành một chuỗi. ReadAllLines đọc thành mảng, mỗi dòng là một phần tử, rất tiện để duyệt bằng foreach.
>
> Và File chấm Exists kiểm tra file có tồn tại không, trả về true hoặc false.

**Hiệu ứng:** Mỗi dòng bảng có minh họa nhỏ: WriteAllText xóa trang cũ rồi viết trang mới; AppendAllText viết thêm dòng dưới cùng; ReadAllLines tách các dòng vào các ngăn mảng.

### Cảnh 5 · Đoán trước (04:00 – 04:45)

**Màn hình:**

```csharp
string path = "ghi-chu.txt";
File.WriteAllText(path, "Dong 1\n");
File.AppendAllText(path, "Dong 2\n");
string[] lines = File.ReadAllLines(path);
Console.WriteLine($"Co {lines.Length} dong");
Console.WriteLine(File.Exists("khong-co.txt"));
```

Đếm ngược 5 giây.

**Lời thoại:**

> Bạn thử đoán: chương trình in ra số dòng bằng bao nhiêu, và dòng cuối in True hay False? [dừng 5 giây]

**Hiệu ứng:** Hai lệnh ghi nhấp nháy luân phiên.

### Cảnh 6 · Giải thích (04:45 – 06:15)

**Màn hình:** Kết quả:

```text
Co 2 dong
False
```

Nội dung file ghi-chu.txt hiện bên cạnh: `Dong 1` / `Dong 2`.

**Lời thoại:**

> Kết quả là 2 dòng, và False.
>
> WriteAllText tạo file ghi-chu chấm txt, ghi "Dòng 1" kèm gạch chéo ngược n để xuống dòng. AppendAllText ghi thêm "Dòng 2" vào cuối, không xóa dòng cũ. ReadAllLines đọc file thành mảng hai phần tử, nên Length bằng 2.
>
> File chấm Exists của "khong-co.txt" trả về False, vì không có file nào tên như vậy.
>
> Bạn đoán: nếu chạy chương trình này lần thứ hai, số dòng là 2 hay 4? [dừng 3 giây] Vẫn là 2, vì lệnh đầu tiên WriteAllText ghi đè cả file, xóa hết những gì lần trước để lại.

**Hiệu ứng:** Tờ file được tạo, dòng 1 hiện ra, dòng 2 thêm vào dưới. Lần chạy thứ hai: tờ file bị xóa trắng rồi viết lại từ đầu.

### Cảnh 7 · File nằm ở đâu, và đọc số thập phân (06:15 – 08:00)

**Màn hình:** Cây thư mục: `HocCSharp/bin/Debug/net10.0/ghi-chu.txt`. Bên dưới:

```csharp
using System.Globalization;
double.TryParse("8.5", NumberStyles.Float, CultureInfo.InvariantCulture, out double d);
```

**Lời thoại:**

> Câu hỏi hay gặp: file ghi-chu chấm txt được tạo ở đâu? Khi chạy trong Rider, một đường dẫn ngắn như vậy nằm trong thư mục bin, Debug, net 10 chấm 0 bên trong project. Muốn mở xem, bạn chuột phải vào project, chọn Open In, rồi Explorer, và đi vào thư mục đó.
>
> Một lưu ý quan trọng khi đọc số từ file. Máy đặt vùng Việt Nam hiểu dấu phẩy là dấu thập phân, nên đọc chuỗi "8 chấm 5" có thể ra 85 hoặc báo lỗi. Với dữ liệu trong file, hãy luôn đọc số theo định dạng chung: dùng double chấm TryParse với NumberStyles chấm Float và CultureInfo chấm InvariantCulture, như trên màn hình. Nhớ thêm dòng using System chấm Globalization ở đầu file. Bài về nhà 13.7 sẽ cần mẹo này.

**Hiệu ứng:** Cây thư mục mở dần tới file ghi-chu.txt, file được khoanh vàng. Phần InvariantCulture tô vàng, so sánh "8.5 → 85 (vùng VN)" gạch đỏ với "8.5 → 8.5 (Invariant)" có dấu tích.

### Cảnh 8 · Thử thay đổi: đọc file không tồn tại (08:00 – 09:00)

**Màn hình:**

```csharp
string text = File.ReadAllText("khong-co.txt");
```

Khung Run: `FileNotFoundException`. Sau đó:

```csharp
if (File.Exists("khong-co.txt"))
    Console.WriteLine(File.ReadAllText("khong-co.txt"));
else
    Console.WriteLine("Chua co file");
```

**Lời thoại:**

> Thử đọc một file không tồn tại bằng ReadAllText. Bạn đoán chuyện gì xảy ra? [dừng 3 giây] Chương trình crash với FileNotFoundException, lỗi không tìm thấy file. Cách phòng tránh đơn giản là kiểm tra File chấm Exists trước khi đọc. Đây cũng chính là cách dự án thư viện ở bài 13.8 phân biệt lần chạy đầu tiên, chưa có file, với những lần chạy sau.

**Hiệu ứng:** Lệnh đọc đi tìm file, không thấy, bóng đỏ FileNotFoundException bật ra. Phiên bản có if: người gác Exists chặn lại và rẽ sang nhánh "Chua co file".

### Cảnh 9 · Ba lỗi hay gặp (09:00 – 10:10)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| Dữ liệu cũ bị mất | Dùng WriteAllText/WriteAllLines (ghi đè) thay vì AppendAllText |
| Các dòng ghi thêm dính liền nhau | Thiếu xuống dòng: thêm "\n" hoặc Environment.NewLine |
| Crash FileNotFoundException | Kiểm tra File.Exists trước khi đọc |

**Lời thoại:**

> Ba lỗi hay gặp. Thứ nhất, dữ liệu cũ bị mất: bạn dùng lệnh ghi đè trong khi muốn ghi thêm. Thứ hai, các dòng ghi thêm bằng AppendAllText dính liền nhau trên một dòng: AppendAllText không tự xuống dòng, bạn phải thêm gạch chéo ngược n, hoặc Environment chấm NewLine, vào cuối chuỗi. Thứ ba, crash khi đọc vì không tìm thấy file: kiểm tra File chấm Exists trước.

**Hiệu ứng:** Mỗi thẻ lật ra khi giọng đọc tới; thẻ đang nói có viền vàng.

### Cảnh 10 · Làm mẫu trong Rider (10:10 – 13:20)

**Màn hình:** Mô phỏng Rider, 6 bước "Bước N/6":

1. Mở Program.cs, Ctrl + A, Delete.
2. Gõ `string path = "nhat-ky.txt";` và `File.WriteAllLines(path, new[] { "Hoc try/catch", "Hoc doc ghi file" });`.
3. Cố ý gõ `File.AppendAllText(path, "On tap");` (không có xuống dòng), rồi đọc bằng ReadAllLines và in: dòng 3 vẫn đúng, nhưng chạy thêm lần nữa với Append thứ hai thì hai chữ dính nhau. Sửa thành `"On tap" + Environment.NewLine`.
4. Đọc `string[] lines = File.ReadAllLines(path);` và in có đánh số bằng vòng for.
5. Chạy: 3 dòng có đánh số.
6. Chuột phải project → Open In → Explorer, mở `bin\Debug\net10.0`, mở file `nhat-ky.txt` bằng Notepad để thấy nội dung thật.

**Lời thoại:**

> Bây giờ mình làm trong Rider.
>
> Bước một: mở Program chấm xi ét, Control cộng A rồi Delete.
>
> Bước hai: tạo biến path là "nhat-ky.txt". Dùng File chấm WriteAllLines ghi hai dòng: "Học try catch" và "Học đọc ghi file".
>
> Bước ba: ghi thêm dòng thứ ba bằng AppendAllText với chữ "Ôn tập". Mình cố ý không thêm ký tự xuống dòng ở cuối. Lần này kết quả vẫn ổn, vì WriteAllLines đã để sẵn một dấu xuống dòng sau dòng cuối. Nhưng nếu gọi Append thêm lần nữa, chữ mới sẽ dính ngay vào sau chữ "Ôn tập". Vì vậy mình sửa thành "Ôn tập" cộng Environment chấm NewLine, ký tự xuống dòng chuẩn của hệ điều hành.
>
> Bước bốn: đọc lại bằng File chấm ReadAllLines vào mảng lines, rồi in có đánh số bằng vòng for.
>
> Bước năm: chạy, thấy ba dòng có đánh số.
>
> Bước sáu: xem file thật trên ổ cứng. Chuột phải vào project, chọn Open In, Explorer. Đi vào thư mục bin, Debug, net 10 chấm 0, bạn sẽ thấy file nhat-ky chấm txt. Mở bằng Notepad: đúng ba dòng chương trình đã ghi.

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào các lệnh File, Environment.NewLine, khung Run, menu chuột phải Open In → Explorer, cửa sổ thư mục và Notepad. Phím tắt hiện thành biểu tượng phím.

### Cảnh 11 · Bài tập 13.6 (13:20 – 14:10)

**Màn hình:** Đề bài tập 13.6 "Nhật ký học tập": ghi 2 dòng vào file `nhat-ky.txt` bằng `File.WriteAllLines`, ghi thêm dòng thứ 3 bằng `File.AppendAllText`, sau đó đọc lại và in có đánh số.

```text
File co 3 dong:
1. Hoc try/catch
2. Hoc doc ghi file
3. On tap Level 12
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải của bài tập 13.6 trên dashboard".

**Lời thoại:**

> Giờ đến bài tập 13.6. Bạn ghi hai dòng vào file nhat-ky chấm txt bằng WriteAllLines, ghi thêm dòng thứ ba "Ôn tập Level 12" bằng AppendAllText, rồi đọc lại và in số dòng cùng danh sách có đánh số, đúng như mẫu.
>
> Video không giải bài này. Bạn tạm dừng và tự làm. Cần xem lời giải thì bấm nút Bài giải bên cạnh bài tập trên dashboard.

**Hiệu ứng:** Đề bài giữ yên. Cuối cảnh hiện "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết (14:10 – 14:55)

**Màn hình:** Thẻ tóm tắt:

- WriteAllText / WriteAllLines: ghi đè · AppendAllText: ghi thêm
- ReadAllText: một chuỗi · ReadAllLines: mảng dòng
- File.Exists trước khi đọc
- File nằm trong bin/Debug/net10.0
- Số từ file: CultureInfo.InvariantCulture

Bên dưới: "Bài về nhà: 13.7 Đọc file điểm, bỏ qua dòng lỗi · 13.8 Dự án thư viện · Mốc 4 (nhiệm vụ bắt buộc)".

**Lời thoại:**

> Tóm lại, WriteAllText và WriteAllLines ghi đè, AppendAllText ghi thêm vào cuối. ReadAllText đọc cả file thành chuỗi, ReadAllLines đọc thành mảng các dòng. Luôn kiểm tra File chấm Exists trước khi đọc, và đọc số từ file theo định dạng chung. Sau bài tập 13.6, bạn làm bài về nhà 13.7 và 13.8. Bài 13.8 là mốc 4 của dự án thư viện và là nhiệm vụ bắt buộc. Hẹn gặp bạn ở bài sau: lưu đối tượng bằng JSON.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| CultureInfo.InvariantCulture | Cơn chơ In phô chấm In ve ri ần Cơn chơ |
| NumberStyles.Float | Nam bơ Xtai chấm Phlốt |
| System.Globalization | Xít tầm chấm Glâu bồ lai dê sần |
| Environment.NewLine | En vai rần mần chấm Niu Lai |
| FileNotFoundException | Phai Nót Phao ích xép sần |
| File.WriteAllLines | Phai chấm Rai On Lai |
| File.WriteAllText | Phai chấm Rai On Téc |
| File.AppendAllText | Phai chấm Ơ pen On Téc |
| File.ReadAllLines | Phai chấm Rít On Lai |
| File.ReadAllText | Phai chấm Rít On Téc |
| File.Exists | Phai chấm Ích dít |
| WriteAllLines | Rai On Lai |
| WriteAllText | Rai On Téc |
| AppendAllText | Ơ pen On Téc |
| ReadAllLines | Rít On Lai |
| ReadAllText | Rít On Téc |
| double.TryParse | đấp bồ chấm Trai pác |
| Open In | Âu pần In |
| Explorer | Ích xplo rơ |
| Notepad | Nốt pét |
| Exists | Ích dít |
| File | Phai |
| path | pát |
| Length | Leng |
| RAM | ram |
| Debug | Đi bấc |
| bin | bin |
| foreach | pho ít |
| True | Tru |
| False | Phôn |
| true | tru |
| false | phôn |
| using | diu ding |
| List | Lít |

## Thông tin dựng video

- The one message: "Write ghi de, Append ghi them, Read doc lai; kiem tra File.Exists truoc khi doc."
- Thư mục: `kich-ban/Level 13 - Bai hoc 3 - Doc va ghi file van ban`
