# Kịch bản video – Level 5 · Bài học 2: switch và toán tử ba ngôi

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 5 · switch và toán tử ba ngôi (mã `t5b`) |
| Người xem | Đã biết if / else if / else, toán tử so sánh |
| Mục tiêu sau video | Viết switch với case, break, default; gom nhiều case; viết switch expression với =>, or, _; dùng toán tử ba ngôi dieu_kien ? a : b |
| Thời lượng ước tính | khoảng 15 phút |
| Bài tập cuối video | Bài tập 5.5 "Tên tháng"; bài về nhà 5.6 |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 5 · Bài 2", tiêu đề "switch và toán tử ba ngôi". Mục tiêu:

- Chọn nhánh theo một giá trị cụ thể
- Viết gọn bằng switch expression
- Chọn một trong hai giá trị trên một dòng

**Lời thoại:**

> Chào bạn. Ở bài trước, bạn đã dùng if, else if, else để chương trình tự chọn nhánh. Hôm nay mình học thêm hai cách viết khác, gọn hơn trong những tình huống cụ thể: switch, khi chọn theo từng giá trị, và toán tử ba ngôi, khi chỉ cần chọn một trong hai giá trị.

**Hiệu ứng:** Logo mờ vào; một tổng đài với nhiều đường rẽ hiện cạnh tiêu đề.

### Cảnh 2 · Nhắc lại bài trước (00:35 – 01:15)

**Màn hình:**

```csharp
if (score >= 80) Console.WriteLine("Gioi");
else if (score >= 65) Console.WriteLine("Kha");
else Console.WriteLine("Trung binh");
```

**Lời thoại:**

> Nhắc lại: chuỗi else if xét điều kiện từ trên xuống, và dừng ở nhánh đúng đầu tiên. Cách này rất linh hoạt, vì mỗi nhánh có thể là một điều kiện bất kỳ, như lớn hơn hoặc bằng 80. Nhưng có những lúc nó trở nên dài dòng không cần thiết.

**Hiệu ứng:** Mũi tên đi qua chuỗi điều kiện như bài trước.

### Cảnh 3 · Đặt vấn đề (01:15 – 02:05)

**Màn hình:**

```csharp
if (day == 1) Console.WriteLine("Thu Hai");
else if (day == 2) Console.WriteLine("Thu Ba");
else if (day == 3) Console.WriteLine("Thu Tu");
// ... them 4 nhanh nua
```

**Lời thoại:**

> Giả sử bạn đổi số thứ tự ngày thành tên ngày: 1 là thứ Hai, 2 là thứ Ba, và cứ thế đến 7. Viết bằng if thì phải lặp đi lặp lại "day bằng bằng" tới bảy lần. Mọi nhánh đều so sánh cùng một biến với một giá trị cụ thể. Với kiểu tình huống này, C Sharp có một cấu trúc chuyên dụng gọn hơn: switch.

**Hiệu ứng:** Phần "day ==" lặp lại được tô vàng ở mỗi dòng, nhân lên thành bảy bản.

### Cảnh 4 · Câu lệnh switch (02:05 – 04:00)

**Màn hình:**

```csharp
int day = 3;
switch (day)
{
    case 1: Console.WriteLine("Thu Hai"); break;
    case 2: Console.WriteLine("Thu Ba"); break;
    case 6:
    case 7: Console.WriteLine("Cuoi tuan"); break;
    default: Console.WriteLine("Ngay khac"); break;
}
```

**Lời thoại:**

> Câu lệnh switch hoạt động giống một tổng đài điện thoại. Bạn đưa vào một giá trị trong ngoặc tròn, ở đây là day. Máy so giá trị đó với từng nhãn case. Gặp nhãn khớp, máy chạy các lệnh sau dấu hai chấm của nhãn đó.
>
> Từ khóa break nghĩa là "thoát ra": chạy xong nhánh thì thoát khỏi switch. Trong C Sharp, mỗi nhánh có lệnh bắt buộc phải kết thúc bằng break.
>
> Muốn nhiều giá trị dùng chung một nhánh, bạn viết các nhãn case liền nhau: case 6, case 7, rồi mới tới lệnh. Ngày 6 hay ngày 7 đều in "Cuối tuần".
>
> Cuối cùng, nhánh default là "mặc định": chạy khi không có nhãn case nào khớp, giống vai trò của else.

**Hiệu ứng:** Giá trị day = 3 đi vào tổng đài, lần lượt đi qua case 1, case 2 (đèn đỏ), case 6, 7 (đèn đỏ), và rẽ vào default (đèn xanh). Từ khóa break hiện như cánh cửa thoát.

### Cảnh 5 · Đoán trước (04:00 – 04:40)

**Màn hình:** Cùng đoạn switch, với `day = 7`. Đếm ngược 5 giây.

**Lời thoại:**

> Bạn thử đoán: nếu day bằng 7, chương trình in ra gì? Và với day bằng 3 như trên màn hình thì sao? [dừng 5 giây]

**Hiệu ứng:** Hai giá trị 7 và 3 hiện ở đầu vào tổng đài.

### Cảnh 6 · Giải thích và switch expression (04:40 – 06:50)

**Màn hình:** Kết quả: 7 → `Cuoi tuan`; 3 → `Ngay khac`. Sau đó:

```csharp
string name = day switch
{
    1 => "Thu Hai",
    2 => "Thu Ba",
    6 or 7 => "Cuoi tuan",
    _ => "Ngay khac"
};
Console.WriteLine(name);
```

**Lời thoại:**

> Với day bằng 7, máy khớp nhãn case 7, dùng chung lệnh với case 6, in "Cuối tuần". Với day bằng 3, không có nhãn nào là 3, nên chạy default, in "Ngày khác".
>
> Từ C Sharp phiên bản 8, có một cách viết còn gọn hơn gọi là switch expression. Thay vì chạy lệnh trong từng nhánh, nó trả về một giá trị, và bạn cất giá trị đó vào biến.
>
> Cách đọc: day switch, rồi trong ngoặc nhọn là danh sách các cặp. Mỗi cặp gồm giá trị, dấu mũi tên tạo bởi dấu bằng và dấu lớn hơn, rồi kết quả. 1 cho ra "Thứ Hai", 2 cho ra "Thứ Ba". 6 or 7 nghĩa là 6 hoặc 7, cho ra "Cuối tuần". Dấu gạch dưới là "mọi trường hợp còn lại", giống default. Các cặp cách nhau bằng dấu phẩy, và cuối cả khối có dấu chấm phẩy.
>
> Không cần case, không cần break, không cần lặp lại lệnh in. Khi mỗi nhánh chỉ để chọn ra một giá trị, switch expression là cách gọn nhất.

**Hiệu ứng:** Kết quả hai lần chạy hiện cạnh nhau. Sau đó switch statement "co lại" thành switch expression: case biến mất, dấu : chuyển thành =>, break biến mất. Dấu _ có nhãn "còn lại".

### Cảnh 7 · Toán tử ba ngôi (06:50 – 08:20)

**Màn hình:**

```csharp
int n = 7;
string kq = n % 2 == 0 ? "Chan" : "Le";
Console.WriteLine(kq);   // Le
```

Nhãn: `dieu_kien ? gia_tri_neu_dung : gia_tri_neu_sai`.

**Lời thoại:**

> Công cụ thứ ba dành cho trường hợp đơn giản nhất: chọn một trong hai giá trị. Đó là toán tử ba ngôi, gọi vậy vì nó có ba phần.
>
> Phần một là điều kiện, ở đây là n phần trăm 2 bằng bằng 0. Phần hai đứng sau dấu chấm hỏi, là giá trị khi điều kiện đúng: "Chẵn". Phần ba đứng sau dấu hai chấm, là giá trị khi điều kiện sai: "Lẻ".
>
> Bạn có thể đọc nó như một câu hỏi: n chia hết cho 2 phải không? Nếu phải thì "Chẵn", không thì "Lẻ". Với n bằng 7, điều kiện sai, nên kq nhận chữ "Lẻ". Một dòng thay cho cả khối if else năm dòng.

**Hiệu ứng:** Ba phần tô ba màu; dấu ? và : phóng to. Điều kiện bật đèn đỏ, mũi tên chọn nhánh sau dấu :.

### Cảnh 8 · Thử thay đổi (08:20 – 09:20)

**Màn hình:**

```csharp
int tuoi = 16;
Console.WriteLine(tuoi >= 18 ? "Duoc vao" : "Chua du tuoi");
```

**Lời thoại:**

> Thử thêm một ví dụ: in "Được vào" nếu tuổi từ 18 trở lên, ngược lại in "Chưa đủ tuổi". Với tuổi bằng 16, bạn đoán kết quả là gì? [dừng 3 giây] Là "Chưa đủ tuổi". Để ý: toán tử ba ngôi có thể đặt thẳng vào trong ngoặc của WriteLine, vì nó cho ra một giá trị. Giờ đổi tuổi thành 20 và chạy lại, kết quả đổi thành "Được vào".

**Hiệu ứng:** Số 16 đổi thành 20; kết quả cập nhật.

### Cảnh 9 · Ba lỗi hay gặp (09:20 – 10:20)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| Gạch đỏ: control cannot fall through | Thiếu break cuối nhánh case |
| switch expression báo lỗi | Dùng => và dấu phẩy giữa các cặp; ; ở cuối khối |
| Toán tử ba ngôi báo lỗi kiểu | Hai giá trị sau ? và : phải cùng kiểu |

**Lời thoại:**

> Ba lỗi hay gặp. Thứ nhất, Rider gạch đỏ với thông báo control cannot fall through: bạn quên break ở cuối một nhánh case. Thứ hai, switch expression báo lỗi: kiểm tra dấu mũi tên, dấu phẩy giữa các cặp, và dấu chấm phẩy ở cuối khối. Thứ ba, toán tử ba ngôi báo lỗi kiểu: hai giá trị sau dấu chấm hỏi và dấu hai chấm phải cùng kiểu, ví dụ cùng là chữ, hoặc cùng là số.

**Hiệu ứng:** Mỗi thẻ lật ra khi giọng đọc tới; thẻ đang nói có viền vàng.

### Cảnh 10 · Làm mẫu trong Rider (10:20 – 13:20)

**Màn hình:** Mô phỏng Rider, 6 bước "Bước N/6":

1. Mở Program.cs, Ctrl + A, Delete. Gõ `Console.Write("Nhap ngay: ");` và `int day = int.Parse(Console.ReadLine());`.
2. Gõ `switch (day)` và các nhánh `case 1`, `case 2`, `case 6: case 7:`, `default`.
3. Cố ý xóa `break;` ở case 1: gạch đỏ; rê chuột thấy thông báo control cannot fall through. Gõ lại `break;`.
4. Chạy, gõ 7: `Cuoi tuan`.
5. Xóa switch cũ, viết switch expression `string name = day switch { ... };` và `Console.WriteLine(name);`. Chạy, gõ 2: `Thu Ba`.
6. Thêm `Console.WriteLine(day % 2 == 0 ? "Ngay chan" : "Ngay le");`, chạy, gõ 3: `Ngay khac` rồi `Ngay le`.

**Lời thoại:**

> Bây giờ mình làm trong Rider.
>
> Bước một: xóa code cũ. Hỏi "Nhập ngày" và đọc vào biến day kiểu int.
>
> Bước hai: gõ switch, ngoặc tròn day, rồi cặp ngoặc nhọn. Bên trong, viết case 1, hai chấm, lệnh in "Thứ Hai", break. Tương tự cho case 2. Rồi case 6, hai chấm, case 7, hai chấm, in "Cuối tuần", break. Cuối cùng default in "Ngày khác", break.
>
> Bước ba: mình cố ý xóa break ở nhánh case 1. Rider gạch đỏ, rê chuột thấy control cannot fall through, nghĩa là máy không cho phép chạy tràn từ nhánh này sang nhánh khác. Gõ lại break.
>
> Bước bốn: chạy, gõ 7, thấy "Cuối tuần".
>
> Bước năm: mình viết lại bằng switch expression. string name bằng day switch, ngoặc nhọn, các cặp giá trị mũi tên kết quả, cách nhau dấu phẩy, đóng ngoặc nhọn, chấm phẩy. Rồi in name. Chạy, gõ 2, thấy "Thứ Ba". Code ngắn hơn hẳn.
>
> Bước sáu: thêm một dòng in, dùng toán tử ba ngôi: day phần trăm 2 bằng bằng 0, chấm hỏi "Ngày chẵn", hai chấm "Ngày lẻ". Chạy, gõ 3, thấy "Ngày khác" và "Ngày lẻ".

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào các nhãn case, chỗ thiếu break (gạch đỏ), dấu => và _, dấu ? và :. Ở bước 5, switch cũ và mới đặt cạnh nhau một giây để so độ dài. Phím tắt hiện thành biểu tượng phím.

### Cảnh 11 · Bài tập 5.5 (13:20 – 14:05)

**Màn hình:** Đề bài tập 5.5 "Tên tháng": nhập số tháng 1–12, dùng **switch expression** in số ngày của tháng đó (năm không nhuận). Sai thì in `Thang khong hop le`.

```text
Nhap thang: 2
Thang 2 co 28 ngay
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải của bài tập 5.5 trên dashboard".

**Lời thoại:**

> Giờ đến bài tập 5.5. Bạn nhập số tháng từ 1 đến 12, dùng switch expression để tìm số ngày của tháng đó, coi như năm không nhuận, rồi in ra "Tháng 2 có 28 ngày" như mẫu. Nếu người dùng nhập số ngoài 1 đến 12, in "Tháng không hợp lệ".
>
> Video không giải bài này. Bạn tạm dừng và tự làm. Cần xem lời giải thì bấm nút Bài giải bên cạnh bài tập trên dashboard.

**Hiệu ứng:** Đề bài giữ yên. Cuối cảnh hiện "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết Level 5 (14:05 – 14:45)

**Màn hình:** Thẻ tóm tắt:

- switch: case ...: ... break; · default
- switch expression: gia_tri => ket_qua, ... , _ => ...
- Ba ngôi: dieu_kien ? a : b

Bên dưới: "Bài về nhà: 5.6 Máy tính bỏ túi".

**Lời thoại:**

> Tóm lại, switch chọn nhánh theo từng giá trị cụ thể, mỗi nhánh kết thúc bằng break, và default cho trường hợp còn lại. switch expression gọn hơn khi chỉ cần chọn ra một giá trị. Còn toán tử ba ngôi chọn một trong hai giá trị trên một dòng. Sau bài tập 5.5, bạn làm bài về nhà 5.6. Hẹn gặp bạn ở Level 6: vòng lặp.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| switch expression | xuýt ích xprét sần |
| switch | xuýt |
| case | kết |
| break | brếch |
| default | đi phôn |
| or | o |
| control cannot fall through | con trôn ken nót pho thru |
| if | íp |
| else if | eo íp |
| else | eo |
| score | x co |
| day | đây |
| name | nêm |
| kq | kết quả |
| int | in |
| string | x trinh |

## Thông tin dựng video

- The one message: "switch chon theo tung gia tri; ba ngoi chon mot trong hai gia tri."
- Thư mục: `kich-ban/Level 05 - Bai hoc 2 - switch va toan tu ba ngoi`
