# Kịch bản video – Level 12 · Bài học 1: Kế thừa và đa hình

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 12 · Kế thừa và đa hình (mã `t12a`) |
| Người xem | Đã biết class, object, constructor, property, public/private |
| Mục tiêu sau video | Tạo class con bằng dấu :, gọi constructor cha bằng base(...); dùng virtual / override để ghi đè; hiểu đa hình: cùng lời gọi, hành vi theo đối tượng thật; hiểu protected |
| Thời lượng ước tính | khoảng 16 phút |
| Bài tập cuối video | Bài tập 12.1 "Nhân viên và quản lý"; bài về nhà 12.4, 12.5 |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 12 · Bài 1", tiêu đề "Kế thừa và đa hình". Mục tiêu:

- Tạo class mới dựa trên class có sẵn
- Ghi đè hành vi ở class con
- Một lời gọi, nhiều cách làm

**Lời thoại:**

> Chào bạn, chào mừng đến Level 12. Ở Level 11, bạn đã tự tạo class. Hôm nay mình học hai trụ cột còn lại của lập trình hướng đối tượng: kế thừa, để tạo class mới dựa trên class có sẵn mà không phải viết lại, và đa hình, để cùng một lời gọi nhưng mỗi đối tượng làm theo cách riêng của nó.

**Hiệu ứng:** Logo mờ vào; một sơ đồ cây: ô "Animal" ở trên, hai nhánh "Dog" và "Cat" bên dưới.

### Cảnh 2 · Nhắc lại Level 11 (00:35 – 01:15)

**Màn hình:**

```csharp
class Person
{
    public string Name { get; }
    public Person(string name) { Name = name; }
    public void Introduce() => Console.WriteLine($"Toi la {Name}");
}
```

**Lời thoại:**

> Nhắc lại: một class gồm dữ liệu như property Name, constructor chạy khi new, và method như Introduce. Mỗi class là một bản thiết kế riêng. Nhưng khi nhiều bản thiết kế có chung rất nhiều thứ, viết riêng từng cái sẽ gây ra một vấn đề quen thuộc.

**Hiệu ứng:** Class Person hiện với ba phần tô màu như bài trước.

### Cảnh 3 · Đặt vấn đề (01:15 – 02:05)

**Màn hình:** Hai class Dog và Cat đặt cạnh nhau, giống hệt nhau ở Name, constructor; chỉ khác dòng Speak. Phần trùng tô đỏ.

**Lời thoại:**

> Giả sử bạn làm chương trình sở thú, có class Dog và class Cat. Cả hai đều có tên, đều có constructor nhận tên, đều biết kêu. Chỉ có tiếng kêu là khác: chó kêu "gâu gâu", mèo kêu "meo meo". Viết hai class riêng thì phần giống nhau bị lặp lại hoàn toàn. Thêm chim, cá, hổ thì lặp lại thêm mấy lần nữa. Mình muốn viết phần chung một lần, và mỗi loài chỉ viết phần khác biệt.

**Hiệu ứng:** Phần code trùng giữa Dog và Cat nhấp nháy đỏ; sau đó phần trùng trượt lên trên gom thành class "Animal".

### Cảnh 4 · Kế thừa: class cha và class con (02:05 – 04:10)

**Màn hình:**

```csharp
class Animal
{
    public string Name { get; }
    public Animal(string name) { Name = name; }
    public virtual void Speak() => Console.WriteLine($"{Name}: ...");
}

class Dog : Animal
{
    public Dog(string name) : base(name) { }
    public override void Speak() => Console.WriteLine($"{Name}: Gau gau!");
}
```

**Lời thoại:**

> Kế thừa nghĩa là class con nhận lại mọi thứ public và protected của class cha. Cách viết: sau tên class con, đặt dấu hai chấm và tên class cha. class Dog, hai chấm, Animal, đọc là: Dog kế thừa Animal, hay Dog là một Animal.
>
> Nhờ vậy, Dog tự động có property Name và method Speak mà không cần viết lại.
>
> Constructor thì không được thừa kế tự động. Constructor của Dog cần gọi constructor của cha để gán tên. Cách viết: sau ngoặc tròn của constructor, đặt dấu hai chấm, chữ base, và truyền tham số. base nghĩa là class cha. base, ngoặc, name nghĩa là: chuyển name lên cho constructor của Animal xử lý.
>
> Còn phần khác biệt là tiếng kêu. Trong Animal, method Speak có chữ virtual, nghĩa là "cho phép class con viết lại". Trong Dog, method Speak có chữ override, nghĩa là "viết đè lên phiên bản của cha".

**Hiệu ứng:** Mũi tên từ Dog lên Animal có nhãn "kế thừa (:)". Name và Speak của Animal "chảy" xuống Dog. base(name) có mũi tên đưa name lên constructor Animal. virtual và override tô vàng, nối với nhau.

### Cảnh 5 · Đoán trước (04:10 – 04:55)

**Màn hình:**

```csharp
Animal[] zoo = { new Dog("Lu"), new Cat("Mun") };
foreach (Animal a in zoo) a.Speak();
```

(Cat viết giống Dog, override Speak in "Meo meo!"). Đếm ngược 5 giây.

**Lời thoại:**

> Giờ đến câu hỏi thú vị. Mảng zoo có kiểu Animal, nhưng chứa một Dog tên Lu và một Cat tên Mun. Vòng lặp gọi a chấm Speak, với a có kiểu Animal. Bạn đoán: máy in ra tiếng kêu của Animal, tức ba chấm, hay tiếng kêu riêng của từng con? [dừng 5 giây]

**Hiệu ứng:** Hai thẻ Dog và Cat nằm trong các ngăn có nhãn "Animal".

### Cảnh 6 · Đa hình (04:55 – 06:50)

**Màn hình:** Kết quả:

```text
Lu: Gau gau!
Mun: Meo meo!
```

**Lời thoại:**

> Máy in tiếng kêu riêng của từng con: Lu gâu gâu, Mun meo meo. Đây chính là đa hình.
>
> Biến a có kiểu Animal, nên ở mỗi lượt bạn chỉ biết chắc nó là một con vật nào đó. Nhưng khi chạy, máy nhìn vào đối tượng thật nằm bên trong. Lượt đầu, đối tượng thật là Dog, nên máy gọi Speak của Dog. Lượt hai, đối tượng thật là Cat, nên gọi Speak của Cat. Cùng một dòng code a chấm Speak, nhưng hành vi khác nhau tùy đối tượng thật.
>
> Sức mạnh của đa hình là: vòng lặp không cần biết có bao nhiêu loài. Mai bạn thêm class Bird kế thừa Animal và override Speak, chỉ cần bỏ một con chim vào mảng, vòng lặp vẫn giữ nguyên mà chim tự kêu đúng tiếng của nó.

**Hiệu ứng:** Mũi tên a.Speak() đi vào thẻ "Animal", rồi "xuyên qua" lớp vỏ Animal để tìm đối tượng thật bên trong (Dog, rồi Cat), bật đúng method Speak của nó. Cuối cảnh, thẻ Bird được thêm vào mảng và kêu "Chip chip", vòng lặp không đổi.

### Cảnh 7 · protected và gọi phiên bản của cha (06:50 – 08:20)

**Màn hình:**

```csharp
class Animal
{
    protected int age;
    public virtual void Speak() => Console.WriteLine("...");
}
class Puppy : Animal
{
    public override void Speak()
    {
        base.Speak();                    // goi ban cua cha
        Console.WriteLine($"Toi moi {age} thang tuoi");
    }
}
```

**Lời thoại:**

> Hai chi tiết nữa. Thứ nhất, protected: thành viên protected không truy cập được từ bên ngoài, giống private, nhưng class con thì dùng được. Field age ở đây là protected, nên Puppy đọc được age, còn code bên ngoài thì không.
>
> Thứ hai, đôi khi class con không muốn thay thế hoàn toàn, mà muốn làm thêm. Khi đó, trong method override, bạn gọi base chấm Speak để chạy phiên bản của cha trước, rồi viết thêm phần riêng.

**Hiệu ứng:** Ổ khóa trên age có lỗ khóa riêng cho class con. base.Speak() có mũi tên đi lên Animal rồi quay về.

### Cảnh 8 · Thử thay đổi: bỏ virtual / override (08:20 – 09:30)

**Màn hình:**

```csharp
class Animal { public void Speak() => Console.WriteLine("..."); }
class Dog : Animal { public new void Speak() => Console.WriteLine("Gau gau!"); }
Animal a = new Dog();
a.Speak();
```

**Lời thoại:**

> Thử bỏ virtual và override. Nếu Dog viết một method Speak trùng tên mà không override, Rider sẽ cảnh báo, và bạn phải dùng chữ new để nói "đây là method mới, che method của cha". Với biến a kiểu Animal chứa một Dog, bạn đoán a chấm Speak in gì? [dừng 3 giây] In ra ba chấm, phiên bản của Animal. Không có virtual và override thì không có đa hình: máy chỉ nhìn kiểu của biến, không nhìn đối tượng thật. Vì vậy, muốn đa hình thì luôn đi cặp virtual ở cha và override ở con.

**Hiệu ứng:** Mũi tên a.Speak() dừng lại ở lớp vỏ Animal, không xuyên vào bên trong; kết quả "..." có dấu X nhỏ.

### Cảnh 9 · Ba lỗi hay gặp (09:30 – 10:40)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| Gạch đỏ ở constructor class con | Cha không có constructor rỗng → thêm : base(...) |
| Gạch đỏ: cannot override because it is not virtual | Thêm virtual ở method của cha |
| Gọi qua biến kiểu cha mà ra hành vi của cha | Thiếu cặp virtual / override |

**Lời thoại:**

> Ba lỗi hay gặp. Thứ nhất, constructor của class con bị gạch đỏ: class cha chỉ có constructor cần tham số, nên con phải gọi base với đủ tham số. Thứ hai, Rider báo không thể override vì method của cha không phải virtual: thêm virtual ở cha. Thứ ba, gọi qua biến kiểu cha mà vẫn ra hành vi của cha: thiếu cặp virtual và override.

**Hiệu ứng:** Mỗi thẻ lật ra khi giọng đọc tới; thẻ đang nói có viền vàng.

### Cảnh 10 · Làm mẫu trong Rider (10:40 – 13:50)

**Màn hình:** Mô phỏng Rider, 6 bước "Bước N/6":

1. Mở Program.cs, Ctrl + A, Delete.
2. Gõ class `Animal` có `Name`, constructor, `public virtual void Speak()`.
3. Gõ `class Dog : Animal` và constructor `public Dog(string name) { }`: gạch đỏ (thiếu base). Bấm Alt + Enter, chọn tạo constructor gọi base: Rider viết `: base(name)`.
4. Gõ `override` rồi dấu cách: Rider liệt kê các method override được; chọn Speak, sửa nội dung thành "Gau gau!".
5. Thêm class `Cat` tương tự. Code chính: mảng `Animal[] zoo` và vòng foreach gọi `a.Speak()`. Chạy: 2 dòng.
6. Cố ý xóa chữ `virtual` ở Animal: các chữ override bị gạch đỏ, rê chuột thấy lỗi "not virtual". Thêm lại virtual.

**Lời thoại:**

> Bây giờ mình làm trong Rider.
>
> Bước một: mở Program chấm xi ét, Control cộng A rồi Delete.
>
> Bước hai: viết class Animal với property Name, constructor nhận tên, và method public virtual void Speak in tên kèm ba chấm.
>
> Bước ba: viết class Dog, hai chấm, Animal. Gõ constructor public Dog nhận name, thân rỗng. Rider gạch đỏ, vì Animal không có constructor rỗng. Đặt con trỏ vào chỗ lỗi, bấm Alt cộng Enter, chọn tạo constructor gọi base: Rider tự thêm hai chấm base name.
>
> Bước bốn: trong Dog, gõ chữ override rồi dấu cách. Rider hiện danh sách các method có thể ghi đè. Chọn Speak, Rider tạo sẵn khung method. Sửa nội dung thành in tên kèm "Gâu gâu".
>
> Bước năm: viết class Cat tương tự, kêu "Meo meo". Ở code chính, tạo mảng Animal gồm một Dog và một Cat, rồi foreach gọi a chấm Speak. Chạy: mỗi con kêu đúng tiếng của mình.
>
> Bước sáu: mình cố ý xóa chữ virtual ở Animal. Các chữ override ở Dog và Cat lập tức bị gạch đỏ; rê chuột thấy thông báo không thể override vì method không phải virtual. Thêm lại virtual là hết lỗi.

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào dấu ":", menu Alt + Enter tạo base, danh sách gợi ý sau chữ override, khung Run, đường gạch đỏ khi xóa virtual. Phím tắt hiện thành biểu tượng phím.

### Cảnh 11 · Bài tập 12.1 (13:50 – 14:45)

**Màn hình:** Đề bài tập 12.1 "Nhân viên và quản lý": class `Employee` (Name, BaseSalary) có `virtual decimal GetSalary()` trả về lương cơ bản. Class `Manager : Employee` thêm `Bonus` và override `GetSalary()` = lương cơ bản + thưởng. Code chính có sẵn:

```csharp
var list = new List<Employee>
{
    new Employee("An", 10000000),
    new Manager("Binh", 15000000, 5000000)
};
foreach (var e in list)
    Console.WriteLine($"{e.Name}: {e.GetSalary():N0}");
```

```text
An: 10,000,000
Binh: 20,000,000
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải của bài tập 12.1 trên dashboard".

**Lời thoại:**

> Giờ đến bài tập 12.1. Bạn viết class Employee có tên và lương cơ bản, với method virtual GetSalary trả về lương cơ bản. Rồi viết class Manager kế thừa Employee, thêm tiền thưởng, và override GetSalary để trả về lương cơ bản cộng thưởng. Code chính trên dashboard đã có sẵn danh sách và vòng lặp in lương.
>
> Video không giải bài này. Bạn tạm dừng và tự làm. Cần xem lời giải thì bấm nút Bài giải bên cạnh bài tập trên dashboard.

**Hiệu ứng:** Đề bài giữ yên. Cuối cảnh hiện "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết (14:45 – 15:25)

**Màn hình:** Thẻ tóm tắt:

- class Con : Cha — kế thừa public và protected
- Constructor con: : base(...)
- virtual ở cha + override ở con → đa hình
- base.Method() gọi phiên bản của cha
- protected: class con dùng được, bên ngoài không

Bên dưới: "Bài về nhà: 12.4 Mini RPG · 12.5 Đa hình khi chạy".

**Lời thoại:**

> Tóm lại, class con kế thừa class cha bằng dấu hai chấm, và gọi constructor của cha bằng base. Cặp virtual ở cha và override ở con tạo nên đa hình: cùng một lời gọi, máy chạy phiên bản của đối tượng thật. protected cho class con dùng mà bên ngoài không dùng được. Sau bài tập 12.1, bạn làm bài về nhà 12.4 và 12.5. Hẹn gặp bạn ở bài sau: abstract class và interface.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| cannot override because it is not virtual | ken nót âu vơ rai bi cót ít ít nót vơ chu ồ |
| not virtual | nót vơ chu ồ |
| GetSalary | Ghét Xa la ri |
| BaseSalary | Bết Xa la ri |
| Employee | Em ploi i |
| Manager | Ma nơ giơ |
| Bonus | Bâu nợt |
| Animal | A ni mồ |
| Puppy | Pắp pi |
| Speak | Xpích |
| Introduce | In tro điu |
| Person | Pơ xần |
| virtual | vơ chu ồ |
| override | âu vơ rai |
| protected | pro téc tịt |
| base | bết |
| Dog | Đóc |
| Cat | Két |
| Bird | Bớt |
| zoo | du |
| Name | Nêm |
| name | nêm |
| age | ết |
| new | niu |
| Lu | Lu |
| Mun | Mun |
| foreach | pho ít |
| Alt + Enter | An cộng En tơ |
| N0 | en không |
| List | Lít |
| string | x trinh |
| decimal | đê xi mồ |

## Thông tin dựng video

- The one message: "Con ke thua cha bang dau :; virtual o cha + override o con tao nen da hinh."
- Thư mục: `kich-ban/Level 12 - Bai hoc 1 - Ke thua va da hinh`
