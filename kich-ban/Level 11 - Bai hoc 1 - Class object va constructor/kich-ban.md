# Kịch bản video – Level 11 · Bài học 1: Class, object và constructor

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 11 · Class, object và constructor (mã `t11a`) |
| Người xem | Đã biết biến, phương thức, List |
| Mục tiêu sau video | Hiểu class là bản thiết kế, object là sản phẩm; viết field, constructor, method; dùng new và this; hiểu public / private / protected |
| Thời lượng ước tính | khoảng 16 phút |
| Bài tập cuối video | Bài tập 11.1 "Lớp hình chữ nhật"; bài về nhà 11.5 |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 11 · Bài 1", tiêu đề "Class, object và constructor". Mục tiêu:

- Tạo kiểu dữ liệu của riêng bạn
- Gom dữ liệu và hành động vào một chỗ
- Tạo nhiều đối tượng từ một bản thiết kế

**Lời thoại:**

> Chào bạn, chào mừng đến Level 11, nơi bắt đầu lập trình hướng đối tượng, tiếng Anh là OOP. Đây là cách tổ chức code mà gần như mọi phần mềm lớn đều dùng. Hôm nay bạn học ba khái niệm nền tảng: class, object và constructor.

**Hiệu ứng:** Logo mờ vào; một bản vẽ thiết kế ngôi nhà hiện ra, rồi ba ngôi nhà được dựng lên từ bản vẽ đó.

### Cảnh 2 · Nhắc lại (00:35 – 01:20)

**Màn hình:**

```csharp
string ten = "An";
int tuoi = 20;
static void GioiThieu(string ten, int tuoi) =>
    Console.WriteLine($"Toi la {ten}, {tuoi} tuoi");
```

**Lời thoại:**

> Đến giờ, dữ liệu của bạn nằm trong các biến rời rạc như ten, tuoi, còn hành động nằm trong các hàm riêng như GioiThieu. Mỗi lần gọi hàm, bạn phải tự truyền đúng các biến vào. Với một người thì ổn. Nhưng với cả lớp học bốn mươi người thì sao?

**Hiệu ứng:** Các biến và hàm nằm rải rác trên màn hình như các mảnh ghép rời.

### Cảnh 3 · Đặt vấn đề (01:20 – 02:10)

**Màn hình:** Ba danh sách rời: `List<string> tens`, `List<int> tuois`, `List<string> lops`; một người bị lệch hàng giữa các danh sách.

**Lời thoại:**

> Để lưu thông tin bốn mươi học sinh, bạn có thể tạo ba danh sách riêng: tên, tuổi, lớp. Nhưng chỉ cần xóa nhầm một phần tử ở một danh sách là tên của người này đi kèm tuổi của người khác. Sẽ tự nhiên hơn nhiều nếu mỗi học sinh là một khối gồm đủ tên, tuổi, lớp, và biết tự giới thiệu bản thân. C Sharp cho phép bạn tự tạo ra kiểu dữ liệu như vậy, bằng class.

**Hiệu ứng:** Ba danh sách song song; một ô bị xóa khiến các hàng lệch nhau (đỏ). Sau đó mỗi hàng gom lại thành một thẻ học sinh.

### Cảnh 4 · Class và object (02:10 – 03:50)

**Màn hình:**

| Khái niệm | Ví dụ đời thường | Trong code |
|---|---|---|
| Class | Bản thiết kế ngôi nhà | class Person { ... } |
| Object | Ngôi nhà xây từ bản thiết kế | new Person("An", 20) |

**Lời thoại:**

> Class là bản thiết kế. Nó mô tả một loại đối tượng có những dữ liệu gì và làm được những việc gì. Ví dụ class Person mô tả: mỗi người có tên, có tuổi, và biết tự giới thiệu.
>
> Object, hay đối tượng, là một sản phẩm cụ thể tạo ra từ bản thiết kế. Từ một bản thiết kế nhà, bạn xây được nhiều ngôi nhà; mỗi nhà có màu sơn, chủ nhà riêng. Tương tự, từ class Person, bạn tạo được người tên An 20 tuổi, người tên Bình 25 tuổi, mỗi người mang dữ liệu riêng của mình.
>
> Thực ra bạn đã dùng object từ lâu: mỗi chuỗi string là một object, mỗi List cũng là một object. Từ khóa new mà bạn dùng với List chính là để tạo object.

**Hiệu ứng:** Bản thiết kế "Person" ở giữa; hai thẻ "An, 20" và "Binh, 25" bật ra từ bản thiết kế qua mũi tên "new".

### Cảnh 5 · Bên trong một class (03:50 – 06:00)

**Màn hình:**

```csharp
class Person
{
    // field (truong du lieu)
    private string name;
    private int age;

    // constructor: chay khi new
    public Person(string name, int age)
    {
        this.name = name;
        this.age = age;
    }

    // method
    public void Introduce()
    {
        Console.WriteLine($"Toi la {name}, {age} tuoi");
    }
}
```

**Lời thoại:**

> Một class thường có ba phần.
>
> Phần một là field, hay trường dữ liệu: các biến khai báo trực tiếp trong class, ở đây là name và age. Mỗi object có bộ field riêng của nó.
>
> Phần hai là constructor, hàm khởi tạo. Nó có tên trùng với tên class, và không có kiểu trả về, kể cả void. Constructor tự động chạy khi bạn viết new, để gán giá trị ban đầu cho các field.
>
> Bên trong constructor có chữ this. this nghĩa là "chính đối tượng này". Vì tham số và field cùng tên name, this chấm name chỉ field của đối tượng, còn name đứng một mình là tham số. Dòng this chấm name bằng name nghĩa là: lấy giá trị tham số cất vào field của đối tượng.
>
> Phần ba là method, phương thức, giống các hàm bạn đã học ở Level 9 nhưng nằm trong class và không có chữ static. Method dùng được trực tiếp các field của đối tượng, như Introduce in ra name và age.

**Hiệu ứng:** Ba phần của class tô ba màu kèm nhãn "field", "constructor", "method". Mũi tên từ tham số name sang this.name có nhãn "cất vào field".

### Cảnh 6 · Đoán trước (06:00 – 06:45)

**Màn hình:**

```csharp
var a = new Person("An", 20);
var b = new Person("Binh", 25);
b.Introduce();
a.Introduce();
```

Đếm ngược 5 giây.

**Lời thoại:**

> Bạn thử đoán: bốn dòng này in ra gì, và theo thứ tự nào? [dừng 5 giây]

**Hiệu ứng:** Hai thẻ a và b hiện cạnh code.

### Cảnh 7 · Giải thích và phạm vi truy cập (06:45 – 08:40)

**Màn hình:** Kết quả:

```text
Toi la Binh, 25 tuoi
Toi la An, 20 tuoi
```

Bảng:

| Từ khóa | Ai dùng được |
|---|---|
| public | Mọi nơi |
| private | Chỉ bên trong class (mặc định) |
| protected | Class đó và class con (Level 12) |

**Lời thoại:**

> Kết quả là Bình trước, An sau, vì b chấm Introduce được gọi trước. Hai dòng new tạo ra hai object riêng biệt, mỗi object có name và age của riêng nó. Khi gọi b chấm Introduce, method dùng dữ liệu của b. Khi gọi a chấm Introduce, method dùng dữ liệu của a. Cùng một method, nhưng kết quả phụ thuộc vào object đang gọi.
>
> Bạn để ý các chữ public và private. Đó là phạm vi truy cập. public nghĩa là mọi nơi đều dùng được. private nghĩa là chỉ code bên trong class mới dùng được; đây là mặc định nếu bạn không ghi gì. protected thì class đó và các class con dùng được, mình sẽ học ở Level 12.
>
> Ở ví dụ này, name và age là private: bên ngoài không đọc hay sửa trực tiếp được, ví dụ không thể viết a chấm age bằng âm 5. Còn constructor và Introduce là public để bên ngoài gọi được. Giữ dữ liệu private là nguyên tắc quan trọng, bài sau sẽ nói kỹ.

**Hiệu ứng:** Hai thẻ a và b, mỗi thẻ có ngăn dữ liệu riêng; lời gọi b.Introduce() làm thẻ b sáng. Bảng phạm vi: field private có ổ khóa, method public có cửa mở.

### Cảnh 8 · Thử thay đổi (08:40 – 09:40)

**Màn hình:**

```csharp
var c = new Person("Chi", 18);
c.age = 30;   // loi: age la private
```

**Lời thoại:**

> Thử tạo người thứ ba tên Chi, rồi viết c chấm age bằng 30 để sửa tuổi từ bên ngoài. Bạn đoán Rider phản ứng thế nào? [dừng 3 giây] Rider gạch đỏ, báo age không truy cập được vì nó là private. Đây không phải lỗi phiền phức, mà là sự bảo vệ: dữ liệu bên trong object chỉ được thay đổi qua những cách mà class cho phép.

**Hiệu ứng:** Dòng c.age = 30 gạch đỏ; ổ khóa trên field age rung nhẹ.

### Cảnh 9 · Ba lỗi hay gặp (09:40 – 10:50)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| Constructor bị báo lỗi kiểu trả về | Constructor không có kiểu trả về, kể cả void; tên trùng tên class |
| Gạch đỏ khi gọi method / field từ ngoài | Thiếu public |
| In ra tên trống hoặc tuổi 0 | Quên this.name = name, hoặc gán ngược name = this.name |

**Lời thoại:**

> Ba lỗi hay gặp. Thứ nhất, viết constructor có chữ void ở trước: khi đó nó không còn là constructor mà thành một method bình thường, và lời gọi new với tham số sẽ báo lỗi. Constructor không có kiểu trả về và có tên trùng tên class. Thứ hai, gọi method từ bên ngoài bị gạch đỏ: method đó chưa có public. Thứ ba, in ra tên rỗng hoặc tuổi bằng 0: trong constructor bạn quên gán vào field, hoặc gán ngược chiều.

**Hiệu ứng:** Mỗi thẻ lật ra khi giọng đọc tới; thẻ đang nói có viền vàng.

### Cảnh 10 · Làm mẫu trong Rider (10:50 – 14:00)

**Màn hình:** Mô phỏng Rider, 6 bước "Bước N/6":

1. Mở Program.cs, Ctrl + A, Delete.
2. Gõ phần code chính trước: `var p = new Person("An", 20);` và `p.Introduce();` — cả hai bị gạch đỏ.
3. Bên dưới, gõ `class Person` với hai field private `name`, `age`.
4. Gõ constructor `public Person(string name, int age)`; trong thân gõ `this.name = name; this.age = age;`. Dòng `new Person` hết gạch đỏ.
5. Gõ method `Introduce` nhưng cố ý quên `public`: lời gọi `p.Introduce()` vẫn gạch đỏ, rê chuột thấy "inaccessible due to its protection level". Thêm `public`: hết lỗi.
6. Thêm `var b = new Person("Binh", 25); b.Introduce();`. Chạy: 2 dòng giới thiệu.

**Lời thoại:**

> Bây giờ mình làm trong Rider.
>
> Bước một: mở Program chấm xi ét, Control cộng A rồi Delete.
>
> Bước hai: mình viết phần code chính trước: tạo p bằng new Person, An, 20, rồi gọi p chấm Introduce. Cả hai dòng bị gạch đỏ, vì class Person chưa tồn tại.
>
> Bước ba: bên dưới code chính, gõ class Person, mở ngoặc nhọn. Khai báo hai field private: string name và int age.
>
> Bước bốn: viết constructor: public Person, nhận string name và int age. Bên trong, this chấm name bằng name, this chấm age bằng age. Ngay khi viết xong, dòng new Person ở trên hết gạch đỏ.
>
> Bước năm: viết method Introduce, nhưng mình cố ý quên chữ public, chỉ viết void Introduce. Lời gọi p chấm Introduce vẫn gạch đỏ. Rê chuột vào, Rider báo method này không truy cập được do mức bảo vệ, vì mặc định là private. Thêm public vào, lỗi biến mất.
>
> Bước sáu: tạo thêm người thứ hai b là Bình, 25 tuổi, và gọi b chấm Introduce. Chạy: hai dòng giới thiệu, mỗi người một thông tin riêng.

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào các đường gạch đỏ biến mất dần khi class được viết, chữ this, thông báo lỗi protection level, khung Run. Phím tắt hiện thành biểu tượng phím.

### Cảnh 11 · Bài tập 11.1 (14:00 – 14:50)

**Màn hình:** Đề bài tập 11.1 "Lớp hình chữ nhật": tạo class `Rectangle` có 2 field `width`, `height`, constructor nhận 2 giá trị, và 2 method `Area()`, `Perimeter()`. Code chính có sẵn:

```csharp
var r = new Rectangle(5, 3);
Console.WriteLine($"Dien tich: {r.Area()}");
Console.WriteLine($"Chu vi: {r.Perimeter()}");

// class Rectangle ...
```

```text
Dien tich: 15
Chu vi: 16
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải của bài tập 11.1 trên dashboard".

**Lời thoại:**

> Giờ đến bài tập 11.1. Dashboard có sẵn phần code chính tạo hình chữ nhật 5 nhân 3 và in diện tích, chu vi. Bạn viết class Rectangle bên dưới, gồm hai field width và height, một constructor nhận hai giá trị, và hai method Area tính diện tích, Perimeter tính chu vi.
>
> Video không giải bài này. Bạn tạm dừng và tự làm. Cần xem lời giải thì bấm nút Bài giải bên cạnh bài tập trên dashboard.

**Hiệu ứng:** Đề bài giữ yên. Cuối cảnh hiện "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết (14:50 – 15:30)

**Màn hình:** Thẻ tóm tắt:

- Class = bản thiết kế · Object = sản phẩm (new)
- Field: dữ liệu · Constructor: chạy khi new · Method: hành động
- this = chính đối tượng này
- public mọi nơi · private trong class (mặc định) · protected class con

Bên dưới: "Bài về nhà: 11.5 Quản lý danh sách đối tượng".

**Lời thoại:**

> Tóm lại, class là bản thiết kế, object là sản phẩm tạo bằng new. Class gồm field chứa dữ liệu, constructor chạy khi tạo object, và method là hành động. this là chính đối tượng hiện tại. public cho mọi nơi dùng, private chỉ trong class. Sau bài tập 11.1, bạn làm bài về nhà 11.5. Hẹn gặp bạn ở bài sau: property, đóng gói và static.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| inaccessible due to its protection level | in ắc xét xi bồ điu tu ít pro téc sần le vồ |
| constructor | con xtrắc tơ |
| protected | pro téc tịt |
| private | prai vịt |
| public | pắp lích |
| Introduce | In tro điu |
| Person | Pơ xần |
| Rectangle | Réc ten gồ |
| Perimeter | Pơ ri mi tơ |
| Area | E ri a |
| width | uýt |
| height | hai |
| field | phiu |
| method | mé thợt |
| class | clát |
| object | óp dếch |
| this | đít |
| new | niu |
| GioiThieu | Giới Thiệu |
| OOP | ô ô pê |
| name | nêm |
| age | ết |
| List | Lít |
| void | voi |
| static | xta tích |
| string | x trinh |
| int | in |
| var | va |

## Thông tin dựng video

- The one message: "Class la ban thiet ke, object la san pham tao bang new; constructor chay khi new."
- Thư mục: `kich-ban/Level 11 - Bai hoc 1 - Class object va constructor`
