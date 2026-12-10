# Kịch bản video – Level 15 · Bài học 1: enum và struct

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 15 · enum và struct (mã `t15a`) |
| Người xem | Đã biết class, switch expression, kiểu dữ liệu cơ bản |
| Mục tiêu sau video | Khai báo và dùng enum cho tập giá trị cố định; biết mỗi tên enum là một số; duyệt bằng Enum.GetValues<T>(); hiểu struct là kiểu giá trị (gán là sao chép) khác class là kiểu tham chiếu |
| Thời lượng ước tính | khoảng 14 phút |
| Bài tập cuối video | Bài tập 15.1 "Trạng thái đơn hàng"; bài về nhà 15.2 |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 15 · Bài 1", tiêu đề "enum và struct". Mục tiêu:

- Đặt tên cho các lựa chọn cố định
- Không còn lỗi gõ sai chính tả trạng thái
- Hiểu sao chép giá trị và sao chép tham chiếu

**Lời thoại:**

> Chào bạn, chào mừng đến Level 15 về các kiểu dữ liệu nâng cao. Hôm nay mình học hai kiểu mới: enum, để đặt tên cho một tập lựa chọn cố định như trạng thái đơn hàng, và struct, một kiểu gần giống class nhưng có một khác biệt quan trọng khi sao chép.

**Hiệu ứng:** Logo mờ vào; ba nhãn trạng thái "Chờ xác nhận", "Đang giao", "Đã giao" xếp thành hàng.

### Cảnh 2 · Nhắc lại (00:35 – 01:15)

**Màn hình:**

```csharp
string status = "Shipping";
if (status == "Shipping") Console.WriteLine("Dang giao");
```

**Lời thoại:**

> Đến giờ, nếu muốn lưu trạng thái đơn hàng, bạn có thể dùng một chuỗi như "Shipping", rồi so sánh chuỗi trong if hoặc switch. Cách này chạy được, nhưng ẩn chứa một rủi ro khó thấy.

**Hiệu ứng:** Chuỗi "Shipping" trong hộp status.

### Cảnh 3 · Đặt vấn đề (01:15 – 02:00)

**Màn hình:**

```csharp
string status = "Shiping";   // go thieu chu p
if (status == "Shipping") Console.WriteLine("Dang giao");   // khong bao gio dung
```

**Lời thoại:**

> Chỉ cần gõ thiếu một chữ p, thành "Shiping", điều kiện sẽ không bao giờ đúng. Rider không gạch đỏ, chương trình không báo lỗi, chỉ lặng lẽ chạy sai. Ngoài ra, không gì ngăn ai đó gán một trạng thái vô nghĩa như "abc". Mình cần một kiểu dữ liệu chỉ cho phép đúng vài giá trị đã định sẵn.

**Hiệu ứng:** Chữ "Shiping" có chỗ thiếu "p" khoanh đỏ; nhãn "không báo lỗi!".

### Cảnh 4 · enum (02:00 – 03:50)

**Màn hình:**

```csharp
enum OrderStatus { Pending, Shipping, Delivered }

var s = OrderStatus.Shipping;
Console.WriteLine(s);        // Shipping
Console.WriteLine((int)s);   // 1
```

**Lời thoại:**

> enum, viết tắt của enumeration, nghĩa là liệt kê. Bạn liệt kê các lựa chọn trong ngoặc nhọn: Pending là chờ xác nhận, Shipping là đang giao, Delivered là đã giao. Từ đây OrderStatus là một kiểu mới, và biến kiểu này chỉ nhận được một trong ba giá trị đó.
>
> Dùng bằng tên kiểu, dấu chấm, tên giá trị: OrderStatus chấm Shipping. Gõ sai chính tả thì Rider gạch đỏ ngay, vì không có giá trị nào tên như vậy. Và khi gõ OrderStatus chấm, Rider gợi ý đúng ba lựa chọn.
>
> In một giá trị enum ra sẽ thấy tên của nó. Bên dưới, mỗi tên thật ra là một con số, bắt đầu từ 0 theo thứ tự khai báo: Pending là 0, Shipping là 1, Delivered là 2. Ép kiểu int sẽ thấy số đó.
>
> Để ý: khai báo enum đặt ở cuối file, giống như class.

**Hiệu ứng:** Ba ô Pending/Shipping/Delivered với số 0, 1, 2 nhỏ bên dưới. Gõ "OrderStatus." hiện danh sách gợi ý đúng ba mục.

### Cảnh 5 · Đoán trước: enum trong switch (03:50 – 04:30)

**Màn hình:**

```csharp
static string Describe(OrderStatus s) => s switch
{
    OrderStatus.Pending => "Cho xac nhan",
    OrderStatus.Shipping => "Dang giao",
    OrderStatus.Delivered => "Da giao",
    _ => "?"
};
Console.WriteLine(Describe(OrderStatus.Delivered));
```

Đếm ngược 5 giây.

**Lời thoại:**

> enum đi cùng switch expression rất ăn ý. Bạn thử đoán dòng cuối in ra gì? [dừng 5 giây]

**Hiệu ứng:** Các nhánh switch nhấp nháy.

### Cảnh 6 · Giải thích và duyệt mọi giá trị (04:30 – 05:50)

**Màn hình:** Kết quả: `Da giao`. Sau đó:

```csharp
foreach (OrderStatus st in Enum.GetValues<OrderStatus>())
    Console.WriteLine($"{st}: {Describe(st)}");
```

**Lời thoại:**

> Kết quả là "Đã giao". Switch so giá trị Delivered với từng nhánh và trả về mô tả tương ứng. Mỗi nhánh là một tên enum, nên không thể có lỗi chính tả như khi dùng chuỗi.
>
> Muốn duyệt qua mọi giá trị của một enum, dùng Enum chấm GetValues, trong cặp dấu nhỏ hơn lớn hơn là tên enum. Vòng foreach trên màn hình in tất cả trạng thái kèm mô tả. Thêm một trạng thái mới vào enum, vòng lặp tự in thêm một dòng.

**Hiệu ứng:** Mũi tên chọn nhánh Delivered. Vòng foreach đi qua ba ô enum, mỗi ô in một dòng.

### Cảnh 7 · struct: kiểu giá trị (05:50 – 07:40)

**Màn hình:**

```csharp
struct PointS { public int X; }
class PointC { public int X; }
```

Hai hình minh họa: struct gán = photocopy; class gán = hai sợi dây cùng nối vào một hộp.

**Lời thoại:**

> Phần thứ hai: struct. Struct khai báo gần giống class: có field, property, method. Khác biệt nằm ở cách sao chép.
>
> struct là kiểu giá trị. Khi gán b bằng a, máy sao chép toàn bộ dữ liệu sang một bản mới. a và b là hai bản riêng biệt, giống như photocopy một tờ giấy. Các kiểu int, double, bool mà bạn đã dùng cũng là kiểu giá trị.
>
> class là kiểu tham chiếu. Khi gán b bằng a với class, máy không sao chép đối tượng. b chỉ được nối thêm một sợi dây tới cùng một đối tượng mà a đang nối. Sửa qua b thì nhìn qua a cũng thấy thay đổi. List, string, và mọi class bạn tự viết đều là kiểu tham chiếu.

**Hiệu ứng:** Struct: tờ giấy "X = 1" được photocopy thành tờ thứ hai. Class: một hộp duy nhất "X = 1", hai nhãn a và b cùng nối dây vào hộp.

### Cảnh 8 · Thử thay đổi (07:40 – 08:50)

**Màn hình:**

```csharp
var a = new PointS { X = 1 };
var b = a;
b.X = 9;
Console.WriteLine(a.X);
```

Sau đó đổi `PointS` thành `PointC`.

**Lời thoại:**

> Thử với struct: a có X bằng 1, gán b bằng a, rồi sửa b chấm X thành 9. Bạn đoán a chấm X bằng mấy? [dừng 3 giây] Vẫn là 1, vì b là bản sao riêng.
>
> Giờ đổi thành class PointC, giữ nguyên các dòng còn lại. Lần này a chấm X in ra 9, vì a và b cùng trỏ vào một đối tượng.
>
> Khi nào dùng struct? Cho những dữ liệu nhỏ, đơn giản, như một tọa độ hay một màu. Còn lại, hãy dùng class.

**Hiệu ứng:** Hai kịch bản đặt cạnh nhau: bên struct, sửa tờ photocopy b không ảnh hưởng tờ a (a.X = 1); bên class, sửa qua dây b thì hộp chung đổi thành 9, dây a cũng thấy 9.

### Cảnh 9 · Ba lỗi hay gặp (08:50 – 09:50)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| Gạch đỏ khi gõ tên giá trị enum | Sai chính tả hoặc thiếu tiền tố: OrderStatus.Shipping |
| Gán số vào biến enum báo lỗi | Cần ép kiểu: (OrderStatus)1 |
| Sửa bản sao mà bản gốc cũng đổi (hoặc ngược lại) | Kiểm tra là struct hay class |

**Lời thoại:**

> Ba lỗi hay gặp. Thứ nhất, gõ tên giá trị enum bị gạch đỏ: sai chính tả, hoặc quên tên kiểu phía trước, phải là OrderStatus chấm Shipping. Thứ hai, gán thẳng số 1 vào biến enum bị lỗi: phải ép kiểu, OrderStatus trong ngoặc trước số 1. Thứ ba, sửa bản sao mà bản gốc cũng thay đổi, hoặc ngược lại sửa mà không thấy thay đổi: kiểm tra kiểu đó là struct hay class.

**Hiệu ứng:** Mỗi thẻ lật ra khi giọng đọc tới; thẻ đang nói có viền vàng.

### Cảnh 10 · Làm mẫu trong Rider (09:50 – 12:50)

**Màn hình:** Mô phỏng Rider, 6 bước "Bước N/6":

1. Mở Program.cs, Ctrl + A, Delete.
2. Gõ `enum OrderStatus { Pending, Shipping, Delivered }` ở cuối file.
3. Code chính: cố ý gõ `var s = OrderStatus.Shiping;`: gạch đỏ. Xóa, gõ `OrderStatus.` chọn Shipping từ gợi ý. In `s` và `(int)s`.
4. Viết hàm `Describe` với switch expression; gõ `s switch` rồi Alt + Enter → "Add missing arms": Rider tự thêm đủ nhánh cho mọi giá trị enum.
5. Duyệt `foreach (OrderStatus st in Enum.GetValues<OrderStatus>())` in tên và mô tả. Chạy.
6. Viết `struct PointS` và thử `b = a; b.X = 9;` in a.X: 1. Đổi `struct` thành `class`, chạy lại: 9.

**Lời thoại:**

> Bây giờ mình làm trong Rider.
>
> Bước một: mở Program chấm xi ét, Control cộng A rồi Delete.
>
> Bước hai: ở cuối file, khai báo enum OrderStatus với ba giá trị.
>
> Bước ba: ở code chính, mình cố ý gõ OrderStatus chấm Shiping, thiếu chữ p. Rider gạch đỏ ngay, điều mà chuỗi không bao giờ làm được. Xóa đi, gõ OrderStatus chấm và chọn Shipping từ danh sách gợi ý. In s và ép kiểu int của s: Shipping và 1.
>
> Bước bốn: viết hàm Describe nhận OrderStatus. Gõ s switch, mở ngoặc nhọn, rồi bấm Alt cộng Enter. Rider gợi ý thêm các nhánh còn thiếu; chọn nó, Rider tự tạo đủ một nhánh cho mỗi giá trị của enum. Bạn chỉ cần điền mô tả.
>
> Bước năm: duyệt mọi giá trị bằng Enum chấm GetValues, in tên kèm mô tả. Chạy: ba dòng.
>
> Bước sáu: viết struct PointS có field X. Tạo a, gán b bằng a, sửa b chấm X thành 9, in a chấm X: 1. Giờ đổi chữ struct thành class, chạy lại: 9. Chỉ đổi một từ, kết quả khác hẳn.

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào đường gạch đỏ dưới "Shiping", danh sách gợi ý enum, menu Alt + Enter "Add missing arms", khung Run hai lần chạy struct/class. Phím tắt hiện thành biểu tượng phím.

### Cảnh 11 · Bài tập 15.1 (12:50 – 13:40)

**Màn hình:** Đề bài tập 15.1 "Trạng thái đơn hàng": tạo `enum OrderStatus { Pending, Shipping, Delivered, Cancelled }` và hàm `Describe` dùng switch expression trả mô tả tiếng Việt. Duyệt mọi giá trị enum và in.

```text
Pending: Cho xac nhan
Shipping: Dang giao
Delivered: Da giao
Cancelled: Da huy
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải của bài tập 15.1 trên dashboard".

**Lời thoại:**

> Giờ đến bài tập 15.1. Bạn tạo enum OrderStatus có thêm giá trị thứ tư là Cancelled, đã hủy. Viết hàm Describe dùng switch expression trả về mô tả tiếng Việt cho từng trạng thái, rồi duyệt mọi giá trị và in ra như mẫu.
>
> Video không giải bài này. Bạn tạm dừng và tự làm. Cần xem lời giải thì bấm nút Bài giải bên cạnh bài tập trên dashboard.

**Hiệu ứng:** Đề bài giữ yên. Cuối cảnh hiện "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết (13:40 – 14:20)

**Màn hình:** Thẻ tóm tắt:

- enum Ten { A, B, C } — tập giá trị cố định, mỗi tên là số 0, 1, 2
- Dùng: Ten.A · duyệt: Enum.GetValues<Ten>()
- struct: kiểu giá trị, gán là sao chép
- class: kiểu tham chiếu, gán là cùng trỏ một đối tượng

Bên dưới: "Bài về nhà: 15.2 Đọc code: struct hay class?"

**Lời thoại:**

> Tóm lại, enum đặt tên cho một tập giá trị cố định, giúp Rider bắt lỗi chính tả và gợi ý đúng lựa chọn. Mỗi tên enum là một số bắt đầu từ 0. struct là kiểu giá trị, gán là sao chép; class là kiểu tham chiếu, gán là cùng trỏ vào một đối tượng. Sau bài tập 15.1, bạn làm bài về nhà 15.2. Hẹn gặp bạn ở bài sau: record và generics.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| Enum.GetValues<OrderStatus>() | I nam chấm Ghét Va liu O đơ Xtết tợt |
| Enum.GetValues | I nam chấm Ghét Va liu |
| OrderStatus.Shipping | O đơ Xtết tợt chấm Síp ping |
| OrderStatus.Shiping | O đơ Xtết tợt chấm Sai ping |
| OrderStatus | O đơ Xtết tợt |
| Add missing arms | Át mít xing am |
| enumeration | i niu mơ rê sần |
| Shipping | Síp ping |
| Shiping | Sai ping |
| Pending | Pen đinh |
| Delivered | Đi li vợt |
| Cancelled | Ken xồ |
| Describe | Đi xcrai |
| PointS | Poi ét |
| PointC | Poi xi |
| struct | xtrắc |
| enum | i nam |
| status | xtết tợt |
| Enum | I nam |
| abc | a bê xê |
| foreach | pho ít |
| switch | xuýt |
| List | Lít |
| Alt + Enter | An cộng En tơ |
| string | x trinh |
| double | đấp bồ |
| bool | bun |
| int | in |
| var | va |

## Thông tin dựng video

- The one message: "enum dat ten cho tap gia tri co dinh; struct gan la sao chep, class gan la cung tro mot doi tuong."
- Thư mục: `kich-ban/Level 15 - Bai hoc 1 - enum va struct`
