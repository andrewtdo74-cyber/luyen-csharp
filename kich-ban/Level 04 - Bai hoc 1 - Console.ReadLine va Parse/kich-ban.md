# Kịch bản video – Level 4 · Bài học 1: Console.ReadLine và Parse

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 4 · Console.ReadLine và Parse (mã `t4a`) |
| Người xem | Đã biết biến, toán tử, $"..." |
| Mục tiêu sau video | Đọc chữ người dùng gõ bằng Console.ReadLine(); hiểu ReadLine luôn trả về string; đổi sang số bằng int.Parse, double.Parse; ép kiểu (int), Convert.ToInt32, ToString() |
| Thời lượng ước tính | khoảng 15 phút |
| Bài tập cuối video | Bài tập 4.1 "Chào hỏi"; bài về nhà 4.2, 4.5 |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 4 · Bài 1", tiêu đề "Console.ReadLine và Parse". Mục tiêu:

- Cho người dùng gõ dữ liệu vào
- Đổi chữ thành số để tính
- Đổi qua lại giữa các kiểu

**Lời thoại:**

> Chào bạn, chào mừng đến Level 4. Đến giờ, chương trình của bạn chỉ nói một chiều: in ra những gì bạn đã viết sẵn. Hôm nay chương trình sẽ biết lắng nghe: người dùng gõ gì vào bàn phím, chương trình nhận được và xử lý tiếp.

**Hiệu ứng:** Logo mờ vào; biểu tượng bàn phím và mũi tên đi vào màn hình.

### Cảnh 2 · Nhắc lại Level 3 (00:35 – 01:15)

**Màn hình:**

```csharp
int tuoi = 25;
Console.WriteLine($"Nam sau ban {tuoi + 1} tuoi");
```

**Lời thoại:**

> Ở các level trước, giá trị của biến luôn do bạn viết sẵn trong code, như tuổi bằng 25. Muốn tính cho người khác, bạn phải sửa code và chạy lại. Một chương trình thật thì phải hỏi người dùng, rồi tính theo câu trả lời của họ.

**Hiệu ứng:** Số 25 có biểu tượng đinh ghim; sau đó đinh ghim biến thành dấu hỏi.

### Cảnh 3 · Đặt vấn đề (01:15 – 02:00)

**Màn hình:** Khung console:

```text
Nhap tuoi: _
```

Bong bóng: "Người dùng gõ 25 rồi Enter… chương trình lấy số đó bằng cách nào?"

**Lời thoại:**

> Mình muốn chương trình hiện chữ "Nhập tuổi", chờ người dùng gõ một con số rồi bấm Enter, sau đó tính tuổi năm sau. Có hai việc cần học: một là cách lấy những gì người dùng gõ; hai là cách biến thứ lấy được thành con số để cộng trừ.

**Hiệu ứng:** Con trỏ nhấp nháy sau "Nhap tuoi: "; số 25 được gõ từng ký tự, phím Enter nảy lên.

### Cảnh 4 · Console.ReadLine luôn trả về chữ (02:00 – 03:45)

**Màn hình:**

```csharp
Console.Write("Nhap ten: ");
string name = Console.ReadLine();
Console.WriteLine($"Chao {name}");
```

Nhãn: "ReadLine() → luôn là string".

**Lời thoại:**

> Lệnh để lấy dữ liệu người dùng gõ là Console chấm ReadLine, kèm cặp ngoặc tròn rỗng. Khi máy chạy tới lệnh này, chương trình dừng lại và chờ. Người dùng gõ bao nhiêu chữ cũng được, đến khi bấm Enter thì toàn bộ dòng vừa gõ được trả về cho chương trình. Bạn cất nó vào một biến để dùng tiếp.
>
> Để ý dòng đầu dùng Console chấm Write chứ không phải WriteLine. Nhờ vậy câu hỏi và chỗ gõ nằm trên cùng một dòng, nhìn tự nhiên hơn. Bạn đã học điều này ở Level 1.
>
> Và đây là điểm mấu chốt: Console chấm ReadLine luôn trả về kiểu string, tức là chữ. Kể cả khi người dùng gõ số 25, thứ chương trình nhận được vẫn là chuỗi gồm hai ký tự, số 2 và số 5, chứ không phải con số hai mươi lăm.

**Hiệu ứng:** Mô phỏng chạy: câu hỏi hiện, chương trình "đứng chờ" (biểu tượng đồng hồ cát), người dùng gõ "Andrew" + Enter, chữ Andrew bay vào hộp name. Sau đó gõ "25": hộp nhận "25" có viền dấu nháy kép và nhãn "string".

### Cảnh 5 · Đoán trước (03:45 – 04:30)

**Màn hình:**

```csharp
string s = "25";
Console.WriteLine(s + 1);
```

Đếm ngược 5 giây.

**Lời thoại:**

> Bạn thử đoán: biến s chứa chuỗi "25". Dòng thứ hai lấy s cộng 1. Máy sẽ in ra 26, hay in ra cái gì khác? [dừng 5 giây]

**Hiệu ứng:** Dấu nháy kép quanh "25" nhấp nháy.

### Cảnh 6 · Chữ cộng số và cách đổi sang số (04:30 – 06:30)

**Màn hình:** Kết quả: `251`. Sau đó:

```csharp
Console.Write("Nhap tuoi: ");
int age = int.Parse(Console.ReadLine());
Console.WriteLine($"Nam sau ban {age + 1} tuoi");
```

**Lời thoại:**

> Máy in ra 251, không phải 26. Vì s là chữ, nên dấu cộng không còn là phép cộng số, mà là phép nối chữ: chuỗi "25" nối thêm ký tự 1 thành "251". Đây chính là lý do không thể dùng thẳng kết quả của ReadLine để tính toán.
>
> Cách giải quyết là đổi chữ thành số bằng int chấm Parse. Parse nghĩa là phân tích. int chấm Parse nhận vào một chuỗi như "25", đọc nó và trả lại con số nguyên 25.
>
> Trong đoạn code trên màn hình, mình lồng hai lệnh vào nhau: Console chấm ReadLine nằm bên trong ngoặc của int chấm Parse. Máy làm lệnh bên trong trước: chờ người dùng gõ và lấy chuỗi. Sau đó int chấm Parse đổi chuỗi đó thành số, và cất vào biến age kiểu int. Bây giờ age cộng 1 là phép cộng số thật sự.
>
> Với số có phần lẻ như chiều cao, bạn dùng double chấm Parse theo cách tương tự.

**Hiệu ứng:** "25" + 1 hiện thành hai mảnh chữ ghép lại "251" (dấu X đỏ). Sau đó int.Parse hiện như một cái máy: chuỗi "25" đi vào, số 25 (không có nháy) đi ra. Các lớp ngoặc lồng nhau được tô hai màu, bên trong chạy trước.

### Cảnh 7 · Ép kiểu, Convert và ToString (06:30 – 08:10)

**Màn hình:**

```csharp
double d = 9.8;
int i = (int)d;               // 9  cat bo phan le
int j = Convert.ToInt32(d);   // 10 lam tron
string s = i.ToString();      // "9"
```

**Lời thoại:**

> Ngoài đổi chữ sang số, đôi khi bạn cần đổi giữa các kiểu số với nhau, hoặc đổi số sang chữ.
>
> Từ double sang int có hai cách, cho kết quả khác nhau. Cách thứ nhất là ép kiểu, viết chữ int trong ngoặc trước biến. Nó cắt bỏ phần lẻ, không làm tròn: 9 chấm 8 thành 9. Cách thứ hai là Convert chấm ToInt32. Nó làm tròn: 9 chấm 8 thành 10.
>
> Chiều ngược lại, từ số sang chữ, bạn dùng chấm ToString. Biến i là số 9, i chấm ToString trả về chuỗi "9".

**Hiệu ứng:** Số 9.8 đi qua hai cánh cửa: cửa "(int)" có kéo cắt phần .8 → 9; cửa "Convert.ToInt32" có mũi tên làm tròn → 10. Cuối cùng số 9 được "bọc" dấu nháy kép thành "9".

### Cảnh 8 · Thử thay đổi (08:10 – 09:10)

**Màn hình:** Chương trình hỏi tuổi chạy hai lần: lần 1 gõ `25` → `Nam sau ban 26 tuoi`; lần 2 gõ `hai muoi` → khung Run hiện lỗi đỏ, chương trình dừng.

**Lời thoại:**

> Thử chạy chương trình hỏi tuổi hai lần. Lần đầu gõ 25, chương trình in "Năm sau bạn 26 tuổi". Lần thứ hai, bạn đoán xem chuyện gì xảy ra nếu gõ chữ "hai mươi"? [dừng 3 giây] Chương trình dừng hẳn và báo lỗi đỏ, vì int chấm Parse không biết đổi chữ "hai mươi" thành số. Hiện tượng chương trình dừng giữa chừng vì lỗi gọi là crash. Ở bài sau, bạn sẽ học cách chống crash bằng TryParse.

**Hiệu ứng:** Lần 2: khung Run rung nhẹ, dòng lỗi đỏ có chữ FormatException được khoanh lại; nhãn "crash".

### Cảnh 9 · Ba lỗi hay gặp (09:10 – 10:20)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| 25 + 1 ra 251 | Quên Parse: đang cộng chuỗi |
| Gạch đỏ: không gán string vào int | Bọc ReadLine trong int.Parse( ) |
| Chương trình dừng, báo FormatException | Người dùng gõ không phải số; sẽ xử lý bằng TryParse |

**Lời thoại:**

> Ba lỗi hay gặp. Thứ nhất, cộng ra 251 thay vì 26: bạn quên đổi sang số, nên máy đang nối chữ. Thứ hai, viết int age bằng Console chấm ReadLine và Rider gạch đỏ: không thể cất chữ vào hộp số nguyên, phải bọc ReadLine trong int chấm Parse. Thứ ba, chương trình dừng và báo FormatException: người dùng đã gõ thứ không phải số. Bài sau mình sẽ xử lý trường hợp này.

**Hiệu ứng:** Mỗi thẻ lật ra khi giọng đọc tới; thẻ đang nói có viền vàng.

### Cảnh 10 · Làm mẫu trong Rider (10:20 – 13:20)

**Màn hình:** Mô phỏng Rider, 6 bước "Bước N/6":

1. Mở Program.cs, Ctrl + A, Delete.
2. Gõ `Console.Write("Nhap ten: ");` và `string name = Console.ReadLine();`.
3. Gõ `Console.Write("Nhap tuoi: ");` rồi cố ý gõ `int age = Console.ReadLine();`: Rider gạch đỏ; rê chuột thấy lỗi không chuyển string sang int.
4. Sửa thành `int age = int.Parse(Console.ReadLine());`; gõ `Console.WriteLine($"Chao {name}, nam sau ban {age + 1} tuoi");`.
5. Bấm Shift + F10: khung Run dừng ở "Nhap ten: ", con trỏ nhấp nháy. Bấm vào khung Run, gõ Andrew, Enter; gõ 25, Enter.
6. Khung Run hiện `Chao Andrew, nam sau ban 26 tuoi`.

**Lời thoại:**

> Bây giờ mình làm trong Rider.
>
> Bước một: mở Program chấm xi ét, Control cộng A rồi Delete.
>
> Bước hai: viết Console chấm Write "Nhập tên, hai chấm, dấu cách". Dòng dưới: string name bằng Console chấm ReadLine, ngoặc rỗng, chấm phẩy.
>
> Bước ba: viết câu hỏi "Nhập tuổi". Rồi mình cố ý viết int age bằng Console chấm ReadLine. Rider gạch đỏ ngay. Rê chuột vào, Rider báo không thể chuyển kiểu string sang int.
>
> Bước bốn: sửa lại, bọc Console chấm ReadLine bên trong int chấm Parse. Để ý số dấu ngoặc: ngoặc của Parse mở trước và đóng sau cùng. Rồi viết lệnh in lời chào và tuổi năm sau.
>
> Bước năm: bấm Shift cộng F10. Lần này khung Run hiện "Nhập tên" rồi đứng yên, con trỏ nhấp nháy: chương trình đang chờ bạn. Bạn bấm chuột vào khung Run, gõ tên của mình, bấm Enter. Chương trình hỏi tiếp tuổi, bạn gõ 25, Enter.
>
> Bước sáu: khung Run in ra lời chào kèm tuổi năm sau là 26. Chương trình của bạn vừa nói chuyện hai chiều với người dùng.

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào đường gạch đỏ, các cặp ngoặc lồng nhau (tô hai màu), khung Run với con trỏ nhấp nháy, và phần chữ người dùng gõ (màu khác). Phím Enter hiện thành biểu tượng phím mỗi lần bấm.

### Cảnh 11 · Bài tập 4.1 (13:20 – 14:05)

**Màn hình:** Đề bài tập 4.1 "Chào hỏi": hỏi tên người dùng rồi in `Xin chao, <ten>!`. Dòng có sẵn:

```csharp
Console.Write("Ten ban la gi? ");
```

Kết quả mẫu (chữ Andrew là phần người dùng gõ):

```text
Ten ban la gi? Andrew
Xin chao, Andrew!
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải của bài tập 4.1 trên dashboard".

**Lời thoại:**

> Giờ đến bài tập 4.1. Dashboard cho sẵn dòng hỏi "Tên bạn là gì?". Bạn viết tiếp để lấy tên người dùng gõ vào, rồi in ra "Xin chào", dấu phẩy, tên đó, và dấu chấm than. Khi chạy thử, chữ Andrew trên màn hình là phần người dùng gõ.
>
> Video không giải bài này. Bạn tạm dừng và tự làm. Cần xem lời giải thì bấm nút Bài giải bên cạnh bài tập trên dashboard.

**Hiệu ứng:** Đề bài giữ yên; chữ Andrew trong kết quả mẫu có màu khác, nhãn "người dùng gõ". Cuối cảnh hiện "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết (14:05 – 14:45)

**Màn hình:** Thẻ tóm tắt:

- Console.ReadLine() chờ người dùng gõ, luôn trả về string
- int.Parse / double.Parse: chữ → số
- (int) cắt phần lẻ · Convert.ToInt32 làm tròn · ToString(): số → chữ

Bên dưới: "Bài về nhà: 4.2 Tính tuổi · 4.5 (int) hay Convert?"

**Lời thoại:**

> Tóm lại, Console chấm ReadLine chờ người dùng gõ và luôn trả về chữ. Muốn tính toán thì đổi sang số bằng int chấm Parse hoặc double chấm Parse. Ép kiểu int cắt bỏ phần lẻ, Convert chấm ToInt32 làm tròn, và ToString đổi số thành chữ. Sau bài tập 4.1, bạn làm bài về nhà 4.2 và 4.5. Hẹn gặp bạn ở bài sau: TryParse và định dạng số.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| Console.ReadLine | Con xôn chấm Rít lai |
| ReadLine | Rít lai |
| int.Parse | in chấm Pác |
| double.Parse | đấp bồ chấm Pác |
| Parse | Pác |
| TryParse | Trai pác |
| Convert.ToInt32 | Con vớt chấm Tu In ba hai |
| ToString | Tu x trinh |
| FormatException | Pho mát ích xép sần |
| crash | cra sờ |
| string | x trinh |
| int | in |
| double | đấp bồ |
| name | nêm |
| age | ết |
| Andrew | En đru |

## Thông tin dựng video

- The one message: "ReadLine luon tra ve chu; muon tinh thi doi sang so bang int.Parse."
- Thư mục: `kich-ban/Level 04 - Bai hoc 1 - Console.ReadLine va Parse`
