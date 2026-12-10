# Kịch bản video – Level 13 · Bài học 4: Lưu đối tượng bằng JSON

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 13 · Lưu đối tượng bằng JSON (mã `t13d`) |
| Người xem | Đã biết class, property, List, đọc/ghi file |
| Mục tiêu sau video | Hiểu JSON là gì; dùng JsonSerializer.Serialize và Deserialize<T>; biết class cần property public get; set; kết hợp với File để lưu và nạp cả danh sách đối tượng; xử lý kết quả null bằng ?? |
| Thời lượng ước tính | khoảng 14 phút |
| Bài tập cuối video | Bài tập 13.9 "Danh bạ JSON" (bài về nhà) |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 13 · Bài 4", tiêu đề "Lưu đối tượng bằng JSON". Mục tiêu:

- Biến đối tượng thành chữ và ngược lại
- Lưu cả danh sách đối tượng ra file
- Nạp lại đúng như cũ

**Lời thoại:**

> Chào bạn, đây là bài cuối của Level 13. Ở bài trước, bạn đã lưu từng dòng chữ ra file. Nhưng với đối tượng có nhiều thuộc tính, như một liên hệ có tên và số điện thoại, việc tự ghép chuỗi và tự tách chuỗi khá vất vả. Hôm nay bạn học JSON, cách để C Sharp tự làm việc đó giúp bạn.

**Hiệu ứng:** Logo mờ vào; một thẻ đối tượng "Contact" biến thành một đoạn chữ JSON rồi biến ngược lại thành thẻ.

### Cảnh 2 · Nhắc lại bài trước (00:35 – 01:20)

**Màn hình:**

```csharp
string line = $"{b.Title}|{b.Author}|{(b.IsBorrowed ? 1 : 0)}";
string[] p = line.Split('|');
```

**Lời thoại:**

> Nhớ lại dự án thư viện ở mốc 4: để lưu một cuốn sách, bạn tự ghép tên, tác giả và trạng thái thành một dòng, ngăn cách bằng dấu gạch đứng. Khi đọc lại, bạn tự Split và tự đổi từng phần về đúng kiểu. Cách này chạy được, nhưng mỗi lần thêm một thuộc tính mới là phải sửa cả phần ghi lẫn phần đọc.

**Hiệu ứng:** Ba thuộc tính được ghép bằng dấu "|" thành một dòng, rồi bị cắt ra lại bằng Split; mỗi bước có biểu tượng cái kéo, keo dán.

### Cảnh 3 · Đặt vấn đề (01:20 – 02:05)

**Màn hình:** Class Contact có thêm Email, Address, Birthday; phần ghi và phần đọc đều phải sửa (tô đỏ).

**Lời thoại:**

> Giả sử danh bạ của bạn có thêm email, địa chỉ, ngày sinh. Mỗi thuộc tính mới đòi sửa cả code ghi lẫn code đọc, và chỉ cần lệch thứ tự một chút là dữ liệu bị đọc sai. Lỡ tên ai đó có dấu gạch đứng thì càng rối. Mình cần một định dạng chuẩn, và một công cụ tự chuyển đối tượng thành chữ, rồi chuyển ngược lại.

**Hiệu ứng:** Các thuộc tính mới làm dòng ghép dài ra; một tên có ký tự "|" làm phần tách bị lệch cột (đỏ).

### Cảnh 4 · JSON là gì (02:05 – 03:40)

**Màn hình:**

```json
{"Name":"An","Phone":"0901"}
```

```json
[
  {"Name":"An","Phone":"0901"},
  {"Name":"Binh","Phone":"0912"}
]
```

**Lời thoại:**

> JSON là một định dạng văn bản để lưu dữ liệu có cấu trúc. Nó dễ đọc bằng mắt, và được dùng ở khắp nơi, từ ứng dụng điện thoại tới các trang web.
>
> Một đối tượng trong JSON nằm trong cặp ngoặc nhọn. Bên trong là các cặp tên và giá trị: tên thuộc tính trong dấu nháy kép, dấu hai chấm, rồi giá trị. Chữ thì có nháy kép, số thì không. Các cặp cách nhau dấu phẩy.
>
> Một danh sách thì nằm trong cặp ngoặc vuông, các phần tử cách nhau dấu phẩy, giống mảng.
>
> Bạn không cần tự viết JSON bằng tay; C Sharp sẽ tạo và đọc nó giúp bạn.

**Hiệu ứng:** Đoạn JSON hiện với màu: tên thuộc tính một màu, giá trị một màu. Mũi tên nối từng cặp với property tương ứng của class Contact.

### Cảnh 5 · Serialize và Deserialize (03:40 – 05:30)

**Màn hình:**

```csharp
using System.Text.Json;

var p = new Contact { Name = "An", Phone = "0901" };
string json = JsonSerializer.Serialize(p);
Console.WriteLine(json);
var back = JsonSerializer.Deserialize<Contact>(json);
Console.WriteLine(back?.Name);

class Contact
{
    public string Name { get; set; } = "";
    public string Phone { get; set; } = "";
}
```

**Lời thoại:**

> Công cụ nằm trong thư viện System chấm Text chấm Json, class tên JsonSerializer.
>
> JsonSerializer chấm Serialize nhận một đối tượng và trả về chuỗi JSON. Quá trình này gọi là serialize, tạm hiểu là "đóng gói thành chữ".
>
> JsonSerializer chấm Deserialize làm ngược lại: nhận chuỗi JSON và tạo lại đối tượng. Trong cặp dấu nhỏ hơn lớn hơn, bạn cho biết kiểu đối tượng muốn tạo ra, ở đây là Contact.
>
> Kết quả của Deserialize có thể là null, ví dụ khi chuỗi là chữ null. Vì vậy mình viết back, chấm hỏi, chấm Name: dấu chấm hỏi nghĩa là nếu back là null thì không lấy Name nữa, tránh crash. Bạn sẽ học kỹ về null ở Level 15.
>
> Một điều kiện quan trọng: class phải có property public với get và set, thì JsonSerializer mới đọc và ghi được. Phần bằng chuỗi rỗng ở cuối mỗi property là giá trị mặc định, để Name không bao giờ là null.

**Hiệu ứng:** Thẻ Contact đi vào máy "Serialize" và ra chuỗi JSON; chuỗi đi vào máy "Deserialize<Contact>" và ra thẻ Contact mới giống hệt.

### Cảnh 6 · Đoán trước và giải thích (05:30 – 06:40)

**Màn hình:** Cùng code cảnh 5. Đếm ngược 5 giây, rồi kết quả:

```text
{"Name":"An","Phone":"0901"}
An
```

**Lời thoại:**

> Bạn thử đoán: hai dòng in ra là gì? [dừng 5 giây]
>
> Dòng đầu là chuỗi JSON: ngoặc nhọn, Name là An, Phone là 0901. Tên thuộc tính lấy đúng theo tên property trong class. Dòng thứ hai là An, tên của đối tượng mới được tạo lại từ chuỗi JSON. Dữ liệu đi một vòng, từ đối tượng ra chữ rồi về lại đối tượng, mà không mất gì.

**Hiệu ứng:** Kết quả hiện từng dòng; mũi tên vòng tròn "đối tượng → JSON → đối tượng".

### Cảnh 7 · Lưu và nạp cả danh sách với File (06:40 – 08:20)

**Màn hình:**

```csharp
var contacts = new List<Contact>
{
    new Contact { Name = "An", Phone = "0901" },
    new Contact { Name = "Binh", Phone = "0912" }
};
File.WriteAllText("contacts.json", JsonSerializer.Serialize(contacts));

var loaded = JsonSerializer.Deserialize<List<Contact>>(File.ReadAllText("contacts.json"))
             ?? new List<Contact>();
foreach (var c in loaded) Console.WriteLine($"{c.Name} - {c.Phone}");
```

**Lời thoại:**

> Sức mạnh thật sự là khi kết hợp với File. Serialize được cả một List các đối tượng, kết quả là một mảng JSON. Rồi WriteAllText ghi chuỗi đó ra file contacts chấm json. Chỉ một dòng.
>
> Khi nạp lại, ReadAllText đọc cả file, rồi Deserialize với kiểu List Contact tạo lại cả danh sách.
>
> Phần hai dấu chấm hỏi ở cuối nghĩa là: nếu kết quả bên trái là null, thì dùng giá trị bên phải, ở đây là một List rỗng. Nhờ vậy biến loaded không bao giờ là null, và vòng foreach chạy an toàn.
>
> Thêm thuộc tính Email vào class? Phần lưu và nạp không cần sửa gì: JSON tự có thêm cặp Email.

**Hiệu ứng:** List hai thẻ → Serialize → chuỗi JSON mảng → bay vào file contacts.json. Sau đó file → ReadAllText → Deserialize → List hai thẻ. Toán tử ?? có hình chiếc lưới đỡ "nếu null thì List rỗng".

### Cảnh 8 · Thử thay đổi: property không có set (08:20 – 09:20)

**Màn hình:**

```csharp
class Contact
{
    public string Name { get; set; } = "";
    public string Phone { get; } = "";   // khong co set
}
```

Kết quả nạp lại: `An - ` (Phone rỗng).

**Lời thoại:**

> Thử bỏ chữ set ở property Phone, rồi lưu và nạp lại. Bạn đoán số điện thoại có còn không? [dừng 3 giây] Khi nạp lại, Phone bị rỗng. JsonSerializer không gán được giá trị vào property không có set, và cũng không báo lỗi gì. Đây là lỗi khó thấy, nên hãy nhớ: property muốn lưu bằng JSON thì cần cả get và set, và đều là public.

**Hiệu ứng:** Khi nạp lại, ô Phone trên thẻ Contact trống, có dấu hỏi; nhãn "không báo lỗi!".

### Cảnh 9 · Ba lỗi hay gặp (09:20 – 10:20)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| Gạch đỏ JsonSerializer | Thiếu using System.Text.Json; |
| JSON ra {} hoặc thuộc tính bị rỗng khi nạp | Property phải public, có get; set; (field không được lưu) |
| Crash khi nạp lần đầu | File chưa có → kiểm tra File.Exists; kết quả null → dùng ?? |

**Lời thoại:**

> Ba lỗi hay gặp. Thứ nhất, Rider gạch đỏ chữ JsonSerializer: thiếu dòng using System chấm Text chấm Json. Thứ hai, chuỗi JSON chỉ ra cặp ngoặc nhọn rỗng, hoặc thuộc tính bị rỗng khi nạp: dữ liệu đang nằm trong field hoặc property private, hoặc property thiếu set. Thứ ba, chương trình crash ở lần chạy đầu tiên: file chưa tồn tại, hãy kiểm tra File chấm Exists; và nếu kết quả Deserialize là null, dùng hai dấu chấm hỏi để thay bằng danh sách rỗng.

**Hiệu ứng:** Mỗi thẻ lật ra khi giọng đọc tới; thẻ đang nói có viền vàng.

### Cảnh 10 · Làm mẫu trong Rider (10:20 – 13:20)

**Màn hình:** Mô phỏng Rider, 6 bước "Bước N/6":

1. Mở Program.cs, Ctrl + A, Delete.
2. Gõ class `Contact` với `Name`, `Phone` (get; set;) bên dưới code chính.
3. Gõ `var p = new Contact { Name = "An", Phone = "0901" };` rồi `JsonSerializer` → gạch đỏ; Alt + Enter → thêm `using System.Text.Json;`. In `JsonSerializer.Serialize(p)`. Chạy.
4. Tạo List 2 liên hệ, `File.WriteAllText("contacts.json", JsonSerializer.Serialize(contacts));`.
5. Nạp lại bằng `Deserialize<List<Contact>>(File.ReadAllText(...)) ?? new List<Contact>()`, in từng liên hệ. Chạy.
6. Cố ý xóa `set;` ở Phone, chạy lại: số điện thoại rỗng. Thêm lại `set;`. Mở contacts.json trong bin\Debug\net10.0 để xem nội dung JSON.

**Lời thoại:**

> Bây giờ mình làm trong Rider.
>
> Bước một: mở Program chấm xi ét, Control cộng A rồi Delete.
>
> Bước hai: bên dưới, viết class Contact với hai property public string Name và Phone, có get set, mặc định là chuỗi rỗng.
>
> Bước ba: ở code chính, tạo p là một Contact tên An. Gõ JsonSerializer: Rider gạch đỏ vì thiếu thư viện. Bấm Alt cộng Enter, chọn thêm using System chấm Text chấm Json. In JsonSerializer chấm Serialize của p. Chạy: thấy chuỗi JSON.
>
> Bước bốn: tạo List contacts gồm An và Bình. Ghi ra file bằng File chấm WriteAllText, nội dung là Serialize của contacts.
>
> Bước năm: nạp lại: Deserialize với kiểu List Contact, đọc từ File chấm ReadAllText, kèm hai dấu chấm hỏi new List Contact. Duyệt và in tên cùng số điện thoại. Chạy: hai dòng đúng như đã lưu.
>
> Bước sáu: mình cố ý xóa chữ set ở Phone. Chạy lại: số điện thoại rỗng mà không có lỗi nào. Thêm lại set. Cuối cùng, mở file contacts chấm json trong thư mục bin, Debug, net 10 chấm 0 để xem: đúng một mảng JSON hai đối tượng.

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào gạch đỏ JsonSerializer và menu Alt + Enter, chuỗi JSON trong khung Run, toán tử ??, ô Phone rỗng ở bước 6, nội dung file JSON. Phím tắt hiện thành biểu tượng phím.

### Cảnh 11 · Bài tập 13.9 (13:20 – 14:10)

**Màn hình:** Đề bài tập 13.9 "Danh bạ JSON" (bài về nhà): tạo danh sách 2 liên hệ (class `Contact` có `Name`, `Phone`), lưu ra `contacts.json` bằng `JsonSerializer`, rồi đọc lại từ file và in ra.

```text
Da luu 2 lien he
An - 0901
Binh - 0912
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải trên dashboard (bài về nhà: xem lời giải sẽ tính 0 điểm)".

**Lời thoại:**

> Bài học này không có bài tập hướng dẫn riêng, nên mình giới thiệu bài 13.9 trong phần Bài về nhà. Bạn tạo danh sách hai liên hệ, lưu ra file contacts chấm json bằng JsonSerializer, in "Đã lưu 2 liên hệ", rồi đọc lại từ file và in từng liên hệ.
>
> Video không giải bài này. Bạn tạm dừng và tự làm. Vì đây là bài về nhà, mở nút Bài giải sẽ tính 0 điểm, nên hãy cố tự làm trước.

**Hiệu ứng:** Đề bài giữ yên. Cuối cảnh hiện "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết Level 13 (14:10 – 14:50)

**Màn hình:** Thẻ tóm tắt:

- JSON: { "Ten": giá trị } · [ ... ] cho danh sách
- JsonSerializer.Serialize(obj) → chuỗi
- JsonSerializer.Deserialize<Kieu>(chuoi) → đối tượng (có thể null → ??)
- Property public get; set;
- Kết hợp File.WriteAllText / ReadAllText

Bên dưới: "Bài về nhà: 13.9 Danh bạ JSON".

**Lời thoại:**

> Tóm lại, JSON là định dạng văn bản chuẩn cho dữ liệu có cấu trúc. Serialize biến đối tượng thành chuỗi JSON, Deserialize tạo lại đối tượng từ chuỗi. Class cần property public có get set. Kết hợp với File, bạn lưu và nạp cả danh sách chỉ trong vài dòng. Chúc mừng bạn đã hoàn thành Level 13. Hẹn gặp bạn ở Level 14: Func, Action và lambda.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| JsonSerializer.Deserialize | Dây xần Xi ri ơ lai dơ chấm Đi xi ri ơ lai |
| JsonSerializer.Serialize | Dây xần Xi ri ơ lai dơ chấm Xi ri ơ lai |
| JsonSerializer | Dây xần Xi ri ơ lai dơ |
| System.Text.Json | Xít tầm chấm Téc chấm Dây xần |
| File.WriteAllText | Phai chấm Rai On Téc |
| File.ReadAllText | Phai chấm Rít On Téc |
| File.Exists | Phai chấm Ích dít |
| WriteAllText | Rai On Téc |
| ReadAllText | Rít On Téc |
| Deserialize | Đi xi ri ơ lai |
| Serialize | Xi ri ơ lai |
| serialize | xi ri ơ lai |
| contacts.json | con tắc chấm dây xần |
| Contact | Con tắc |
| contacts | con tắc |
| Birthday | Bớt đây |
| Address | Ơ đrét |
| Email | I meo |
| Phone | Phôn |
| Name | Nêm |
| Title | Tai tồ |
| Author | O thơ |
| IsBorrowed | Ít Bo râu |
| JSON | dây xần |
| json | dây xần |
| null | nồ |
| loaded | lâu địt |
| back | bách |
| Split | Xplít |
| File | Phai |
| Exists | Ích dít |
| Debug | Đi bấc |
| List | Lít |
| foreach | pho ít |
| using | diu ding |
| Alt + Enter | An cộng En tơ |
| string | x trinh |
| var | va |

## Thông tin dựng video

- The one message: "Serialize bien doi tuong thanh JSON, Deserialize tao lai doi tuong; property can public get; set;."
- Thư mục: `kich-ban/Level 13 - Bai hoc 4 - Luu doi tuong bang JSON`
