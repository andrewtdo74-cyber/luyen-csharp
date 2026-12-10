# Kịch bản video – Level 15 · Bài học 2: record và generics

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 15 · record và generics (mã `t15b`) |
| Người xem | Đã biết class, property, constructor, List<T>, struct/class |
| Mục tiêu sau video | Khai báo record trong một dòng; hiểu record so sánh bằng giá trị; tạo bản sao có sửa bằng with; viết hàm và class generic <T>; giới hạn T bằng where T : IComparable<T> |
| Thời lượng ước tính | khoảng 15 phút |
| Bài tập cuối video | Bài tập 15.3 "Record sản phẩm"; bài về nhà 15.4 |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 15 · Bài 2", tiêu đề "record và generics". Mục tiêu:

- Tạo kiểu dữ liệu chỉ trong một dòng
- So sánh đối tượng theo nội dung
- Viết code một lần, dùng cho mọi kiểu

**Lời thoại:**

> Chào bạn. Hôm nay mình học hai công cụ giúp code ngắn hơn rất nhiều. record, cách tạo một kiểu dữ liệu chỉ bằng một dòng. Và generics, cách viết một hàm hay một class dùng được cho mọi kiểu dữ liệu. Thực ra bạn đã dùng generics từ lâu mà có thể chưa để ý.

**Hiệu ứng:** Logo mờ vào; một class dài 10 dòng co lại thành một dòng record.

### Cảnh 2 · Nhắc lại (00:35 – 01:20)

**Màn hình:**

```csharp
class Product
{
    public string Name { get; }
    public decimal Price { get; }
    public Product(string name, decimal price)
    {
        Name = name; Price = price;
    }
}
```

**Lời thoại:**

> Nhớ lại cách bạn viết một class chỉ để chứa dữ liệu: hai property chỉ đọc, một constructor gán giá trị. Gần mười dòng chỉ để nói "sản phẩm có tên và giá". Và khi in đối tượng ra, bạn chỉ thấy tên class, không thấy dữ liệu bên trong.

**Hiệu ứng:** Class Product hiện ra; khung Run in "Product" kèm dấu hỏi "dữ liệu đâu?".

### Cảnh 3 · Đặt vấn đề (01:20 – 02:05)

**Màn hình:**

```csharp
var a = new Product("But", 5000);
var b = new Product("But", 5000);
Console.WriteLine(a == b);   // False ???
```

**Lời thoại:**

> Thêm một chuyện lạ. Hai sản phẩm a và b có cùng tên "Bút", cùng giá 5 nghìn. Nhưng so sánh a bằng bằng b lại ra False. Vì với class, hai dấu bằng hỏi "có phải cùng một đối tượng không", chứ không hỏi "dữ liệu có giống nhau không". a và b là hai đối tượng riêng, nên khác nhau. Với dữ liệu kiểu sản phẩm, mình thường muốn so sánh theo nội dung.

**Hiệu ứng:** Hai hộp riêng biệt cùng nội dung "But, 5000"; cân so sánh nghiêng, hiện False.

### Cảnh 4 · record (02:05 – 03:50)

**Màn hình:**

```csharp
record Product(string Name, decimal Price);

var a = new Product("But", 5000);
var b = new Product("But", 5000);
Console.WriteLine(a == b);   // True
Console.WriteLine(a);        // Product { Name = But, Price = 5000 }
```

**Lời thoại:**

> Với record, toàn bộ class mười dòng kia chỉ còn một dòng: record Product, ngoặc tròn, string Name, decimal Price. C Sharp tự tạo cho bạn constructor, hai property chỉ đọc, và nhiều thứ khác.
>
> Khác biệt đầu tiên: record so sánh bằng giá trị. Hai record có dữ liệu giống nhau thì bằng nhau. Bây giờ a bằng bằng b ra True.
>
> Khác biệt thứ hai: in một record ra màn hình sẽ thấy đầy đủ tên kiểu và từng thuộc tính, rất tiện để kiểm tra.
>
> record phù hợp nhất cho những kiểu chủ yếu để chứa dữ liệu, như sản phẩm, đơn hàng, tọa độ.

**Hiệu ứng:** Class 10 dòng gập lại thành 1 dòng record. Cân so sánh thăng bằng: True. Khung Run in dòng Product { ... } đầy đủ.

### Cảnh 5 · Đoán trước: with (03:50 – 04:30)

**Màn hình:**

```csharp
var a = new Product("But", 5000);
var c = a with { Price = 6000 };
Console.WriteLine(c);
Console.WriteLine(a.Price);
```

Đếm ngược 5 giây.

**Lời thoại:**

> Property của record là chỉ đọc, không gán lại được. Nhưng có từ khóa with. Bạn thử đoán: hai dòng in ra là gì? Giá của a có bị đổi thành 6000 không? [dừng 5 giây]

**Hiệu ứng:** Từ khóa with nhấp nháy.

### Cảnh 6 · Giải thích with (04:30 – 05:40)

**Màn hình:** Kết quả:

```text
Product { Name = But, Price = 6000 }
5000
```

**Lời thoại:**

> Dòng đầu là sản phẩm c với giá 6000. Dòng thứ hai là giá của a, vẫn là 5000.
>
> with tạo ra một bản sao mới của a, chỉ thay những thuộc tính ghi trong ngoặc nhọn, ở đây là Price. Bản gốc a giữ nguyên. Đây là cách làm việc với dữ liệu không thay đổi được: thay vì sửa, bạn tạo bản mới có sửa.

**Hiệu ứng:** Thẻ a được photocopy thành thẻ c; ô Price trên thẻ c đổi thành 6000; thẻ a vẫn 5000.

### Cảnh 7 · Generics <T> (05:40 – 07:30)

**Màn hình:**

```csharp
static T First<T>(T[] items) => items[0];

Console.WriteLine(First(new[] { "x", "y" }));   // x
Console.WriteLine(First(new[] { 3, 9 }));       // 3
```

**Lời thoại:**

> Phần thứ hai: generics. Bạn đã dùng List int, List string. Cùng một List, nhưng chứa được mọi kiểu, nhờ chữ T trong List T. Đó chính là generics: viết một lần, dùng cho mọi kiểu.
>
> Bạn cũng tự viết được hàm generic. Hàm First có cặp dấu nhỏ hơn lớn hơn chứa chữ T ngay sau tên hàm. T là một kiểu chưa biết, sẽ được điền vào lúc gọi hàm. Hàm nhận một mảng các T và trả về một T, là phần tử đầu tiên.
>
> Khi gọi First với mảng chuỗi, T trở thành string, hàm trả về "x". Gọi với mảng số, T trở thành int, trả về 3. Bạn không cần ghi T là gì, C Sharp tự suy ra từ tham số.

**Hiệu ứng:** Chữ T hiện như một ô trống có dấu hỏi; khi gọi với mảng chuỗi, ô trống được điền "string"; khi gọi với mảng số, điền "int".

### Cảnh 8 · Thử thay đổi: giới hạn T (07:30 – 09:00)

**Màn hình:**

```csharp
static T MaxOf<T>(T a, T b) where T : IComparable<T>
    => a.CompareTo(b) >= 0 ? a : b;

Console.WriteLine(MaxOf(3, 9));         // 9
Console.WriteLine(MaxOf("an", "binh")); // binh
```

**Lời thoại:**

> Thử viết hàm MaxOf trả về giá trị lớn hơn trong hai giá trị kiểu T. Có một vấn đề: không phải kiểu nào cũng so sánh lớn nhỏ được. Vì vậy mình thêm điều kiện: where T hai chấm IComparable T, nghĩa là T phải là kiểu so sánh được. Nhờ điều kiện này, bên trong hàm được phép gọi a chấm CompareTo b. CompareTo trả về số dương nếu a lớn hơn, 0 nếu bằng, số âm nếu a nhỏ hơn.
>
> Bạn đoán MaxOf của "an" và "bình" trả về chữ nào? [dừng 3 giây] Là "bình", vì với chuỗi, so sánh theo thứ tự bảng chữ cái, và b đứng sau a.

**Hiệu ứng:** Ô T có thêm "ổ khóa điều kiện": chỉ kiểu có nhãn "so sánh được" mới qua. Chuỗi "an" và "binh" xếp theo bảng chữ cái, "binh" đứng sau.

### Cảnh 9 · Ba lỗi hay gặp (09:00 – 10:00)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| Gạch đỏ khi gán Price cho record | Property record chỉ đọc → dùng with { ... } |
| Gạch đỏ khi dùng a > b hoặc CompareTo với T | Thêm where T : IComparable<T> |
| Hai class cùng dữ liệu mà == ra False | Class so sánh theo đối tượng; dùng record nếu cần so theo giá trị |

**Lời thoại:**

> Ba lỗi hay gặp. Thứ nhất, gán a chấm Price bằng 6000 với record và bị gạch đỏ: property chỉ đọc, hãy dùng with. Thứ hai, trong hàm generic, so sánh hai giá trị kiểu T bằng dấu lớn hơn hoặc CompareTo bị gạch đỏ: thêm điều kiện where T là IComparable. Thứ ba, hai đối tượng class cùng dữ liệu mà so sánh ra False: class so sánh theo đối tượng; nếu cần so theo nội dung, dùng record.

**Hiệu ứng:** Mỗi thẻ lật ra khi giọng đọc tới; thẻ đang nói có viền vàng.

### Cảnh 10 · Làm mẫu trong Rider (10:00 – 13:00)

**Màn hình:** Mô phỏng Rider, 6 bước "Bước N/6":

1. Mở Program.cs, Ctrl + A, Delete.
2. Gõ `record Product(string Name, decimal Price);` ở cuối file.
3. Code chính: tạo a, b giống nhau; in `a == b` và `a`. Chạy: True và dòng Product { ... }.
4. Cố ý gõ `a.Price = 6000;`: gạch đỏ (init-only). Sửa thành `var c = a with { Price = 6000 };`, in c và a.Price.
5. Viết hàm `static T MaxOf<T>(T a, T b) => a.CompareTo(b) >= 0 ? a : b;`: CompareTo gạch đỏ. Thêm `where T : IComparable<T>`: hết lỗi.
6. In `MaxOf(3, 9)` và `MaxOf("an", "binh")`; rê chuột lên lời gọi MaxOf để thấy Rider hiện `MaxOf<int>` và `MaxOf<string>`.

**Lời thoại:**

> Bây giờ mình làm trong Rider.
>
> Bước một: mở Program chấm xi ét, Control cộng A rồi Delete.
>
> Bước hai: ở cuối file, khai báo record Product với Name và Price, chỉ một dòng.
>
> Bước ba: ở code chính, tạo a và b cùng là "Bút", 5 nghìn. In a bằng bằng b, rồi in a. Chạy: True, và dòng mô tả đầy đủ của sản phẩm.
>
> Bước bốn: mình cố ý gán a chấm Price bằng 6000. Rider gạch đỏ, báo property này chỉ gán được lúc khởi tạo. Sửa lại thành c bằng a with Price bằng 6000. In c và a chấm Price: 6000 và 5000.
>
> Bước năm: viết hàm generic MaxOf nhận hai T, trả về a nếu a chấm CompareTo b lớn hơn hoặc bằng 0, ngược lại trả về b. Chữ CompareTo bị gạch đỏ, vì Rider chưa biết T có so sánh được không. Thêm where T hai chấm IComparable T sau ngoặc tham số. Lỗi biến mất.
>
> Bước sáu: in MaxOf 3 và 9, rồi MaxOf "an" và "bình". Chạy: 9 và "bình". Rê chuột lên từng lời gọi, Rider cho thấy T đã được điền thành int ở lời gọi thứ nhất và string ở lời gọi thứ hai.

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào dòng record, khung Run, gạch đỏ ở a.Price, từ khóa with, gạch đỏ dưới CompareTo và phần where. Chú thích nổi "MaxOf<int>" khi rê chuột. Phím tắt hiện thành biểu tượng phím.

### Cảnh 11 · Bài tập 15.3 (13:00 – 13:50)

**Màn hình:** Đề bài tập 15.3 "Record sản phẩm": khai báo `record Product(string Name, decimal Price);`. Tạo 2 sản phẩm giống nhau và so sánh bằng `==`, tạo bản sao đổi giá bằng `with`, in bản sao và giá của bản gốc.

```text
True
Product { Name = But, Price = 6000 }
5000
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải của bài tập 15.3 trên dashboard".

**Lời thoại:**

> Giờ đến bài tập 15.3. Bạn khai báo record Product, tạo hai sản phẩm giống nhau và so sánh bằng hai dấu bằng, tạo một bản sao đổi giá thành 6000 bằng with, rồi in bản sao và giá của bản gốc, đúng như mẫu.
>
> Video không giải bài này. Bạn tạm dừng và tự làm. Cần xem lời giải thì bấm nút Bài giải bên cạnh bài tập trên dashboard.

**Hiệu ứng:** Đề bài giữ yên. Cuối cảnh hiện "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết (13:50 – 14:30)

**Màn hình:** Thẻ tóm tắt:

- record Ten(Kieu A, Kieu B); — một dòng, so sánh bằng giá trị, in đẹp
- with { ... } tạo bản sao có sửa
- Generics <T>: viết một lần, dùng cho mọi kiểu
- where T : IComparable<T> khi cần so sánh

Bên dưới: "Bài về nhà: 15.4 Hộp chứa tổng quát".

**Lời thoại:**

> Tóm lại, record tạo kiểu dữ liệu trong một dòng, so sánh theo nội dung, in ra đẹp, và dùng with để tạo bản sao có sửa. Generics với chữ T giúp viết hàm và class một lần, dùng cho mọi kiểu; where giới hạn T khi cần. Sau bài tập 15.3, bạn làm bài về nhà 15.4. Hẹn gặp bạn ở bài sau: pattern matching và null an toàn.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| IComparable<T> | Ai Com pe ơ bồ Ti |
| IComparable | Ai Com pe ơ bồ |
| MaxOf<string> | Mác Ốp x trinh |
| MaxOf<int> | Mác Ốp in |
| CompareTo | Com pe Tu |
| MaxOf | Mác Ốp |
| First | Phơ xt |
| Product | Pro đắc |
| Price | Prai |
| Name | Nêm |
| generics | dê ne rích |
| record | re cót |
| where | que |
| with | uýt |
| items | ai tầm |
| List | Lít |
| True | Tru |
| False | Phôn |
| T | Ti |
| string | x trinh |
| decimal | đê xi mồ |
| int | in |
| var | va |

## Thông tin dựng video

- The one message: "record tao kieu du lieu trong mot dong, so sanh bang gia tri; generics <T> viet mot lan dung cho moi kieu."
- Thư mục: `kich-ban/Level 15 - Bai hoc 2 - record va generics`
