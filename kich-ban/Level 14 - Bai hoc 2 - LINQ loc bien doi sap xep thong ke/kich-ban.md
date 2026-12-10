# Kịch bản video – Level 14 · Bài học 2: LINQ — lọc, biến đổi, sắp xếp, thống kê

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 14 · LINQ — lọc, biến đổi, sắp xếp, thống kê (mã `t14b`) |
| Người xem | Đã biết lambda, Func, List, vòng lặp lọc và cộng dồn |
| Mục tiêu sau video | Dùng Where, Select, OrderBy/OrderByDescending, ThenBy, First/FirstOrDefault, Any, Count, Sum, Average, Max, Min, ToList; nối chuỗi lệnh; tránh lỗi First không tìm thấy |
| Thời lượng ước tính | khoảng 16 phút |
| Bài tập cuối video | Bài tập 14.4 "Lọc và biến đổi"; bài về nhà 14.5, 14.6 (nhiệm vụ bắt buộc), 14.7, 14.10 |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 14 · Bài 2", tiêu đề "LINQ". Mục tiêu:

- Lọc dữ liệu trong một dòng
- Biến đổi, sắp xếp, thống kê
- Thay vòng lặp dài bằng chuỗi lệnh dễ đọc

**Lời thoại:**

> Chào bạn. Ở bài trước, bạn đã biết lambda và cách truyền hàm vào hàm. Hôm nay là lúc dùng sức mạnh đó: LINQ, bộ công cụ xử lý danh sách của C Sharp. Những việc trước đây bạn cần cả vòng lặp, như lọc, sắp xếp, tính tổng, giờ chỉ cần một dòng ngắn và dễ đọc.

**Hiệu ứng:** Logo mờ vào; một vòng lặp dài 6 dòng co lại thành một dòng LINQ.

### Cảnh 2 · Nhắc lại bài trước (00:35 – 01:15)

**Màn hình:**

```csharp
static int Apply(Func<int, int> f, int value) => f(value);
Console.WriteLine(Apply(x => x + 100, 7));   // 107
```

**Lời thoại:**

> Nhắc lại: hàm Apply nhận một Func, và người gọi cắm lambda vào để quyết định hành vi. LINQ là một tập hợp các hàm được viết sẵn theo đúng tinh thần đó. Bạn chỉ cần cắm lambda để nói: lọc theo điều kiện gì, sắp xếp theo gì, tính tổng của gì.

**Hiệu ứng:** Ổ cắm f của Apply biến thành nhiều ổ cắm mang tên Where, Select, OrderBy.

### Cảnh 3 · Đặt vấn đề (01:15 – 02:05)

**Màn hình:**

```csharp
var scores = new List<int> { 7, 9, 4, 10, 6 };

var high1 = new List<int>();
foreach (int s in scores)
    if (s >= 7) high1.Add(s);
```

**Lời thoại:**

> Đây là cách bạn đã quen để lọc điểm từ 7 trở lên: tạo danh sách rỗng, duyệt từng điểm, nếu đủ điều kiện thì thêm vào. Bốn dòng cho một việc đơn giản. Nếu cần thêm sắp xếp giảm dần rồi lấy ba điểm cao nhất, code sẽ dài gấp đôi, và người đọc phải dò từng dòng mới hiểu bạn đang làm gì.

**Hiệu ứng:** Bốn dòng vòng lặp hiện ra, rồi phình thêm vài dòng nữa với nhãn "sắp xếp?", "lấy 3?".

### Cảnh 4 · Where và Select (02:05 – 04:00)

**Màn hình:**

```csharp
var high2 = scores.Where(s => s >= 7).ToList();       // 7 9 10
var x10   = scores.Select(s => s * 10).ToList();      // 70 90 40 100 60
```

**Lời thoại:**

> Với LINQ, việc lọc chỉ còn một dòng: scores chấm Where, ngoặc, s mũi tên s lớn hơn hoặc bằng 7. Where nghĩa là "ở chỗ mà", tức là lấy những phần tử thỏa điều kiện. Lambda nhận từng phần tử s và trả về true hoặc false: true thì giữ, false thì bỏ.
>
> Select nghĩa là chọn, nhưng thực chất là biến đổi: mỗi phần tử đi qua lambda và trở thành một giá trị mới. Select s mũi tên s nhân 10 biến 7 thành 70, 9 thành 90, và cứ thế.
>
> Cuối mỗi chuỗi có chấm ToList, để chốt kết quả thành một List thật sự. Mình sẽ giải thích kỹ vì sao ở bài sau.
>
> Để dùng LINQ cần dòng using System chấm Linq; với project .NET mới, dòng này đã được thêm sẵn ngầm định.

**Hiệu ứng:** Where: các số đi qua một cái rây, 4 và 6 bị giữ lại. Select: mỗi số đi qua một cỗ máy "× 10" và ra số mới.

### Cảnh 5 · Bảng các lệnh hay dùng (04:00 – 05:50)

**Màn hình:**

| Lệnh | Làm gì | Ví dụ |
|---|---|---|
| Where | lọc | .Where(s => s >= 7) |
| Select | biến đổi từng phần tử | .Select(s => s * 10) |
| OrderBy / OrderByDescending | sắp xếp tăng / giảm | .OrderBy(p => p.Price) |
| ThenBy | sắp xếp phụ khi bằng nhau | .ThenBy(p => p.Name) |
| First / FirstOrDefault | phần tử đầu (thỏa điều kiện) | .First(s => s > 8) |
| Any | có phần tử nào thỏa không | .Any(s => s < 5) |
| Count, Sum, Average, Max, Min | thống kê | .Sum(o => o.Amount) |
| ToList() | chốt thành List | |

**Lời thoại:**

> Đây là các lệnh dùng nhiều nhất. OrderBy sắp xếp tăng dần theo giá trị mà lambda trả về, ví dụ theo giá. OrderByDescending sắp xếp giảm dần. ThenBy dùng sau OrderBy, để sắp xếp phụ khi hai phần tử bằng nhau ở tiêu chí chính.
>
> First lấy phần tử đầu tiên thỏa điều kiện. Any trả lời câu hỏi có hay không: có phần tử nào thỏa điều kiện không, trả về true hoặc false.
>
> Nhóm thống kê gồm Count đếm, Sum tính tổng, Average tính trung bình, Max và Min tìm lớn nhất, nhỏ nhất. Với danh sách đối tượng, bạn truyền lambda để nói tính trên thuộc tính nào, ví dụ tổng của o chấm Amount.

**Hiệu ứng:** Bảng hiện từng dòng; mỗi lệnh có biểu tượng nhỏ: rây (Where), máy biến đổi (Select), bậc thang (OrderBy), ngón tay chỉ (First), dấu hỏi (Any), máy tính (thống kê).

### Cảnh 6 · Đoán trước: nối chuỗi lệnh (05:50 – 06:40)

**Màn hình:**

```csharp
var nums = new List<int> { 5, 12, 7, 20, 33, 8 };
var kq = nums.Where(n => n % 2 == 0)
             .Select(n => n * 10)
             .OrderByDescending(n => n)
             .ToList();
Console.WriteLine(string.Join(", ", kq));
```

Đếm ngược 5 giây.

**Lời thoại:**

> Các lệnh LINQ nối tiếp được với nhau như một dây chuyền. Bạn thử đoán: lọc số chẵn, nhân 10, rồi sắp xếp giảm dần. Kết quả in ra là gì? [dừng 5 giây]

**Hiệu ứng:** Bốn dòng của chuỗi lệnh sáng lần lượt như các trạm trên dây chuyền.

### Cảnh 7 · Giải thích dây chuyền (06:40 – 08:10)

**Màn hình:** Kết quả: `200, 120, 80`. Sơ đồ dây chuyền:

```text
5 12 7 20 33 8
 → Where chan → 12 20 8
 → Select *10 → 120 200 80
 → OrderByDescending → 200 120 80
```

**Lời thoại:**

> Kết quả là 200, 120, 80. Mình đi qua từng trạm.
>
> Trạm Where giữ lại các số chẵn: 12, 20, 8. Trạm Select nhân mỗi số với 10: 120, 200, 80. Trạm OrderByDescending sắp xếp giảm dần: 200, 120, 80. Cuối cùng ToList chốt thành danh sách.
>
> Đọc chuỗi LINQ giống đọc một câu: lấy những số chẵn, nhân 10, sắp xếp giảm dần. Mỗi trạm làm đúng một việc, nên rất dễ hiểu và dễ sửa. Để ý cách xuống dòng trước mỗi dấu chấm: code dài vẫn dễ đọc.

**Hiệu ứng:** Các số chạy trên băng chuyền qua ba trạm, thay đổi đúng theo lời giảng.

### Cảnh 8 · Thử thay đổi: First và Any (08:10 – 09:20)

**Màn hình:**

```csharp
Console.WriteLine(nums.Any(n => n > 30));    // True
Console.WriteLine(nums.First(n => n > 10));  // 12
Console.WriteLine(nums.First(n => n > 100)); // ???
```

**Lời thoại:**

> Thử với Any và First. Có số nào lớn hơn 30 không? Có, số 33, nên Any trả về True. Số đầu tiên lớn hơn 10 là 12.
>
> Còn số đầu tiên lớn hơn 100 thì sao? Bạn đoán chuyện gì xảy ra? [dừng 3 giây] Chương trình crash với lỗi Sequence contains no matching element, nghĩa là không có phần tử nào khớp. Cách an toàn: kiểm tra bằng Any trước, hoặc dùng FirstOrDefault, lệnh này trả về giá trị mặc định, với int là 0, thay vì crash.

**Hiệu ứng:** Ngón tay chỉ dò dãy số; với "> 100" đi hết dãy không thấy, bóng đỏ lỗi bật ra. FirstOrDefault: trả về 0 nhẹ nhàng.

### Cảnh 9 · Ba lỗi hay gặp (09:20 – 10:30)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| Crash: Sequence contains no matching element | First không tìm thấy → Any trước hoặc FirstOrDefault |
| In ra chữ lạ như System.Linq... thay vì danh sách | In kết quả LINQ bằng string.Join hoặc ToList rồi duyệt |
| Danh sách gốc không bị sắp xếp | LINQ không sửa danh sách gốc; gán kết quả vào biến mới |

**Lời thoại:**

> Ba lỗi hay gặp. Thứ nhất, crash vì First không tìm thấy: dùng Any trước, hoặc FirstOrDefault. Thứ hai, in kết quả LINQ ra màn hình mà thấy một dòng chữ lạ bắt đầu bằng System chấm Linq: vì bạn in thẳng cả chuỗi lệnh. Hãy dùng string chấm Join, hoặc ToList rồi duyệt. Thứ ba, gọi OrderBy mà danh sách gốc vẫn không đổi thứ tự: LINQ không bao giờ sửa danh sách gốc, nó tạo kết quả mới. Hãy gán kết quả vào một biến.

**Hiệu ứng:** Mỗi thẻ lật ra khi giọng đọc tới; thẻ đang nói có viền vàng.

### Cảnh 10 · Làm mẫu trong Rider (10:30 – 13:40)

**Màn hình:** Mô phỏng Rider, 6 bước "Bước N/6":

1. Mở Program.cs, Ctrl + A, Delete.
2. Gõ `var scores = new List<int> { 7, 9, 4, 10, 6 };`, rồi `scores.` — Rider liệt kê Where, Select, OrderBy...
3. Cố ý in thẳng `Console.WriteLine(scores.Where(s => s >= 7));`: khung Run hiện chữ lạ `System.Linq...`. Sửa thành `string.Join(" ", scores.Where(s => s >= 7))`: `7 9 10`.
4. In `scores.Count(s => s >= 7)`, `scores.Average()`, `scores.Max()`.
5. Viết chuỗi `scores.OrderByDescending(s => s).Take(3)` rồi in: `10 9 7`.
6. Đặt con trỏ vào vòng foreach lọc cũ (viết sẵn), bấm Alt + Enter → "Convert into LINQ-expression": Rider tự chuyển vòng lặp thành Where.

**Lời thoại:**

> Bây giờ mình làm trong Rider.
>
> Bước một: mở Program chấm xi ét, Control cộng A rồi Delete.
>
> Bước hai: tạo danh sách scores gồm năm điểm. Gõ scores chấm, Rider liệt kê rất nhiều lệnh LINQ: Where, Select, OrderBy và còn nhiều nữa.
>
> Bước ba: mình cố ý in thẳng scores chấm Where s lớn hơn hoặc bằng 7. Khung Run hiện một dòng chữ lạ bắt đầu bằng System chấm Linq, không phải các con số. Sửa lại, bọc trong string chấm Join với dấu cách: 7, 9, 10.
>
> Bước bốn: in Count có điều kiện để đếm số điểm từ 7 trở lên, Average để tính trung bình, và Max để lấy điểm cao nhất.
>
> Bước năm: lấy ba điểm cao nhất: OrderByDescending s mũi tên s, rồi chấm Take 3. Take nghĩa là lấy, lấy đúng ba phần tử đầu. Kết quả: 10, 9, 7.
>
> Bước sáu: một mẹo hay. Mình viết lại vòng foreach lọc kiểu cũ, đặt con trỏ vào chữ foreach, bấm Alt cộng Enter. Rider gợi ý Convert into LINQ expression; chọn nó, Rider tự đổi cả vòng lặp thành một dòng Where. Bạn có thể dùng mẹo này để học cách viết LINQ từ code quen thuộc của mình.

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào danh sách gợi ý LINQ, dòng chữ lạ System.Linq trong khung Run, kết quả sau khi sửa, menu Alt + Enter "Convert into LINQ-expression" và vòng lặp biến thành một dòng. Phím tắt hiện thành biểu tượng phím.

### Cảnh 11 · Bài tập 14.4 (13:40 – 14:35)

**Màn hình:** Đề bài tập 14.4 "Lọc và biến đổi": với danh sách cho sẵn, dùng LINQ: lấy các số chẵn nhân 10; kiểm tra có số nào lớn hơn 30 không; tìm số đầu tiên lớn hơn 10.

```csharp
var nums = new List<int> { 5, 12, 7, 20, 33, 8 };
```

```text
120, 200, 80
Co so lon hon 30? True
So dau tien > 10: 12
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải của bài tập 14.4 trên dashboard".

**Lời thoại:**

> Giờ đến bài tập 14.4. Với danh sách sáu số cho sẵn, bạn dùng LINQ để làm ba việc: lấy các số chẵn nhân 10 và in cách nhau dấu phẩy; kiểm tra có số nào lớn hơn 30 không; và tìm số đầu tiên lớn hơn 10. Lưu ý dòng đầu giữ nguyên thứ tự xuất hiện, không sắp xếp.
>
> Video không giải bài này. Bạn tạm dừng và tự làm. Cần xem lời giải thì bấm nút Bài giải bên cạnh bài tập trên dashboard.

**Hiệu ứng:** Đề bài giữ yên. Cuối cảnh hiện "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết (14:35 – 15:20)

**Màn hình:** Thẻ tóm tắt:

- Where lọc · Select biến đổi · OrderBy / ThenBy sắp xếp
- First / FirstOrDefault · Any
- Count, Sum, Average, Max, Min
- Nối chuỗi như dây chuyền, ToList() để chốt
- LINQ không sửa danh sách gốc

Bên dưới: "Bài về nhà: 14.5 Sắp xếp sản phẩm · 14.6 Thống kê đơn hàng (nhiệm vụ bắt buộc) · 14.7 Sửa lỗi: First không tìm thấy · 14.10 Dự án thư viện · Lọc sách đang mượn".

**Lời thoại:**

> Tóm lại, Where lọc, Select biến đổi, OrderBy sắp xếp, First lấy phần tử đầu, Any hỏi có hay không, và nhóm Count, Sum, Average, Max, Min để thống kê. Các lệnh nối thành dây chuyền, và LINQ không sửa danh sách gốc. Bài về nhà gồm 14.5, 14.6, 14.7 và 14.10, trong đó 14.6 là nhiệm vụ bắt buộc. Hẹn gặp bạn ở bài sau: GroupBy và thực thi trễ.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| Sequence contains no matching element | Xi quần con tên nâu mát ching e li mần |
| Convert into LINQ expression | Con vớt in tu lin ích xprét sần |
| OrderByDescending | O đơ Bai Đi xen đinh |
| FirstOrDefault | Phơ xt O Đi phôn |
| System.Linq | Xít tầm chấm Lin |
| string.Join | x trinh chấm Doin |
| OrderBy | O đơ Bai |
| ThenBy | Đen Bai |
| Average | E vơ rịch |
| Select | Xi léc |
| Where | Que |
| First | Phơ xt |
| Any | E ni |
| Count | Cao |
| Sum | Xăm |
| Max | Mác |
| Min | Min |
| Take | Tếch |
| ToList | Tu Lít |
| Amount | Ơ mao |
| Price | Prai |
| Name | Nêm |
| LINQ | lin |
| Apply | Ơ plai |
| Func | Phăng |
| scores | x co |
| nums | nam |
| high1 | hai một |
| high2 | hai hai |
| x10 | ích mười |
| kq | kết quả |
| foreach | pho ít |
| using | diu ding |
| List | Lít |
| True | Tru |
| true | tru |
| false | phôn |
| Alt + Enter | An cộng En tơ |
| int | in |
| var | va |

## Thông tin dựng video

- The one message: "LINQ noi chuoi nhu day chuyen: Where loc, Select bien doi, OrderBy sap xep, Sum/Count thong ke."
- Thư mục: `kich-ban/Level 14 - Bai hoc 2 - LINQ loc bien doi sap xep thong ke`
