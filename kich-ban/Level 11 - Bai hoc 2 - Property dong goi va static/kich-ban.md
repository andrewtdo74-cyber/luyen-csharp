# Kịch bản video – Level 11 · Bài học 2: Property, đóng gói và static

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 11 · Property, đóng gói và static (mã `t11b`) |
| Người xem | Đã biết class, object, field, constructor, public/private |
| Mục tiêu sau video | Viết property { get; set; }, property chỉ đọc, private set, property có kiểm tra trong set (value), property tính toán =>; dùng object initializer; hiểu static thuộc về class |
| Thời lượng ước tính | khoảng 16 phút |
| Bài tập cuối video | Bài tập 11.3 "Property có kiểm tra"; bài về nhà 11.2 (nhiệm vụ bắt buộc), 11.4, 11.6 |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 11 · Bài 2", tiêu đề "Property, đóng gói và static". Mục tiêu:

- Cho đọc/ghi dữ liệu có kiểm soát
- Chặn giá trị sai ngay từ cửa
- Dữ liệu dùng chung cho cả class

**Lời thoại:**

> Chào bạn. Ở bài trước, bạn giữ field ở chế độ private để bảo vệ dữ liệu. Nhưng nếu bên ngoài cần đọc hoặc sửa dữ liệu đó một cách hợp lệ thì sao? Hôm nay bạn học property, cánh cửa có người gác cho dữ liệu, cùng với khái niệm đóng gói và từ khóa static.

**Hiệu ứng:** Logo mờ vào; một ngăn tủ khóa kín, phía trước có một ô cửa nhỏ với người gác.

### Cảnh 2 · Nhắc lại bài trước (00:35 – 01:15)

**Màn hình:**

```csharp
class Person
{
    private int age;
    public Person(int age) { this.age = age; }
}
// p.age = 30;  -> loi: private
```

**Lời thoại:**

> Nhắc lại: field age là private nên bên ngoài không đọc, không sửa được. Điều này an toàn, nhưng quá cứng nhắc. Ví dụ bạn muốn in tuổi ra màn hình, hoặc cho phép cập nhật tuổi khi sinh nhật, thì không làm được.

**Hiệu ứng:** Ổ khóa trên age; mũi tên từ bên ngoài bị chặn lại.

### Cảnh 3 · Đặt vấn đề (01:15 – 02:00)

**Màn hình:** Hai lựa chọn:

- Để field public → ai cũng gán `p.Price = -5000;` được
- Để field private → không ai đọc được giá

**Lời thoại:**

> Hãy xem một sản phẩm có giá. Nếu để field giá là public, bất kỳ đoạn code nào cũng có thể gán giá âm 5 nghìn, một giá trị vô lý. Nếu để private, thì ngay cả việc đọc giá để in hóa đơn cũng không được. Mình cần một cách ở giữa: cho đọc thoải mái, cho ghi nhưng phải kiểm tra giá trị trước. Đó là property.

**Hiệu ứng:** Hai cánh cửa: một cửa mở toang (giá âm lọt vào, đỏ), một cửa khóa kín (không lấy được giá). Ở giữa xuất hiện cửa thứ ba có người gác.

### Cảnh 4 · Property: get và set (02:00 – 04:20)

**Màn hình:**

```csharp
class Product
{
    public string Name { get; set; }   // auto-property
    public int Id { get; }             // chi doc

    private decimal price;
    public decimal Price
    {
        get => price;
        set
        {
            if (value < 0) throw new ArgumentException("Gia am!");
            price = value;
        }
    }

    public Product(int id) { Id = id; }
}
```

**Lời thoại:**

> Property trông giống field khi dùng, nhưng bên trong có hai phần: get để đọc và set để ghi.
>
> Dạng đơn giản nhất là auto-property: public string Name, ngoặc nhọn, get chấm phẩy, set chấm phẩy. C Sharp tự tạo field ẩn bên dưới. Dùng nó như một biến bình thường: p chấm Name bằng "Bút".
>
> Nếu chỉ có get, property là chỉ đọc từ bên ngoài, chỉ gán được trong constructor, như Id.
>
> Khi cần kiểm tra, bạn tự viết get và set với một field private phía sau. get trả về field price. Trong set có một từ khóa đặc biệt: value, là giá trị mà bên ngoài đang muốn gán. Nếu value âm, mình từ chối bằng cách báo lỗi; ngược lại mới cất vào price.
>
> Lệnh throw new ArgumentException nghĩa là ném ra một lỗi và dừng thao tác. Bạn sẽ học kỹ về lỗi ở Level 13; tạm hiểu là "không cho phép".

**Hiệu ứng:** Property Price hiện như ô cửa có người gác: chiều đọc (get) mở tự do; chiều ghi (set) có người gác kiểm tra "value"; giá âm bị chặn lại, giá dương được cất vào ngăn price.

### Cảnh 5 · Đoán trước (04:20 – 05:00)

**Màn hình:**

```csharp
class Score
{
    private int v;
    public int Value
    {
        get => v;
        set { if (value >= 0 && value <= 10) v = value; }
    }
}
var s = new Score();
s.Value = 8;
s.Value = 15;
Console.WriteLine(s.Value);
```

Đếm ngược 5 giây.

**Lời thoại:**

> Bạn thử đoán: setter này chỉ nhận giá trị từ 0 đến 10. Sau khi gán 8 rồi gán 15, giá trị in ra là bao nhiêu? [dừng 5 giây]

**Hiệu ứng:** Điều kiện trong set nhấp nháy.

### Cảnh 6 · Giải thích, private set và property tính toán (05:00 – 07:00)

**Màn hình:** Kết quả: `8`. Sau đó:

```csharp
public decimal Balance { get; private set; }
public decimal PriceWithVat => Price * 1.1m;
var p = new Product(1) { Name = "But", Price = 5000 };
```

**Lời thoại:**

> Kết quả là 8. Lần gán 8 hợp lệ nên được cất. Lần gán 15 nằm ngoài khoảng, nên setter bỏ qua, giá trị cũ vẫn giữ nguyên.
>
> Thêm vài cách viết hữu ích. Thứ nhất, private set: get là public, ai cũng đọc được, nhưng set là private, chỉ code trong class mới ghi được. Rất hợp cho số dư tài khoản: ai cũng xem được số dư, nhưng chỉ thay đổi qua method nạp tiền, rút tiền.
>
> Thứ hai, property tính toán với dấu mũi tên: PriceWithVat không lưu gì cả, mỗi lần đọc nó tính lại từ Price nhân 1 chấm 1.
>
> Thứ ba, object initializer: sau new Product, ngoặc tròn, bạn mở ngoặc nhọn và gán các property luôn: Name bằng "Bút", Price bằng 5 nghìn. Cách này gọn hơn viết nhiều dòng gán riêng.

**Hiệu ứng:** Lần gán 15 bị người gác chặn, ngăn v vẫn là 8. private set: cửa ghi chỉ mở từ bên trong. PriceWithVat: một chiếc máy tính nhỏ tính 5000 × 1.1 = 5500 mỗi lần đọc.

### Cảnh 7 · Đóng gói (07:00 – 08:00)

**Màn hình:** Hình chiếc máy rút tiền ATM: bên ngoài chỉ có màn hình và nút bấm, bên trong là két tiền.

**Lời thoại:**

> Tất cả những điều trên được gọi chung là đóng gói, tiếng Anh là encapsulation: giấu dữ liệu bên trong object, và chỉ cho bên ngoài tương tác qua những cửa được kiểm soát.
>
> Giống chiếc máy ATM: bạn không thể thò tay vào két tiền. Bạn chỉ dùng được màn hình và nút bấm, và máy tự kiểm tra bạn có đủ số dư không trước khi nhả tiền. Nhờ vậy, dữ liệu trong object luôn hợp lệ, dù chương trình có lớn tới đâu.

**Hiệu ứng:** ATM với két tiền bên trong (private), màn hình và nút bên ngoài (public property, method); một bàn tay cố thò vào két bị chặn.

### Cảnh 8 · static: thuộc về class (08:00 – 09:30)

**Màn hình:**

```csharp
class Counter
{
    public static int Total = 0;
    public Counter() { Total++; }
}
new Counter(); new Counter();
Console.WriteLine(Counter.Total);   // 2
```

**Lời thoại:**

> Phần cuối: static. Bình thường, mỗi object có bộ field riêng. Nhưng một field static thì thuộc về chính class, chỉ có một bản duy nhất, dùng chung cho mọi object.
>
> Ví dụ class Counter có field static Total. Mỗi lần tạo object mới, constructor tăng Total lên 1. Vì Total dùng chung, tạo hai object thì Total bằng 2. Bạn truy cập nó qua tên class: Counter chấm Total, không qua một object cụ thể.
>
> Bạn đoán: nếu tạo thêm một object Counter nữa thì Total bằng mấy? [dừng 3 giây] Bằng 3. Đây cũng là lý do Math chấm Sqrt hay Console chấm WriteLine được gọi qua tên class: chúng là static.

**Hiệu ứng:** Hai object Counter, mỗi cái nối một sợi dây tới một bảng đếm chung duy nhất gắn trên class; bảng đếm tăng 1, 2, rồi 3.

### Cảnh 9 · Ba lỗi hay gặp (09:30 – 10:40)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| Chương trình treo / crash StackOverflow khi gán property | Trong set viết Price = value (gọi lại chính nó) thay vì price = value |
| Gạch đỏ khi gán property chỉ đọc | Property chỉ có get hoặc private set |
| Gạch đỏ khi gọi obj.Total | Thành viên static gọi qua tên class: Counter.Total |

**Lời thoại:**

> Ba lỗi hay gặp. Thứ nhất, chương trình crash với stack overflow khi gán property: trong set bạn viết Price bằng value, với chữ P hoa, tức là property tự gọi lại chính nó mãi mãi. Phải gán vào field price chữ p thường. Thứ hai, Rider gạch đỏ khi gán một property: property đó chỉ có get, hoặc có private set. Thứ ba, gọi thành viên static qua một object bị gạch đỏ: hãy gọi qua tên class.

**Hiệu ứng:** Mỗi thẻ lật ra; ở thẻ 1, chữ P hoa và p thường được đặt cạnh nhau, khoanh đỏ chữ P hoa.

### Cảnh 10 · Làm mẫu trong Rider (10:40 – 13:50)

**Màn hình:** Mô phỏng Rider, 6 bước "Bước N/6":

1. Mở Program.cs, Ctrl + A, Delete.
2. Gõ `class Product` với `public string Name { get; set; }` — gõ tắt `prop` rồi Tab, Rider tạo sẵn mẫu property.
3. Gõ field `private decimal price;` và property `Price` có get, set kiểm tra `value < 0`.
4. Cố ý viết trong set `Price = value;`: Rider gạch hoặc cảnh báo đệ quy vô hạn. Sửa thành `price = value;`.
5. Code chính: `var p = new Product { Name = "But", Price = 5000 };` và in `$"{p.Name}: {p.Price:N0}"`. Chạy.
6. Thêm `p.Price = -1;` rồi chạy: crash ArgumentException "Gia am!". Xóa dòng đó.

**Lời thoại:**

> Bây giờ mình làm trong Rider.
>
> Bước một: mở Program chấm xi ét, Control cộng A rồi Delete.
>
> Bước hai: viết class Product. Để tạo property nhanh, gõ chữ prop rồi bấm Tab: Rider tạo sẵn mẫu public, kiểu, tên, get, set. Bạn chỉ cần sửa kiểu thành string và tên thành Name.
>
> Bước ba: viết field private decimal price, chữ p thường. Rồi property Price, chữ P hoa, có get trả về price, và set kiểm tra: nếu value nhỏ hơn 0 thì ném lỗi "Giá âm", ngược lại gán vào price.
>
> Bước bốn: mình cố ý gõ nhầm trong set thành Price hoa bằng value. Rider cảnh báo ngay rằng đây là đệ quy, property tự gọi lại chính nó. Sửa lại thành price thường.
>
> Bước năm: ở code chính phía trên class, tạo p bằng new Product, dùng ngoặc nhọn gán Name là "Bút" và Price là 5 nghìn. In tên và giá định dạng N0. Chạy, thấy "Bút: 5,000".
>
> Bước sáu: thêm dòng gán giá âm 1. Chạy: chương trình dừng với ArgumentException, thông báo "Giá âm". Người gác đã làm đúng việc của mình. Mình xóa dòng đó đi.

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào mẫu prop + Tab, chữ value trong set, cảnh báo đệ quy, object initializer, lỗi đỏ ArgumentException. Phím Tab hiện thành biểu tượng phím.

### Cảnh 11 · Bài tập 11.3 (13:50 – 14:45)

**Màn hình:** Đề bài tập 11.3 "Property có kiểm tra": tạo class `Student` có `Name` và `Score`. Setter của `Score` chỉ nhận 0–10; ngoài khoảng thì giữ nguyên giá trị cũ và in `Diem khong hop le`. Thêm property chỉ đọc `Rank` trả về `Gioi`/`Kha`/`Trung binh`/`Yeu` (như bài 5.2). Code chính có sẵn:

```csharp
var s = new Student { Name = "Chi", Score = 8.5 };
s.Score = 12;
Console.WriteLine($"{s.Name} - {s.Score} - {s.Rank}");
```

```text
Diem khong hop le
Chi - 8.5 - Gioi
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải của bài tập 11.3 trên dashboard".

**Lời thoại:**

> Giờ đến bài tập 11.3. Bạn viết class Student có Name và Score. Setter của Score chỉ chấp nhận điểm từ 0 đến 10; nếu ngoài khoảng thì giữ nguyên điểm cũ và in "Điểm không hợp lệ". Thêm property chỉ đọc Rank, trả về xếp loại giống bài 5.2. Code chính đã có sẵn trên dashboard.
>
> Video không giải bài này. Bạn tạm dừng và tự làm. Cần xem lời giải thì bấm nút Bài giải bên cạnh bài tập trên dashboard.

**Hiệu ứng:** Đề bài giữ yên. Cuối cảnh hiện "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết Level 11 (14:45 – 15:30)

**Màn hình:** Thẻ tóm tắt:

- { get; set; } · chỉ get · get; private set;
- set có kiểm tra: dùng value, gán vào field private
- Property tính toán: =>
- new X { A = ..., B = ... } (object initializer)
- static: một bản dùng chung, gọi qua tên class

Bên dưới: "Bài về nhà: 11.2 Tài khoản ngân hàng (nhiệm vụ bắt buộc) · 11.4 Mã tự tăng với static · 11.6 static hay instance?"

**Lời thoại:**

> Tóm lại, property là cánh cửa có người gác cho dữ liệu: get để đọc, set để ghi, và trong set bạn kiểm tra value trước khi cất. private set cho đọc mà không cho sửa từ ngoài. Đóng gói giúp dữ liệu luôn hợp lệ. Còn static là dữ liệu dùng chung cho cả class. Bài về nhà gồm 11.2, 11.4 và 11.6, trong đó 11.2 là nhiệm vụ bắt buộc. Hẹn gặp bạn ở Level 12: kế thừa và đa hình.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| object initializer | óp dếch i ni sơ lai dơ |
| auto-property | o tô pro pơ ti |
| ArgumentException | A guy mần ích xép sần |
| encapsulation | en cáp xiu lê sần |
| PriceWithVat | Prai Uýt Vát |
| private set | prai vịt xét |
| Product | Pro đắc |
| Price | Prai |
| Name | Nêm |
| Id | Ai đi |
| Balance | Ba lần |
| Counter.Total | Cao tơ chấm Tâu tồ |
| Counter | Cao tơ |
| Total | Tâu tồ |
| Student | Xtiu đần |
| Score | X co |
| Rank | Ranh |
| Value | Va liu |
| value | va liu |
| get | ghét |
| set | xét |
| throw | thrâu |
| prop | próp |
| Tab | Táp |
| decimal | đê xi mồ |
| static | xta tích |
| private | prai vịt |
| public | pắp lích |
| property | pro pơ ti |
| field | phiu |
| Math.Sqrt | Mát chấm Squa rút |
| N0 | en không |
| ATM | ây ti em |
| string | x trinh |
| int | in |
| var | va |

## Thông tin dựng video

- The one message: "Property la cua co nguoi gac: get de doc, set kiem tra value roi moi cat."
- Thư mục: `kich-ban/Level 11 - Bai hoc 2 - Property dong goi va static`
