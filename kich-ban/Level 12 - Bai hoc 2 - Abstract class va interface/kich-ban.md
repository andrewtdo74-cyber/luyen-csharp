# Kịch bản video – Level 12 · Bài học 2: Abstract class và interface

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 12 · Abstract class và interface (mã `t12b`) |
| Người xem | Đã biết kế thừa, virtual / override, đa hình |
| Mục tiêu sau video | Viết abstract class với abstract method; hiểu không new được abstract class; viết interface và implement nhiều interface; biết chọn abstract class hay interface |
| Thời lượng ước tính | khoảng 16 phút |
| Bài tập cuối video | Bài tập 12.3 "Interface phương tiện" (bài về nhà); bài về nhà 12.2 (nhiệm vụ bắt buộc), 12.6 |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 12 · Bài 2", tiêu đề "Abstract class và interface". Mục tiêu:

- Class chỉ để làm khuôn, không tạo trực tiếp
- Bắt class con phải viết một method
- "Hợp đồng" về khả năng: interface

**Lời thoại:**

> Chào bạn, đây là bài cuối của phần hướng đối tượng cơ bản. Ở bài trước, class con có thể override method của cha, nhưng không bắt buộc. Hôm nay bạn học hai công cụ giúp đặt ra những quy định chặt chẽ hơn: abstract class, khuôn mẫu bắt buộc class con phải hoàn thiện, và interface, một bản hợp đồng về khả năng.

**Hiệu ứng:** Logo mờ vào; một khuôn bánh rỗng và một tờ hợp đồng có chữ ký hiện cạnh tiêu đề.

### Cảnh 2 · Nhắc lại bài trước (00:35 – 01:15)

**Màn hình:**

```csharp
class Animal
{
    public virtual void Speak() => Console.WriteLine("...");
}
class Dog : Animal
{
    public override void Speak() => Console.WriteLine("Gau gau!");
}
```

**Lời thoại:**

> Nhắc lại: Animal có method virtual Speak, in ra ba chấm. Dog override để kêu gâu gâu. Nhờ vậy có đa hình. Nhưng hãy để ý hai điều hơi lạ ở đây.

**Hiệu ứng:** Hai class hiện như bài trước; dòng "..." của Animal có dấu hỏi.

### Cảnh 3 · Đặt vấn đề (01:15 – 02:05)

**Màn hình:**

```csharp
var a = new Animal("???");   // mot "con vat" chung chung?
a.Speak();                   // "..."
```

Bên cạnh: class Bird quên override Speak → cũng in "...".

**Lời thoại:**

> Điều lạ thứ nhất: bạn có thể viết new Animal, tạo ra một "con vật" chung chung, không phải chó, không phải mèo. Trong thực tế, không có con vật nào chỉ là "con vật". Điều lạ thứ hai: nếu ai đó viết class Bird mà quên override Speak, chim sẽ kêu ba chấm, và máy không hề báo lỗi. Mình muốn máy giúp chặn cả hai điều này.

**Hiệu ứng:** Thẻ "new Animal" có hình con vật mờ không rõ hình dạng; thẻ Bird kêu "..." với dấu X vàng.

### Cảnh 4 · abstract class (02:05 – 04:10)

**Màn hình:**

```csharp
abstract class Shape
{
    public abstract double Area();   // khong co than ham
    public void Print() => Console.WriteLine($"{GetType().Name}: {Area():F2}");
}

class Circle : Shape
{
    public double R { get; init; }
    public override double Area() => Math.PI * R * R;
}
```

**Lời thoại:**

> Thêm chữ abstract trước class, nghĩa là trừu tượng. Một abstract class chỉ dùng làm khuôn: bạn không thể new nó trực tiếp. Hình học chung chung, Shape, không có diện tích cụ thể; chỉ hình tròn, hình vuông mới có.
>
> Bên trong, method Area cũng có chữ abstract, và không có thân hàm, chỉ có dấu chấm phẩy. Nó nói rằng: mọi hình đều phải tính được diện tích, nhưng cách tính để class con quyết định. Class con nào kế thừa Shape mà không override Area thì Rider báo lỗi ngay. Đó là cách bắt buộc.
>
> Abstract class vẫn có thể chứa code bình thường dùng chung, như method Print. Print gọi Area, và nhờ đa hình, Area của đúng hình thật sẽ chạy. GetType chấm Name trả về tên class của đối tượng thật, ví dụ "Circle".
>
> Ở Circle có chữ init thay cho set: property chỉ gán được lúc tạo đối tượng, sau đó không đổi được nữa.

**Hiệu ứng:** Shape hiện như khuôn bánh có một ô trống hình dấu hỏi "Area()". Circle lấp đầy ô trống bằng công thức π·R². Dòng `new Shape()` bị gạch đỏ.

### Cảnh 5 · Đoán trước (04:10 – 04:55)

**Màn hình:**

```csharp
Shape s = new Circle { R = 1 };
s.Print();
```

Đếm ngược 5 giây.

**Lời thoại:**

> Bạn thử đoán: biến s kiểu Shape, chứa một hình tròn bán kính 1. Gọi s chấm Print, màn hình in ra gì? Nhớ: Print in tên class và diện tích với hai chữ số lẻ. [dừng 5 giây]

**Hiệu ứng:** Thẻ Circle nằm trong vỏ "Shape".

### Cảnh 6 · Giải thích (04:55 – 06:00)

**Màn hình:** Kết quả: `Circle: 3.14`.

**Lời thoại:**

> Kết quả là Circle hai chấm 3 chấm 14. Print nằm trong Shape, nhưng GetType chấm Name trả về tên đối tượng thật là Circle. Print gọi Area, và vì đối tượng thật là Circle, Area của Circle chạy: pi nhân 1 nhân 1, làm tròn hai chữ số là 3 chấm 14.
>
> Đây là cách viết rất phổ biến: phần chung đặt ở abstract class, phần riêng bắt buộc class con viết, và đa hình nối hai phần lại với nhau.

**Hiệu ứng:** Mũi tên từ Print đi xuống Area của Circle rồi quay về với 3.14.

### Cảnh 7 · interface: bản hợp đồng (06:00 – 08:00)

**Màn hình:**

```csharp
interface IPayable
{
    decimal GetAmount();
}
interface IPrintable
{
    void Print();
}
class Invoice : IPayable, IPrintable
{
    public decimal GetAmount() => 1000m;
    public void Print() => Console.WriteLine("Hoa don");
}
```

**Lời thoại:**

> Interface là một bản hợp đồng. Nó chỉ liệt kê những gì phải có, không có code bên trong. Interface IPayable nói: ai ký hợp đồng này phải có method GetAmount trả về số tiền. Theo quy ước, tên interface bắt đầu bằng chữ I hoa.
>
> Một class ký hợp đồng, hay implement interface, bằng dấu hai chấm giống kế thừa. Class Invoice, hóa đơn, implement cả IPayable lẫn IPrintable, cách nhau dấu phẩy. Nó cam kết có cả GetAmount và Print, và phải viết code cho cả hai, với chữ public.
>
> Điểm khác biệt quan trọng: một class chỉ được kế thừa một class cha, nhưng có thể implement nhiều interface. Và interface cũng không new được, giống abstract class.

**Hiệu ứng:** Hai tờ hợp đồng IPayable và IPrintable; class Invoice ký vào cả hai, mỗi điều khoản được đánh dấu tích khi method tương ứng được viết.

### Cảnh 8 · Thử thay đổi: chọn cái nào (08:00 – 09:20)

**Màn hình:**

| Tình huống | Chọn |
|---|---|
| Circle, Square đều "là một" Shape, dùng chung Print | abstract class |
| Hóa đơn, Lương, Học phí đều "có thể trả tiền" | interface |
| Xe đạp, Ô tô đều "có thể di chuyển" | ? |

**Lời thoại:**

> Vậy khi nào dùng abstract class, khi nào dùng interface? Một gợi ý dễ nhớ. Nếu các class có quan hệ "là một", như hình tròn là một hình, và cần dùng chung code, chọn abstract class. Nếu chỉ cần chung một khả năng, như hóa đơn, bảng lương, học phí đều có thể trả tiền dù chẳng liên quan gì nhau, chọn interface.
>
> Bạn thử chọn cho dòng cuối: xe đạp và ô tô đều có thể di chuyển, mỗi loại tính quãng đường theo tốc độ riêng, không có code chung. [dừng 3 giây] Interface là lựa chọn hợp lý, và đó cũng chính là bài tập của hôm nay.

**Hiệu ứng:** Bảng hiện từng dòng; ô dấu hỏi sau 3 giây điền "interface".

### Cảnh 9 · Ba lỗi hay gặp (09:20 – 10:30)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| Gạch đỏ: cannot create an instance of the abstract type | Không new abstract class / interface; new class con |
| Gạch đỏ ở tên class con: does not implement | Thiếu override method abstract hoặc thiếu method của interface |
| Method của interface báo lỗi phạm vi | Method implement interface phải là public |

**Lời thoại:**

> Ba lỗi hay gặp. Thứ nhất, viết new Shape hoặc new IPayable: Rider báo không thể tạo đối tượng từ kiểu trừu tượng. Hãy new một class con cụ thể. Thứ hai, tên class con bị gạch đỏ với thông báo does not implement: bạn chưa viết đủ các method abstract hoặc các method mà interface yêu cầu. Thứ ba, viết method của interface mà quên public: Rider báo lỗi, vì phần implement interface phải là public.

**Hiệu ứng:** Mỗi thẻ lật ra khi giọng đọc tới; thẻ đang nói có viền vàng.

### Cảnh 10 · Làm mẫu trong Rider (10:30 – 13:40)

**Màn hình:** Mô phỏng Rider, 6 bước "Bước N/6":

1. Mở Program.cs, Ctrl + A, Delete.
2. Gõ `abstract class Shape` với `public abstract double Area();` và method `Print`.
3. Gõ `class Square : Shape` rỗng: tên Square gạch đỏ. Alt + Enter → "Implement missing members": Rider tạo sẵn `public override double Area()`. Viết `=> Side * Side;` và property `Side`.
4. Code chính: cố ý gõ `var s = new Shape();`: gạch đỏ. Đổi thành `Shape s = new Square { Side = 2 }; s.Print();`. Chạy: `Square: 4.00`.
5. Gõ `interface IPayable { decimal GetAmount(); }` và `class Invoice : IPayable` rỗng: gạch đỏ; Alt + Enter → implement: Rider tạo `public decimal GetAmount()`. Viết `=> 1000m;`.
6. In `new Invoice().GetAmount()`: 1000.

**Lời thoại:**

> Bây giờ mình làm trong Rider.
>
> Bước một: mở Program chấm xi ét, Control cộng A rồi Delete.
>
> Bước hai: viết abstract class Shape, có public abstract double Area, kết thúc bằng chấm phẩy, không có thân hàm. Thêm method Print in tên class và diện tích.
>
> Bước ba: viết class Square kế thừa Shape, để trống thân. Tên Square bị gạch đỏ, vì chưa override Area. Bấm Alt cộng Enter, chọn Implement missing members, nghĩa là viết các thành viên còn thiếu. Rider tạo sẵn method override Area. Mình thêm property Side, và cho Area trả về Side nhân Side.
>
> Bước bốn: ở code chính, mình cố ý viết var s bằng new Shape. Rider gạch đỏ: không thể tạo đối tượng từ abstract class. Sửa thành Shape s bằng new Square với Side bằng 2, rồi gọi s chấm Print. Chạy: Square hai chấm 4 chấm 00.
>
> Bước năm: viết interface IPayable có decimal GetAmount. Viết class Invoice implement IPayable, để trống. Tên Invoice gạch đỏ. Lại Alt cộng Enter, chọn implement, Rider tạo sẵn public decimal GetAmount. Cho nó trả về 1000.
>
> Bước sáu: in new Invoice chấm GetAmount. Chạy: 1000.

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào chữ abstract, đường gạch đỏ dưới Square và Invoice, menu Alt + Enter "Implement missing members", code được Rider tự sinh, lỗi new Shape(). Phím tắt hiện thành biểu tượng phím.

### Cảnh 11 · Bài tập 12.3 (13:40 – 14:40)

**Màn hình:** Đề bài tập 12.3 "Interface phương tiện" (bài về nhà): tạo interface `IVehicle` với `string Name { get; }` và `int Move(int hours)` trả về quãng đường. `Bike` đi 15 km/h, `Car` đi 60 km/h. Code chính có sẵn:

```csharp
IVehicle[] vs = { new Bike(), new Car() };
foreach (var v in vs)
    Console.WriteLine($"{v.Name} di duoc {v.Move(3)} km");
```

```text
Xe dap di duoc 45 km
O to di duoc 180 km
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải trên dashboard (bài về nhà: xem lời giải sẽ tính 0 điểm)".

**Lời thoại:**

> Bài học này không có bài tập hướng dẫn riêng, nên mình giới thiệu bài 12.3 trong phần Bài về nhà. Bạn tạo interface IVehicle có property Name và method Move nhận số giờ, trả về quãng đường. Rồi viết hai class Bike đi 15 ki lô mét một giờ và Car đi 60 ki lô mét một giờ. Code chính trên dashboard sẽ in quãng đường mỗi xe đi trong 3 giờ.
>
> Video không giải bài này. Bạn tạm dừng và tự làm. Vì đây là bài về nhà, mở nút Bài giải sẽ tính 0 điểm, nên hãy cố tự làm trước.

**Hiệu ứng:** Đề bài giữ yên. Cuối cảnh hiện "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết Level 12 (14:40 – 15:20)

**Màn hình:** Thẻ tóm tắt:

- abstract class: không new được, abstract method bắt buộc override
- interface: hợp đồng, tên bắt đầu bằng I, method public
- Kế thừa 1 class, implement nhiều interface
- "Là một" + code chung → abstract class · khả năng chung → interface
- Alt + Enter → Implement missing members

Bên dưới: "Bài về nhà: 12.2 Các hình học (nhiệm vụ bắt buộc) · 12.3 Interface phương tiện · 12.6 Interface".

**Lời thoại:**

> Tóm lại, abstract class là khuôn mẫu không new được, với các method abstract mà class con bắt buộc phải viết. Interface là bản hợp đồng về khả năng; một class kế thừa được một class nhưng implement được nhiều interface. Khi thiếu thành viên, cứ Alt cộng Enter để Rider tạo khung giúp. Bài về nhà gồm 12.2, 12.3 và 12.6, trong đó 12.2 là nhiệm vụ bắt buộc. Hẹn gặp bạn ở Level 13: xử lý lỗi và làm việc với file.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| cannot create an instance of the abstract type | ken nót cri ết ơn in xtần ốp đi áp xtrắc tai |
| Implement missing members | Im pli mần mít xing mem bơ |
| does not implement | đắt nót im pli mần |
| GetType().Name | Ghét Tai chấm Nêm |
| GetType | Ghét Tai |
| GetAmount | Ghét Ơ mao |
| IPayable | Ai Pê ơ bồ |
| IPrintable | Ai Prin tơ bồ |
| IVehicle | Ai Vi hi cồ |
| Invoice | In voi |
| Shape | Sếp |
| Circle | Xơ cồ |
| Square | Xqua |
| Side | Xai |
| Area | E ri a |
| Print | Prin |
| Move | Mu |
| Bike | Bai |
| Car | Ca |
| Bird | Bớt |
| Animal | A ni mồ |
| Speak | Xpích |
| Dog | Đóc |
| abstract | áp xtrắc |
| interface | in tơ phết |
| implement | im pli mần |
| virtual | vơ chu ồ |
| override | âu vơ rai |
| init | i nít |
| Math.PI | Mát chấm Pai |
| F2 | ép hai |
| Name | Nêm |
| Alt + Enter | An cộng En tơ |
| decimal | đê xi mồ |
| double | đấp bồ |
| string | x trinh |
| int | in |
| var | va |

## Thông tin dựng video

- The one message: "Abstract class la khuon bat buoc class con hoan thien; interface la hop dong ve kha nang."
- Thư mục: `kich-ban/Level 12 - Bai hoc 2 - Abstract class va interface`
