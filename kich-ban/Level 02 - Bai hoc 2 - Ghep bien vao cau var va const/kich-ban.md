# Kịch bản video – Level 2 · Bài học 2: Ghép biến vào câu, var và const

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 2 · Ghép biến vào câu, var và const (mã `t2b`) |
| Người xem | Đã biết tạo biến, đổi giá trị, in biến |
| Mục tiêu sau video | In câu chứa giá trị biến bằng $"...{bien}..."; biết cách nối bằng +; dùng var để máy tự đoán kiểu; dùng const cho hằng số |
| Thời lượng ước tính | khoảng 14 phút |
| Bài tập cuối video | Bài tập 2.3 "Thẻ nhân viên"; bài về nhà 2.7, 2.8, 2.9 (nhiệm vụ bắt buộc: Dự án thư viện mốc 1) |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 2 · Bài 2", tiêu đề "Ghép biến vào câu, var và const". Mục tiêu:

- In câu có giá trị biến ở giữa
- Để máy tự đoán kiểu với var
- Tạo hằng số với const

**Lời thoại:**

> Chào bạn. Ở bài trước, bạn đã cất dữ liệu vào biến và in ra từng biến một. Nhưng thực tế mình hay cần in cả một câu có giá trị biến nằm ở giữa, ví dụ "Sách Clean Code, còn 3 bản". Hôm nay mình học cách làm điều đó, kèm hai từ khóa hữu ích là var và const.

**Hiệu ứng:** Logo mờ vào; ba mục tiêu hiện lần lượt.

### Cảnh 2 · Nhắc lại bài trước (00:35 – 01:20)

**Màn hình:**

```csharp
int soBan = 3;
Console.WriteLine(soBan);
```

Chiếc hộp soBan chứa số 3.

**Lời thoại:**

> Nhắc lại: biến là chiếc hộp có tên. int soBan bằng 3 tạo hộp soBan chứa số 3, và Console chấm WriteLine soBan, không có nháy kép, in ra số 3. Còn có nháy kép thì máy in chữ soBan. Hôm nay mình sẽ kết hợp cả chữ cố định lẫn giá trị biến trong cùng một câu.

**Hiệu ứng:** Hộp soBan mở, số 3 bay ra khung kết quả.

### Cảnh 3 · Đặt vấn đề (01:20 – 02:10)

**Màn hình:** Câu cần in:

```text
Sach: Clean Code - con 3 ban
```

Phần "Clean Code" và "3" tô vàng, nhãn "lấy từ biến".

**Lời thoại:**

> Mình muốn in dòng này: Sách, hai chấm, Clean Code, gạch ngang, còn 3 bản. Phần "Clean Code" nằm trong biến tenSach, số 3 nằm trong biến soBan. Phần còn lại là chữ cố định. Nếu để tên biến trong dấu nháy kép, máy sẽ in tên biến chứ không in giá trị. Nếu để ngoài dấu nháy, thì chữ cố định lại không có chỗ. Vậy làm sao trộn chữ và biến vào cùng một câu?

**Hiệu ứng:** Hai phần tô vàng nối mũi tên về hai hộp tenSach và soBan; phần chữ cố định có nhãn "chữ cố định".

### Cảnh 4 · String interpolation: dấu $ và ngoặc nhọn (02:10 – 04:00)

**Màn hình:**

```csharp
string tenSach = "Clean Code";
int soBan = 3;
Console.WriteLine($"Sach: {tenSach} - con {soBan} ban");
```

Nhãn: `$` (bật chế độ thay giá trị) · `{tenSach}` (chỗ trống để điền giá trị).

**Lời thoại:**

> Cách làm là đặt ký tự đô la ngay trước dấu nháy kép mở. Khi có dấu đô la, bên trong chuỗi bạn được phép mở cặp ngoặc nhọn và viết tên biến vào đó. Lúc chạy, máy sẽ thay cả cặp ngoặc nhọn bằng giá trị của biến.
>
> Bạn có thể hình dung chuỗi như một tờ giấy mẫu có các ô trống. Dấu đô la nói với máy: tờ giấy này có ô trống cần điền. Mỗi cặp ngoặc nhọn là một ô trống, và tên biến bên trong cho biết lấy giá trị từ hộp nào để điền vào.
>
> Cách viết này có tên tiếng Anh là string interpolation. Ngoài tên biến, trong ngoặc nhọn còn viết được cả phép tính, ví dụ soBan nhân 2.

**Hiệu ứng:** Ký tự $ tô vàng. Hai cặp ngoặc nhọn hiện thành hai ô trống trên tờ giấy mẫu; hộp tenSach và soBan "đổ" giá trị vào ô trống tương ứng.

### Cảnh 5 · Đoán trước (04:00 – 04:45)

**Màn hình:**

```csharp
string ten = "An";
int tuoi = 20;
Console.WriteLine($"{ten} nam nay {tuoi} tuoi, sang nam {tuoi + 1} tuoi");
```

Đếm ngược 5 giây.

**Lời thoại:**

> Bạn thử đoán: dòng này in ra câu gì? Chú ý ô trống thứ ba có một phép cộng. [dừng 5 giây]

**Hiệu ứng:** Ba cặp ngoặc nhọn nhấp nháy vàng.

### Cảnh 6 · Giải thích (04:45 – 06:15)

**Màn hình:** Kết quả:

```text
An nam nay 20 tuoi, sang nam 21 tuoi
```

**Lời thoại:**

> Kết quả là: An năm nay 20 tuổi, sang năm 21 tuổi.
>
> Máy đọc chuỗi từ trái sang phải. Gặp ô trống đầu tiên chứa ten, máy điền chữ An. Tiếp theo là chữ cố định "năm nay". Ô trống thứ hai chứa tuoi, máy điền 20. Ô trống thứ ba chứa tuoi cộng 1: máy tính trước, 20 cộng 1 bằng 21, rồi mới điền 21.
>
> Để ý biến tuoi vẫn là 20; phép cộng trong ngoặc nhọn chỉ tính ra một con số để in, không đổi giá trị trong hộp.

**Hiệu ứng:** Mỗi ô trống lần lượt được thay bằng giá trị; ở ô thứ ba hiện phép tính nhỏ "20 + 1 = 21" trước khi điền. Hộp tuoi vẫn hiện số 20.

### Cảnh 7 · Cách cũ: nối chuỗi bằng dấu + (06:15 – 07:15)

**Màn hình:**

```csharp
Console.WriteLine("Sach: " + tenSach + " - con " + soBan + " ban");
```

**Lời thoại:**

> Có một cách cũ hơn mà bạn sẽ gặp trong nhiều tài liệu: nối chuỗi bằng dấu cộng. Mỗi đoạn chữ cố định nằm trong dấu nháy kép riêng, rồi nối với biến bằng dấu cộng. Kết quả giống hệt cách dùng dấu đô la. Nhưng như bạn thấy, rất nhiều dấu nháy và dấu cộng, dễ quên khoảng trắng ở hai đầu mỗi đoạn. Trong khóa này, mình ưu tiên cách dấu đô la vì dễ đọc hơn.

**Hiệu ứng:** Các khoảng trắng ở đầu và cuối mỗi đoạn chữ được đánh dấu ô vàng nhỏ; so sánh song song với dòng dùng $.

### Cảnh 8 · var và const (07:15 – 08:50)

**Màn hình:**

```csharp
var thanhPho = "Ha Noi";  // string
var soLuong = 10;         // int
const double Pi = 3.14;
// Pi = 3;  -> loi, khong chay duoc
```

**Lời thoại:**

> Hai từ khóa mới. Từ khóa var cho phép bạn không cần ghi kiểu, máy tự đoán từ giá trị ban đầu. var thanhPho bằng chữ "Hà Nội", máy hiểu đây là string. var soLuong bằng 10, máy hiểu là int. Sau khi đoán, kiểu đó cố định: hộp soLuong vẫn chỉ chứa được số nguyên.
>
> Từ khóa const tạo ra hằng số: giá trị được đặt một lần và không bao giờ đổi được nữa. Ví dụ số Pi bằng 3 chấm 14. Nếu sau đó bạn viết Pi bằng 3, bạn đoán điều gì xảy ra? [dừng 3 giây] Rider báo lỗi ngay, và chương trình không chạy. Dùng const cho những giá trị không bao giờ thay đổi giúp bạn không vô tình sửa nhầm.

**Hiệu ứng:** Với var: dấu hỏi trên nắp hộp chuyển thành "string" và "int". Với const: hộp Pi có ổ khóa; dòng `Pi = 3;` bị gạch đỏ.

### Cảnh 9 · Ba lỗi hay gặp (08:50 – 09:50)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| In ra nguyên chữ {tenSach} | Thiếu dấu $ trước dấu nháy mở |
| Gạch đỏ khi gán lại hằng số | Biến const không đổi được; bỏ const nếu cần đổi |
| Câu bị dính chữ khi nối bằng + | Thiếu khoảng trắng trong đoạn chữ cố định |

**Lời thoại:**

> Ba lỗi hay gặp. Thứ nhất, màn hình in ra nguyên chữ ngoặc nhọn tenSach: bạn quên dấu đô la trước dấu nháy mở, nên máy coi ngoặc nhọn là chữ bình thường. Thứ hai, Rider gạch đỏ khi gán lại một hằng số: biến const không đổi được; nếu thật sự cần đổi thì bỏ chữ const. Thứ ba, nối chuỗi bằng dấu cộng mà chữ bị dính vào nhau: thiếu khoảng trắng ở đầu hoặc cuối đoạn chữ cố định.

**Hiệu ứng:** Mỗi thẻ lật ra khi giọng đọc tới; thẻ đang nói có viền vàng.

### Cảnh 10 · Làm mẫu trong Rider (09:50 – 12:40)

**Màn hình:** Mô phỏng Rider, 6 bước "Bước N/6":

1. Mở Program.cs, Ctrl + A, Delete.
2. Gõ hai biến `string tenSach = "Clean Code";` và `int soBan = 3;`.
3. Gõ `Console.WriteLine($"Sach: {tenSach} - con {soBan} ban");` — Rider tô màu khác cho phần trong ngoặc nhọn và gợi ý tên biến.
4. Bấm Shift + F10: khung Run hiện câu đầy đủ. Đổi `soBan = 10;` ở dòng 2, chạy lại: câu đổi theo.
5. Cố ý xóa dấu `$`: Rider không báo lỗi nhưng khung Run hiện nguyên `{tenSach}` và `{soBan}`.
6. Gõ lại `$`, chạy lại đúng. Thêm `const double Pi = 3.14;` và `Pi = 3;`: gạch đỏ; xóa dòng gán lại.

**Lời thoại:**

> Bây giờ mình làm trong Rider.
>
> Bước một: mở Program chấm xi ét, Control cộng A rồi Delete.
>
> Bước hai: tạo hai biến, string tenSach bằng "Clean Code", và int soBan bằng 3.
>
> Bước ba: gõ Console chấm WriteLine, mở ngoặc, gõ dấu đô la rồi dấu nháy kép. Gõ "Sách, hai chấm, dấu cách", rồi mở ngoặc nhọn. Rider gợi ý tên biến, bạn chọn tenSach, đóng ngoặc nhọn. Gõ tiếp "gạch ngang còn", ngoặc nhọn soBan, rồi chữ "bản". Để ý Rider tô phần trong ngoặc nhọn bằng màu khác: đó là phần sẽ được thay bằng giá trị.
>
> Bước bốn: bấm Shift cộng F10, khung Run hiện câu đầy đủ. Giờ mình đổi số 3 ở dòng hai thành 10, chạy lại. Câu in ra đổi theo, mà không cần sửa dòng in. Đây chính là lợi ích của biến.
>
> Bước năm: mình cố ý xóa dấu đô la. Lần này Rider không gạch đỏ, vì chuỗi vẫn hợp lệ. Nhưng chạy lên thì khung Run hiện nguyên chữ ngoặc nhọn tenSach. Đây là lỗi khó thấy, vì máy không báo gì cả; chỉ có cách so kết quả mới phát hiện được.
>
> Bước sáu: gõ lại dấu đô la, chạy lại đúng. Cuối cùng mình thử const: tạo const double Pi bằng 3 chấm 14, rồi viết Pi bằng 3. Rider gạch đỏ ngay. Mình xóa dòng gán lại đi là xong.

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào ký tự $, phần trong ngoặc nhọn có màu khác, khung Run. Ở bước 5, khung Run có nhãn "không báo lỗi nhưng sai!". Phím tắt hiện thành biểu tượng phím.

### Cảnh 11 · Bài tập 2.3 (12:40 – 13:25)

**Màn hình:** Đề bài tập 2.3 "Thẻ nhân viên": với các biến cho sẵn, dùng `$"..."` in ra đúng dòng:

```csharp
string name = "Andrew";
int age = 25;
long salary = 15000000;
```

```text
Nhan vien Andrew, 25 tuoi, luong 15000000 VND
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải của bài tập 2.3 trên dashboard".

**Lời thoại:**

> Giờ đến bài tập 2.3. Dashboard cho sẵn ba biến: name, age và salary. Bạn dùng cách dấu đô la để in ra đúng một dòng: Nhân viên Andrew, 25 tuổi, lương mười lăm triệu VND, giống hệt dòng trên màn hình. Biến salary có kiểu long, là kiểu số nguyên chứa được số lớn hơn int; bạn dùng nó giống như int.
>
> Video không giải bài này. Bạn tạm dừng và tự làm nhé. Cần xem lời giải thì bấm nút Bài giải bên cạnh bài tập trên dashboard.

**Hiệu ứng:** Đề bài giữ yên, không có code lời giải. Cuối cảnh hiện "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết (13:25 – 14:05)

**Màn hình:** Thẻ tóm tắt:

- $"... {bien} ..." điền giá trị biến vào câu
- var: máy tự đoán kiểu
- const: hằng số, không đổi được

Bên dưới: "Bài về nhà: 2.7 var và const · 2.8 Hằng số hình tròn · 2.9 Dự án thư viện · Mốc 1 (nhiệm vụ bắt buộc)".

**Lời thoại:**

> Tóm lại, đặt dấu đô la trước chuỗi và viết biến trong ngoặc nhọn để điền giá trị vào câu. var để máy tự đoán kiểu, và const cho hằng số không bao giờ đổi. Sau bài tập 2.3, bạn mở tab Bài về nhà làm bài 2.7, 2.8 và 2.9. Bài 2.9 là mốc đầu tiên của dự án thư viện và là nhiệm vụ bắt buộc để mở Level 3. Hẹn gặp bạn ở Level 3: toán tử và biểu thức.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| string interpolation | x trinh in tơ pô lê sần |
| var | va |
| const | côn |
| int | in |
| long | loong |
| double | đấp bồ |
| string | x trinh |
| tenSach | tên sách |
| soBan | số bản |
| thanhPho | thành phố |
| soLuong | số lượng |
| salary | xa la ri |
| name | nêm |
| age | ết |
| Pi | Pi |
| Clean Code | Clin Cốt |
| VND | việt nam đồng |

## Thông tin dựng video

- The one message: "Dat $ truoc chuoi, viet bien trong { } de dien gia tri vao cau."
- Thư mục: `kich-ban/Level 02 - Bai hoc 2 - Ghep bien vao cau var va const`
