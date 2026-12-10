# Kịch bản video – Level 15 · Bài học 3: Pattern matching và null an toàn

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 15 · Pattern matching và null an toàn (mã `t15c`) |
| Người xem | Đã biết switch expression, record, class |
| Mục tiêu sau video | Hiểu null và NullReferenceException; dùng string?, int?, ?., ??, HasValue/Value; kiểm tra kiểu bằng is; dùng relational pattern (>= 90) và property pattern ({ Total: >= 500000 }) trong switch |
| Thời lượng ước tính | khoảng 16 phút |
| Bài tập cuối video | Bài tập 15.6 "Null an toàn"; bài về nhà 15.5 (nhiệm vụ bắt buộc), 15.7 |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 15 · Bài 3", tiêu đề "Pattern matching và null an toàn". Mục tiêu:

- Không còn crash vì null
- Kiểm tra kiểu và giá trị gọn gàng
- Viết điều kiện phức tạp bằng switch

**Lời thoại:**

> Chào bạn, đây là bài cuối của Level 15. Hôm nay mình giải quyết một trong những lỗi phổ biến nhất trong lập trình: lỗi null, khi một biến không chứa gì mà bạn lại dùng nó. Sau đó mình học pattern matching, cách viết điều kiện phức tạp một cách ngắn gọn.

**Hiệu ứng:** Logo mờ vào; một chiếc hộp rỗng có nhãn "null".

### Cảnh 2 · Nhắc lại (00:35 – 01:20)

**Màn hình:**

```csharp
var loaded = JsonSerializer.Deserialize<List<Contact>>(json) ?? new List<Contact>();
Console.WriteLine(back?.Name);
```

**Lời thoại:**

> Ở bài JSON của Level 13, bạn đã gặp hai ký hiệu lạ: hai dấu chấm hỏi, và dấu chấm hỏi đứng trước dấu chấm. Mình đã hứa sẽ giải thích kỹ ở Level 15. Cả hai đều liên quan tới null.

**Hiệu ứng:** Hai ký hiệu ?? và ?. được khoanh vàng.

### Cảnh 3 · Đặt vấn đề (01:20 – 02:10)

**Màn hình:**

```csharp
string? note = null;
Console.WriteLine(note.Length);
```

Khung Run: `NullReferenceException`.

**Lời thoại:**

> null nghĩa là "không có gì". Một biến kiểu string có thể chưa trỏ tới chuỗi nào cả, giá trị của nó là null. Nếu bạn gọi note chấm Length trong khi note là null, chương trình crash với NullReferenceException. Giống như hỏi "cuốn sổ này dày bao nhiêu trang" khi trong tay không có cuốn sổ nào. Lỗi này xảy ra rất thường xuyên, vì dữ liệu từ người dùng hay từ file đôi khi bị thiếu.

**Hiệu ứng:** Bàn tay mở ra không có gì, dấu hỏi "Length?"; bóng đỏ NullReferenceException bật ra.

### Cảnh 4 · Kiểu có thể null, ?. và ?? (02:10 – 04:10)

**Màn hình:**

```csharp
string? nickname = null;
Console.WriteLine(nickname?.Length ?? 0);   // 0
int? score = null;
Console.WriteLine(score ?? -1);             // -1
score = 8;
Console.WriteLine($"{score.HasValue} {score.Value}");   // True 8
```

**Lời thoại:**

> Dấu chấm hỏi sau tên kiểu, như string chấm hỏi, nghĩa là "có thể là null". Viết vậy để chính bạn và Rider nhớ rằng phải xử lý trường hợp null. int chấm hỏi là số nguyên có thể chưa có giá trị.
>
> Toán tử dấu chấm hỏi chấm: nickname chấm hỏi chấm Length. Nếu nickname là null, cả biểu thức trả về null thay vì crash. Nếu không null, nó lấy Length như bình thường.
>
> Toán tử hai dấu chấm hỏi: a, chấm hỏi chấm hỏi, b. Nếu a là null thì dùng b. Kết hợp lại, nickname chấm hỏi chấm Length chấm hỏi chấm hỏi 0 nghĩa là: lấy độ dài biệt danh, nếu không có biệt danh thì lấy 0.
>
> Với int chấm hỏi, HasValue cho biết đã có giá trị chưa, và Value lấy giá trị đó.

**Hiệu ứng:** ?. như một cánh cửa có người gác: hộp rỗng thì trả "null" nhẹ nhàng thay vì vỡ. ?? như một chiếc lưới đỡ: null rơi xuống thì đổi thành giá trị dự phòng 0.

### Cảnh 5 · Đoán trước: is (04:10 – 04:50)

**Màn hình:**

```csharp
object x = 42;
if (x is int n && n > 10) Console.WriteLine($"So lon: {n}");
object y = "abc";
if (y is int m) Console.WriteLine(m); else Console.WriteLine("Khong phai so");
```

Đếm ngược 5 giây.

**Lời thoại:**

> Phần thứ hai: pattern matching. Biến kiểu object có thể chứa bất cứ thứ gì. Bạn thử đoán: hai câu if này in ra gì? [dừng 5 giây]

**Hiệu ứng:** Từ khóa is nhấp nháy.

### Cảnh 6 · Giải thích is (04:50 – 06:00)

**Màn hình:** Kết quả:

```text
So lon: 42
Khong phai so
```

**Lời thoại:**

> Kết quả là "Số lớn 42" và "Không phải số".
>
> x is int n làm hai việc cùng lúc: kiểm tra x có phải int không, và nếu đúng thì cất giá trị vào biến n mới, kiểu int, để dùng ngay. Vì x chứa 42, điều kiện đúng, và n lớn hơn 10 cũng đúng.
>
> y chứa chuỗi "abc", không phải int, nên y is int m sai, chạy nhánh else. Không cần ép kiểu thủ công, không lo crash.

**Hiệu ứng:** x đi qua cổng "is int": đèn xanh, giá trị 42 rơi vào hộp n. y đi qua: đèn đỏ.

### Cảnh 7 · Pattern trong switch (06:00 – 08:00)

**Màn hình:**

```csharp
int score = 85;
string rank = score switch
{
    >= 90 => "Xuat sac",
    >= 80 => "Gioi",
    _ => "Can co gang"
};

decimal Fee(Order o) => o switch
{
    { Total: >= 500000 } => 0,
    { City: "HCM" } => 15000,
    _ => 30000
};
record Order(decimal Total, string City, bool Express);
```

**Lời thoại:**

> Pattern matching mạnh nhất khi dùng trong switch expression. Ở Level 5, mỗi nhánh của switch là một giá trị cụ thể. Giờ nhánh có thể là một điều kiện.
>
> Lớn hơn hoặc bằng 90 là relational pattern, mẫu so sánh. Với score bằng 85, nhánh đầu sai, nhánh hai đúng, nên rank là "Giỏi". Các nhánh được xét từ trên xuống, giống else if.
>
> Với đối tượng, bạn kiểm tra property ngay trong nhánh bằng property pattern: ngoặc nhọn, tên property, hai chấm, mẫu. Ngoặc nhọn Total lớn hơn hoặc bằng 500 nghìn nghĩa là: đơn có tổng từ 500 nghìn trở lên. Ngoặc nhọn City là "HCM" nghĩa là: đơn giao trong thành phố Hồ Chí Minh. Gọn hơn nhiều so với một chuỗi if else.

**Hiệu ứng:** Điểm 85 đi xuống qua các nhánh, dừng ở ">= 80". Đơn hàng: thẻ Order đi qua nhánh "{ Total: >= 500000 }" (soi vào ô Total), rồi "{ City: "HCM" }" (soi vào ô City).

### Cảnh 8 · Thử thay đổi: thứ tự nhánh (08:00 – 09:00)

**Màn hình:** Đảo hai nhánh đầu trong Fee:

```csharp
decimal Fee(Order o) => o switch
{
    { City: "HCM" } => 15000,
    { Total: >= 500000 } => 0,
    _ => 30000
};
```

Với đơn `new Order(650000, "HCM", false)`.

**Lời thoại:**

> Thử đảo thứ tự, đặt nhánh HCM lên trước, rồi tính phí cho đơn 650 nghìn giao trong HCM. Bạn đoán phí là bao nhiêu? [dừng 3 giây] Là 15 nghìn, dù đơn đủ điều kiện miễn phí. Vì nhánh HCM đứng trước và đã khớp. Giống bài if else: đặt điều kiện ưu tiên cao nhất lên đầu.

**Hiệu ứng:** Thẻ đơn hàng dừng ở nhánh đầu "HCM"; nhãn "miễn phí" bên dưới mờ đi.

### Cảnh 9 · Ba lỗi hay gặp (09:00 – 10:10)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| Crash NullReferenceException | Biến null mà gọi .Thuộc tính → dùng ?. và ?? |
| Rider cảnh báo "possible null reference" | Biến kiểu string? → xử lý null trước khi dùng |
| Crash khi đọc .Value của int? | Chưa có giá trị → kiểm tra HasValue hoặc dùng ?? |

**Lời thoại:**

> Ba lỗi hay gặp. Thứ nhất, crash với NullReferenceException: biến đang là null mà bạn gọi thuộc tính của nó. Dùng dấu chấm hỏi chấm và hai dấu chấm hỏi. Thứ hai, Rider gạch vàng cảnh báo có thể null: đó là lời nhắc hữu ích, hãy xử lý trường hợp null. Thứ ba, crash khi đọc chấm Value của một int chấm hỏi: biến chưa có giá trị, hãy kiểm tra HasValue trước, hoặc dùng hai dấu chấm hỏi.

**Hiệu ứng:** Mỗi thẻ lật ra khi giọng đọc tới; thẻ 2 có đường gạch vàng minh họa.

### Cảnh 10 · Làm mẫu trong Rider (10:10 – 13:20)

**Màn hình:** Mô phỏng Rider, 6 bước "Bước N/6":

1. Mở Program.cs, Ctrl + A, Delete.
2. Gõ `string? note = null;` và `Console.WriteLine(note.Length);`: Rider gạch vàng cảnh báo. Chạy: crash NullReferenceException.
3. Sửa thành `note?.Length ?? 0`. Chạy: 0.
4. Gõ `int? score = null;` in `score ?? -1`; gán `score = 8;` in `score.HasValue` và `score.Value`.
5. Gõ record `Order` và hàm `Fee` với property pattern. Gõ `{ ` trong nhánh switch: Rider gợi ý tên property Total, City, Express.
6. In phí của 3 đơn: (650000, "Ha Noi"), (200000, "HCM"), (200000, "Da Nang"): 0, 15,000, 30,000.

**Lời thoại:**

> Bây giờ mình làm trong Rider.
>
> Bước một: mở Program chấm xi ét, Control cộng A rồi Delete.
>
> Bước hai: tạo string chấm hỏi note bằng null, rồi in note chấm Length. Rider gạch vàng dưới note, cảnh báo nó có thể là null. Mình cứ chạy thử: chương trình crash với NullReferenceException.
>
> Bước ba: sửa thành note chấm hỏi chấm Length, chấm hỏi chấm hỏi 0. Cảnh báo biến mất. Chạy: in ra 0.
>
> Bước bốn: tạo int chấm hỏi score bằng null, in score chấm hỏi chấm hỏi âm 1: được âm 1. Gán score bằng 8, rồi in HasValue và Value: True và 8.
>
> Bước năm: ở cuối file, khai báo record Order với Total, City, Express. Viết hàm Fee dùng switch expression. Khi gõ dấu ngoặc nhọn trong một nhánh, Rider gợi ý ngay các property của Order. Viết ba nhánh như ví dụ.
>
> Bước sáu: in phí của ba đơn: 650 nghìn ở Hà Nội, 200 nghìn ở HCM, 200 nghìn ở Đà Nẵng. Chạy: 0, 15 nghìn, và 30 nghìn.

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào đường gạch vàng, lỗi đỏ NullReferenceException, toán tử ?. và ??, danh sách gợi ý property trong ngoặc nhọn, khung Run. Phím tắt hiện thành biểu tượng phím.

### Cảnh 11 · Bài tập 15.6 (13:20 – 14:10)

**Màn hình:** Đề bài tập 15.6 "Null an toàn": khai báo `string? nickname = null;` và `int? score = null;`. In biệt danh (mặc định `(chua co)`), độ dài biệt danh (mặc định 0), điểm (mặc định -1). Sau đó gán `score = 8` và in `HasValue`, `Value`.

```text
Biet danh: (chua co)
Do dai: 0
Diem: -1
Co diem chua? True, diem = 8
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải của bài tập 15.6 trên dashboard".

**Lời thoại:**

> Giờ đến bài tập 15.6. Bạn khai báo biệt danh và điểm, cả hai ban đầu là null. In biệt danh, nếu chưa có thì in "chưa có"; in độ dài biệt danh, mặc định 0; in điểm, mặc định âm 1. Sau đó gán điểm bằng 8 và in HasValue cùng Value, đúng như mẫu.
>
> Video không giải bài này. Bạn tạm dừng và tự làm. Cần xem lời giải thì bấm nút Bài giải bên cạnh bài tập trên dashboard.

**Hiệu ứng:** Đề bài giữ yên. Cuối cảnh hiện "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết Level 15 (14:10 – 14:55)

**Màn hình:** Thẻ tóm tắt:

- string? / int?: có thể null
- a?.B: null thì không crash · a ?? b: null thì dùng b
- HasValue / Value cho int?
- x is int n: kiểm tra kiểu và gán
- switch: >= 90 => ... · { Total: >= 500000 } => ...

Bên dưới: "Bài về nhà: 15.5 Tính phí vận chuyển (nhiệm vụ bắt buộc) · 15.7 Sửa lỗi: NullReferenceException".

**Lời thoại:**

> Tóm lại, dấu chấm hỏi sau kiểu báo rằng biến có thể null. Dấu chấm hỏi chấm tránh crash khi gặp null, hai dấu chấm hỏi cho giá trị dự phòng. is vừa kiểm tra kiểu vừa gán biến. Và trong switch, bạn dùng được mẫu so sánh và mẫu property. Bài về nhà gồm 15.5 và 15.7, trong đó 15.5 là nhiệm vụ bắt buộc. Chúc mừng bạn đã hoàn thành Level 15. Hẹn gặp bạn ở Level 16, level cuối cùng: async và dự án tổng hợp.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| JsonSerializer.Deserialize | Dây xần Xi ri ơ lai dơ chấm Đi xi ri ơ lai |
| NullReferenceException | Nồ Re phơ rần ích xép sần |
| possible null reference | pót xi bồ nồ re phơ rần |
| relational pattern | ri lê sần nồ pát tơn |
| property pattern | pro pơ ti pát tơn |
| pattern matching | pát tơn mát ching |
| HasValue | Hét Va liu |
| Express | Ích xprét |
| nickname | ních nêm |
| Contact | Con tắc |
| Length | Leng |
| object | óp dếch |
| Value | Va liu |
| Total | Tâu tồ |
| Order | O đơ |
| City | Xi ti |
| Name | Nêm |
| Fee | Phi |
| score | x co |
| rank | ranh |
| note | nốt |
| back | bách |
| loaded | lâu địt |
| record | re cót |
| null | nồ |
| abc | a bê xê |
| HCM | hồ chí minh |
| is | ít |
| True | Tru |
| List | Lít |
| switch | xuýt |
| string | x trinh |
| decimal | đê xi mồ |
| bool | bun |
| int | in |
| var | va |

## Thông tin dựng video

- The one message: "?. va ?? de khong bao gio crash vi null; is va switch pattern de viet dieu kien gon."
- Thư mục: `kich-ban/Level 15 - Bai hoc 3 - Pattern matching va null an toan`
