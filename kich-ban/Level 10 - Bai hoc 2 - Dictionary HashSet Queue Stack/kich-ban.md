# Kịch bản video – Level 10 · Bài học 2: Dictionary, HashSet, Queue, Stack

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 10 · Dictionary, HashSet, Queue, Stack (mã `t10b`) |
| Người xem | Đã biết List<T>, foreach |
| Mục tiêu sau video | Dùng Dictionary<TKey, TValue> để tra cứu theo khóa (gán, ContainsKey, TryGetValue, duyệt Key/Value); HashSet<T> cho tập không trùng; Queue<T> (FIFO: Enqueue, Dequeue) và Stack<T> (LIFO: Push, Pop, Peek) |
| Thời lượng ước tính | khoảng 16 phút |
| Bài tập cuối video | Bài tập 10.4 "Danh bạ điện thoại"; bài về nhà 10.3 (nhiệm vụ bắt buộc), 10.5, 10.6, 10.7 |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 10 · Bài 2", tiêu đề "Dictionary, HashSet, Queue, Stack". Bốn biểu tượng: cuốn từ điển, túi bi không trùng, hàng người xếp hàng, chồng đĩa.

**Lời thoại:**

> Chào bạn. Ở bài trước, bạn đã dùng List để lưu danh sách. Hôm nay mình học bốn kiểu collection khác, mỗi kiểu giỏi một việc riêng: Dictionary để tra cứu, HashSet để loại trùng, Queue để xếp hàng, và Stack để xếp chồng. Chọn đúng công cụ giúp code ngắn hơn và chạy nhanh hơn nhiều.

**Hiệu ứng:** Logo mờ vào; bốn biểu tượng bật ra lần lượt.

### Cảnh 2 · Nhắc lại bài trước (00:35 – 01:15)

**Màn hình:**

```csharp
var names = new List<string> { "An", "Binh", "Chi" };
bool has = names.Contains("Chi");
```

**Lời thoại:**

> Nhắc lại: List giữ phần tử theo thứ tự, truy cập bằng chỉ số 0, 1, 2. Muốn tìm một phần tử, Contains phải dò từ đầu tới cuối. Với vài phần tử thì không sao, nhưng với hàng triệu phần tử thì việc dò từng cái trở nên chậm.

**Hiệu ứng:** Kính lúp dò lần lượt từng ô của List.

### Cảnh 3 · Đặt vấn đề (01:15 – 02:00)

**Màn hình:** Danh bạ: An – 0901 111 222, Binh – 0912 345 678, Chi – 0987 000 111. Câu hỏi: "Số của Binh là gì?"

**Lời thoại:**

> Hãy nghĩ tới danh bạ điện thoại. Bạn không bao giờ hỏi "số điện thoại ở vị trí thứ 2 là gì". Bạn hỏi "số của Bình là gì". Tức là bạn tra cứu theo tên, không phải theo vị trí. Dùng hai List song song, một cho tên và một cho số, thì phải tìm vị trí của tên rồi mới lấy số, vừa rườm rà vừa dễ lệch. Dictionary giải quyết đúng việc này.

**Hiệu ứng:** Hai List song song; một mũi tên nối "Binh" với số tương ứng bị lệch hàng (đỏ). Sau đó gom thành từng cặp tên – số.

### Cảnh 4 · Dictionary: khóa và giá trị (02:00 – 04:20)

**Màn hình:**

```csharp
var stock = new Dictionary<string, int>
{
    ["tao"] = 10,
    ["cam"] = 5
};
stock["chuoi"] = 7;                     // them moi
stock["tao"] = 12;                      // ghi de
if (stock.ContainsKey("tao")) stock["tao"]--;
if (stock.TryGetValue("le", out int q)) Console.WriteLine(q);
foreach (var kv in stock)
    Console.WriteLine($"{kv.Key}: {kv.Value}");
```

**Lời thoại:**

> Dictionary, nghĩa là từ điển, lưu các cặp khóa và giá trị. Giống cuốn từ điển: tra theo từ, ra được nghĩa. Trong cặp dấu nhỏ hơn lớn hơn có hai kiểu: kiểu của khóa, rồi kiểu của giá trị. Ở đây khóa là tên trái cây kiểu string, giá trị là số lượng kiểu int.
>
> Gán bằng tên Dictionary, ngoặc vuông, khóa, bằng giá trị. Nếu khóa chưa có thì thêm mới; nếu đã có thì ghi đè giá trị cũ. Mỗi khóa là duy nhất.
>
> Đọc giá trị bằng stock ngoặc vuông "táo". Nhưng nếu khóa không tồn tại, cách đọc này sẽ crash. Vì vậy có hai cách an toàn. ContainsKey kiểm tra khóa có tồn tại không. TryGetValue thử lấy giá trị, giống TryParse: trả về true hay false, và đưa giá trị ra qua out.
>
> Khi duyệt bằng foreach, mỗi phần tử là một cặp, có chấm Key là khóa và chấm Value là giá trị.

**Hiệu ứng:** Dictionary hiện như một tủ có nhãn tên trên mỗi ngăn (khóa) thay vì số. Gán "chuoi" thêm ngăn mới; gán lại "tao" thay đồ trong ngăn cũ. TryGetValue với "le": đèn đỏ false, không crash.

### Cảnh 5 · Đoán trước (04:20 – 05:00)

**Màn hình:**

```csharp
var d = new Dictionary<string, int>();
d["a"] = 1;
d["b"] = 2;
d["a"] = 5;
Console.WriteLine($"{d.Count} {d["a"]}");
```

Đếm ngược 5 giây.

**Lời thoại:**

> Bạn thử đoán: sau bốn dòng này, Dictionary có mấy cặp, và giá trị của khóa "a" là bao nhiêu? [dừng 5 giây]

**Hiệu ứng:** Dòng `d["a"] = 5;` nhấp nháy.

### Cảnh 6 · Giải thích và HashSet (05:00 – 06:50)

**Màn hình:** Kết quả: `2 5`. Sau đó:

```csharp
var set = new HashSet<int> { 1, 2, 2, 3 };  // {1, 2, 3}
bool them = set.Add(2);                     // false, da co
Console.WriteLine(set.Count);               // 3
```

**Lời thoại:**

> Kết quả là 2 và 5. Chỉ có hai cặp, vì dòng thứ tư không thêm khóa mới, mà ghi đè giá trị của khóa "a" từ 1 thành 5. Mỗi khóa chỉ xuất hiện một lần.
>
> Ý tưởng "không trùng" này cũng là cốt lõi của HashSet, nghĩa là tập hợp. HashSet chỉ chứa giá trị, không có khóa, và tự động bỏ qua giá trị trùng. Tạo HashSet với 1, 2, 2, 3 thì chỉ còn 1, 2, 3.
>
> Phương thức Add của HashSet trả về true nếu thêm được, và false nếu giá trị đã có sẵn. Rất tiện để loại trùng hoặc kiểm tra "đã gặp chưa". Ngoài ra, Contains của HashSet và ContainsKey của Dictionary đều tìm cực nhanh, không phải dò từng phần tử như List.

**Hiệu ứng:** Cặp "a" giữ nguyên ngăn, đồ bên trong đổi 1 → 5. HashSet: các viên bi rơi vào túi, viên 2 thứ hai bị bật ra; set.Add(2) hiện false.

### Cảnh 7 · Queue và Stack (06:50 – 08:50)

**Màn hình:**

```csharp
var q = new Queue<string>();
q.Enqueue("A"); q.Enqueue("B"); q.Enqueue("C");
Console.WriteLine(q.Dequeue());   // A

var st = new Stack<int>();
st.Push(1); st.Push(2); st.Push(3);
Console.WriteLine(st.Pop());      // 3
Console.WriteLine(st.Peek());     // 2
```

**Lời thoại:**

> Hai collection cuối giống hai cảnh đời thường.
>
> Queue là hàng đợi, như xếp hàng mua vé: ai đến trước được phục vụ trước. Tiếng Anh gọi là FIFO, first in first out, vào trước ra trước. Enqueue là vào hàng, thêm vào cuối. Dequeue là ra khỏi hàng, lấy người ở đầu. A vào trước nên A ra trước.
>
> Stack là ngăn xếp, như chồng đĩa: đĩa đặt sau cùng nằm trên cùng và được lấy ra trước. Gọi là LIFO, last in first out, vào sau ra trước. Push là đặt lên chồng. Pop là lấy đĩa trên cùng ra. Peek là nhìn đĩa trên cùng mà không lấy ra. Đẩy 1, 2, 3 vào, Pop lấy ra 3, rồi Peek thấy 2 đang nằm trên cùng.
>
> Bạn đã gặp ngăn xếp ở bài đệ quy: chồng các lời gọi hàm chính là một Stack.

**Hiệu ứng:** Queue: hàng người, người mới vào cuối, người đầu hàng đi ra. Stack: chồng đĩa, đĩa mới đặt lên trên, đĩa trên cùng được nhấc ra; Peek: một con mắt nhìn đĩa trên cùng.

### Cảnh 8 · Thử thay đổi: chọn collection nào (08:50 – 10:00)

**Màn hình:**

| Tình huống | Chọn |
|---|---|
| Tra giá theo mã sản phẩm | Dictionary |
| Danh sách email không trùng | HashSet |
| Hàng đợi in tài liệu | Queue |
| Nút Undo (hoàn tác) | ? |

**Lời thoại:**

> Thử chọn collection cho từng tình huống. Tra giá theo mã sản phẩm: Dictionary, khóa là mã, giá trị là giá. Danh sách email đăng ký không được trùng: HashSet. Hàng đợi in tài liệu, ai gửi trước in trước: Queue.
>
> Còn nút Undo trong phần mềm soạn thảo, hoàn tác thao tác vừa làm gần nhất trước? [dừng 3 giây] Là Stack, vì thao tác sau cùng được hoàn tác trước tiên, đúng kiểu vào sau ra trước.

**Hiệu ứng:** Bảng hiện từng dòng; ô dấu hỏi sau 3 giây điền "Stack".

### Cảnh 9 · Ba lỗi hay gặp (10:00 – 11:10)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| Crash KeyNotFoundException | Đọc d[khoa] khi khóa không có → ContainsKey hoặc TryGetValue |
| Crash ArgumentException khi dùng .Add | Dictionary.Add với khóa đã có → dùng d[khoa] = ... để ghi đè |
| Crash InvalidOperationException | Dequeue/Pop khi Queue/Stack rỗng → kiểm tra Count > 0 |

**Lời thoại:**

> Ba lỗi hay gặp. Thứ nhất, crash với KeyNotFoundException: bạn đọc một khóa không tồn tại bằng ngoặc vuông. Hãy kiểm tra trước bằng ContainsKey, hoặc dùng TryGetValue. Thứ hai, Dictionary cũng có phương thức Add, nhưng nó crash nếu khóa đã tồn tại. Muốn thêm hoặc ghi đè thì dùng cách gán ngoặc vuông. Thứ ba, gọi Dequeue hoặc Pop khi Queue hoặc Stack đã rỗng: crash với InvalidOperationException. Kiểm tra Count lớn hơn 0 trước.

**Hiệu ứng:** Mỗi thẻ lật ra khi giọng đọc tới; thẻ đang nói có viền vàng.

### Cảnh 10 · Làm mẫu trong Rider (11:10 – 14:10)

**Màn hình:** Mô phỏng Rider, 6 bước "Bước N/6":

1. Mở Program.cs, Ctrl + A, Delete.
2. Gõ `var gia = new Dictionary<string, int>();` và gán `gia["tra sua"] = 30000;`, `gia["ca phe"] = 25000;`.
3. In `gia["ca phe"]`: 25000. Cố ý in `gia["nuoc cam"]`: chạy, crash KeyNotFoundException.
4. Sửa bằng `if (gia.TryGetValue("nuoc cam", out int g)) Console.WriteLine(g); else Console.WriteLine("Khong co mon nay");`. Chạy: `Khong co mon nay`.
5. Duyệt `foreach (var kv in gia) Console.WriteLine($"{kv.Key}: {kv.Value:N0}");`.
6. Thêm Stack: `var lichSu = new Stack<string>(); lichSu.Push("go chu A"); lichSu.Push("go chu B");` và `Console.WriteLine($"Hoan tac: {lichSu.Pop()}");`: `Hoan tac: go chu B`.

**Lời thoại:**

> Bây giờ mình làm trong Rider.
>
> Bước một: mở Program chấm xi ét, Control cộng A rồi Delete.
>
> Bước hai: tạo Dictionary giá đồ uống, khóa là tên món kiểu string, giá trị là giá kiểu int. Gán giá trà sữa và cà phê.
>
> Bước ba: in giá cà phê: 25 nghìn. Rồi mình cố ý in giá nước cam, món chưa có. Chạy lên, chương trình crash với KeyNotFoundException.
>
> Bước bốn: sửa bằng TryGetValue. Nếu tìm thấy thì in giá, ngược lại in "Không có món này". Chạy: không còn crash.
>
> Bước năm: duyệt cả Dictionary bằng foreach, in khóa và giá trị, giá trị định dạng N0 cho có phân cách hàng nghìn.
>
> Bước sáu: thử một Stack mô phỏng lịch sử thao tác. Đẩy vào "gõ chữ A", rồi "gõ chữ B". Gọi Pop để hoàn tác: in ra "gõ chữ B", thao tác gần nhất.

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào cặp kiểu <string, int>, lỗi đỏ KeyNotFoundException, nhánh else của TryGetValue, kết quả foreach, và chồng đĩa lichSu khi Pop. Phím tắt hiện thành biểu tượng phím.

### Cảnh 11 · Bài tập 10.4 (14:10 – 15:00)

**Màn hình:** Đề bài tập 10.4 "Danh bạ điện thoại": tạo danh bạ `Dictionary<string, string>` (tên → số), thêm 3 người. Nhập một tên để tra cứu: có thì in số, không có in `Khong tim thay <ten>`.

```text
Tra cuu: Binh
Binh: 0912 345 678
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải của bài tập 10.4 trên dashboard".

**Lời thoại:**

> Giờ đến bài tập 10.4. Bạn tạo một danh bạ bằng Dictionary, khóa là tên, giá trị là số điện thoại, cả hai đều kiểu string. Thêm ba người. Sau đó cho người dùng nhập một tên: nếu có thì in tên và số, nếu không có thì in "Không tìm thấy" kèm tên đó.
>
> Video không giải bài này. Bạn tạm dừng và tự làm. Cần xem lời giải thì bấm nút Bài giải bên cạnh bài tập trên dashboard.

**Hiệu ứng:** Đề bài giữ yên. Cuối cảnh hiện "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết Level 10 (15:00 – 15:45)

**Màn hình:** Thẻ tóm tắt:

- Dictionary<TKey, TValue>: d[khoa] = gia_tri · ContainsKey · TryGetValue · kv.Key / kv.Value
- HashSet<T>: không trùng, Add trả về false nếu đã có
- Queue<T>: Enqueue / Dequeue (vào trước ra trước)
- Stack<T>: Push / Pop / Peek (vào sau ra trước)

Bên dưới: "Bài về nhà: 10.3 Đếm tần suất từ (nhiệm vụ bắt buộc) · 10.5 Loại bỏ trùng lặp · 10.6 Kiểm tra dấu ngoặc · 10.7 Queue hay Stack?"

**Lời thoại:**

> Tóm lại, Dictionary tra cứu theo khóa, HashSet giữ các giá trị không trùng, Queue xếp hàng vào trước ra trước, và Stack xếp chồng vào sau ra trước. Sau bài tập 10.4, bạn làm bài về nhà 10.3, 10.5, 10.6 và 10.7, trong đó 10.3 là nhiệm vụ bắt buộc. Hẹn gặp bạn ở Level 11: lập trình hướng đối tượng, bắt đầu với class và object.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| Dictionary<TKey, TValue> | Đích sần ne ri Ti Ki, Ti Va liu |
| KeyNotFoundException | Ki Nót Phao ích xép sần |
| InvalidOperationException | In va lít Óp pơ rê sần ích xép sần |
| ArgumentException | A guy mần ích xép sần |
| first in first out | phơ xt in phơ xt ao |
| last in first out | lát in phơ xt ao |
| Dictionary | Đích sần ne ri |
| HashSet | Hét Xét |
| Queue | Kiu |
| Stack | Xtách |
| ContainsKey | Con tên Ki |
| TryGetValue | Trai Ghét Va liu |
| TryParse | Trai pác |
| Contains | Con tên |
| Enqueue | En kiu |
| Dequeue | Đi kiu |
| Push | Pút |
| Pop | Póp |
| Peek | Pích |
| Key | Ki |
| Value | Va liu |
| Count | Cao |
| Undo | Ăn đu |
| FIFO | phai phô |
| LIFO | lai phô |
| List | Lít |
| stock | xtóc |
| kv | ca vê |
| gia | giá |
| lichSu | lịch sử |
| set | xét |
| N0 | en không |
| Add | Át |
| foreach | pho ít |
| true | tru |
| false | phôn |
| string | x trinh |
| int | in |

## Thông tin dựng video

- The one message: "Dictionary tra theo khoa, HashSet khong trung, Queue vao truoc ra truoc, Stack vao sau ra truoc."
- Thư mục: `kich-ban/Level 10 - Bai hoc 2 - Dictionary HashSet Queue Stack`
