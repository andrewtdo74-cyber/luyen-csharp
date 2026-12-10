# Kịch bản video – Level 14 · Bài học 3: GroupBy và thực thi trễ

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 14 · GroupBy và thực thi trễ (mã `t14c`) |
| Người xem | Đã biết lambda, Where, Select, OrderBy, Count, Sum, ToList |
| Mục tiêu sau video | Gom nhóm bằng GroupBy, dùng g.Key, g.Count(), g.Sum(); hiểu LINQ là "công thức" chỉ chạy khi cần kết quả (thực thi trễ); dùng ToList() để chụp kết quả |
| Thời lượng ước tính | khoảng 14 phút |
| Bài tập cuối video | Bài tập 14.8 "Nhóm theo danh mục" (bài về nhà); bài về nhà 14.9 |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 14 · Bài 3", tiêu đề "GroupBy và thực thi trễ". Mục tiêu:

- Gom dữ liệu thành từng nhóm
- Thống kê trên từng nhóm
- Hiểu khi nào LINQ thật sự chạy

**Lời thoại:**

> Chào bạn, đây là bài cuối của Level 14. Ở bài trước, bạn đã lọc, biến đổi, sắp xếp và thống kê trên cả danh sách. Hôm nay bạn học cách chia danh sách thành từng nhóm để thống kê riêng cho mỗi nhóm, và một bí mật quan trọng của LINQ: nó không chạy ngay khi bạn viết.

**Hiệu ứng:** Logo mờ vào; các thẻ màu khác nhau bay vào những chiếc giỏ có nhãn màu tương ứng.

### Cảnh 2 · Nhắc lại bài trước (00:35 – 01:15)

**Màn hình:**

```csharp
decimal tong = products.Where(p => p.Category == "Phu kien")
                       .Sum(p => p.Price);
```

**Lời thoại:**

> Nhắc lại: muốn tổng giá các sản phẩm phụ kiện, bạn lọc bằng Where rồi tính Sum. Rất gọn. Nhưng đó mới là một danh mục.

**Hiệu ứng:** Chuỗi LINQ chạy như dây chuyền: rây Where rồi máy tính Sum.

### Cảnh 3 · Đặt vấn đề (01:15 – 02:00)

**Màn hình:** Bảng sản phẩm: Ban phim (Phu kien), Tai nghe (Phu kien), Man hinh (Thiet bi), Chuot (Phu kien). Câu hỏi: "Mỗi danh mục có mấy sản phẩm, tổng bao nhiêu?"

**Lời thoại:**

> Nếu cửa hàng có mười danh mục và bạn muốn thống kê cho từng danh mục, bạn phải viết mười dòng Where, mỗi dòng một tên danh mục. Thêm danh mục mới là phải thêm code. Mình muốn máy tự nhận ra có những danh mục nào, tự chia sản phẩm vào từng nhóm, rồi thống kê từng nhóm.

**Hiệu ứng:** Mười dòng Where xếp chồng, mỗi dòng một tên danh mục, tô đỏ "lặp lại".

### Cảnh 4 · GroupBy (02:00 – 03:50)

**Màn hình:**

```csharp
var words = new List<string> { "an", "anh", "binh", "bao", "chi" };
var groups = words.GroupBy(w => w[0]).OrderBy(g => g.Key);
foreach (var g in groups)
    Console.WriteLine($"{g.Key}: {g.Count()} tu - {string.Join(", ", g)}");
```

**Lời thoại:**

> GroupBy nhận một lambda trả về khóa nhóm cho mỗi phần tử. Ở đây, khóa là w ngoặc vuông 0, chữ cái đầu tiên của mỗi từ. Máy tự gom những từ có cùng chữ cái đầu vào chung một nhóm.
>
> Kết quả là một danh sách các nhóm. Mỗi nhóm g có g chấm Key là khóa của nhóm, và bản thân g là một danh sách các phần tử trong nhóm, nên bạn dùng được g chấm Count, g chấm Sum, hay string chấm Join trên g.
>
> Mình thêm OrderBy g chấm Key để các nhóm được sắp theo khóa từ A đến Z.

**Hiệu ứng:** Năm từ bay vào ba giỏ có nhãn "a", "b", "c". Mỗi giỏ có thẻ "Key" ở trên và số lượng ở dưới.

### Cảnh 5 · Đoán trước (03:50 – 04:30)

**Màn hình:** Cùng code cảnh 4, khung kết quả trống, đếm ngược 5 giây.

**Lời thoại:**

> Bạn thử đoán: chương trình in ra mấy dòng, và mỗi dòng là gì? [dừng 5 giây]

**Hiệu ứng:** Ba giỏ nhấp nháy.

### Cảnh 6 · Giải thích và nhóm theo thuộc tính (04:30 – 06:20)

**Màn hình:** Kết quả:

```text
a: 2 tu - an, anh
b: 2 tu - binh, bao
c: 1 tu - chi
```

Sau đó:

```csharp
var theoDanhMuc = products.GroupBy(p => p.Category);
foreach (var g in theoDanhMuc)
    Console.WriteLine($"{g.Key}: {g.Count()} san pham, tong {g.Sum(p => p.Price):N0}");
```

**Lời thoại:**

> Có ba dòng, một dòng cho mỗi chữ cái đầu: a có hai từ, b có hai từ, c có một từ. Thứ tự các từ trong mỗi nhóm giữ nguyên như danh sách gốc.
>
> Với danh sách đối tượng, khóa thường là một thuộc tính. GroupBy p mũi tên p chấm Category chia sản phẩm theo danh mục. Trong mỗi nhóm, g chấm Key là tên danh mục, g chấm Count là số sản phẩm, và g chấm Sum với lambda p chấm Price là tổng giá. Thêm danh mục mới vào dữ liệu, code không cần sửa gì: máy tự tạo thêm nhóm.

**Hiệu ứng:** Kết quả hiện từng dòng. Sau đó các thẻ sản phẩm bay vào giỏ "Phu kien" và "Thiet bi", mỗi giỏ hiện số lượng và tổng tiền.

### Cảnh 7 · Thực thi trễ (06:20 – 08:10)

**Màn hình:**

```csharp
var list = new List<int> { 1, 2, 3 };
var q = list.Where(x => x > 1);   // chua chay
list.Add(4);
Console.WriteLine(q.Count());     // bay gio moi chay
```

**Lời thoại:**

> Giờ đến bí mật quan trọng. Các lệnh Where, Select, OrderBy, GroupBy không chạy ngay khi bạn viết. Chúng chỉ tạo ra một công thức, giống như viết sẵn một công thức nấu ăn mà chưa bật bếp.
>
> Công thức chỉ thật sự được nấu khi bạn cần kết quả: khi duyệt bằng foreach, khi gọi Count, Sum, First, hoặc ToList. Cơ chế này gọi là thực thi trễ.
>
> Trong ví dụ, dòng thứ hai chỉ ghi công thức "lấy các số lớn hơn 1". Dòng thứ ba thêm số 4 vào danh sách gốc. Bạn đoán q chấm Count in ra mấy? [dừng 3 giây] In ra 3, không phải 2. Vì đến lúc gọi Count, công thức mới chạy trên danh sách lúc đó đã là 1, 2, 3, 4.

**Hiệu ứng:** Dòng `var q = ...` tạo ra một tờ công thức (chưa có kết quả). list.Add(4) thêm số 4 vào danh sách. q.Count() bật bếp: công thức chạy trên danh sách 4 phần tử, ra 3.

### Cảnh 8 · Thử thay đổi: chụp kết quả bằng ToList (08:10 – 09:10)

**Màn hình:**

```csharp
var list = new List<int> { 1, 2, 3 };
var q = list.Where(x => x > 1).ToList();   // chay ngay, chup ket qua
list.Add(4);
Console.WriteLine(q.Count);
```

**Lời thoại:**

> Thử thêm ToList ngay sau Where. Bạn đoán kết quả thay đổi thế nào? [dừng 3 giây] Lần này in ra 2. ToList buộc công thức chạy ngay lập tức và chụp kết quả thành một danh sách mới. Thay đổi danh sách gốc sau đó không ảnh hưởng tới bản chụp này.
>
> Quy tắc thực tế: nếu bạn cần kết quả cố định tại một thời điểm, hoặc sẽ dùng kết quả nhiều lần, hãy gọi ToList.

**Hiệu ứng:** ToList chụp ảnh nhanh kết quả {2, 3}; số 4 thêm vào danh sách gốc nhưng ảnh chụp không đổi.

### Cảnh 9 · Ba lỗi hay gặp (09:10 – 10:10)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| Kết quả LINQ "tự thay đổi" | Thực thi trễ: gọi ToList() để chụp |
| Gạch đỏ g.Count | Trong nhóm, Count là phương thức: g.Count() |
| Thứ tự nhóm lộn xộn | Thêm OrderBy(g => g.Key) |

**Lời thoại:**

> Ba lỗi hay gặp. Thứ nhất, kết quả LINQ như tự thay đổi sau khi bạn sửa danh sách gốc: đó là thực thi trễ, hãy gọi ToList để chụp. Thứ hai, viết g chấm Count không có ngoặc và bị gạch đỏ: với nhóm, Count là phương thức, cần cặp ngoặc. Khác với List có property Count không ngoặc. Thứ ba, các nhóm in ra không theo thứ tự mong muốn: thêm OrderBy theo Key.

**Hiệu ứng:** Mỗi thẻ lật ra khi giọng đọc tới; thẻ đang nói có viền vàng.

### Cảnh 10 · Làm mẫu trong Rider (10:10 – 13:10)

**Màn hình:** Mô phỏng Rider, 6 bước "Bước N/6":

1. Mở Program.cs, Ctrl + A, Delete.
2. Gõ `var words = new List<string> { "an", "anh", "binh", "bao", "chi" };` và `var groups = words.GroupBy(w => w[0]);`.
3. Duyệt `foreach (var g in groups)`, cố ý gõ `g.Count` không ngoặc: gạch đỏ. Thêm `()`. In Key, Count và string.Join. Chạy.
4. Thêm `.OrderBy(g => g.Key)` và đổi thứ tự danh sách gốc để thấy nhóm vẫn sắp đúng.
5. Gõ ví dụ thực thi trễ: `var q = list.Where(x => x > 1); list.Add(4);` in `q.Count()`: 3.
6. Đặt breakpoint ở dòng `var q`, Debug, rê chuột lên q: Rider hiện "Results View" và cảnh báo việc mở sẽ chạy truy vấn; thêm `.ToList()`, chạy lại: 2.

**Lời thoại:**

> Bây giờ mình làm trong Rider.
>
> Bước một: mở Program chấm xi ét, Control cộng A rồi Delete.
>
> Bước hai: tạo danh sách năm từ, rồi groups bằng words chấm GroupBy, khóa là w ngoặc vuông 0.
>
> Bước ba: duyệt foreach từng nhóm g. Mình cố ý gõ g chấm Count không có ngoặc: Rider gạch đỏ. Thêm cặp ngoặc. In khóa, số từ, và các từ nối bằng dấu phẩy. Chạy: ba dòng.
>
> Bước bốn: thêm chấm OrderBy g chấm Key sau GroupBy. Mình thử đảo thứ tự danh sách gốc, đưa "chi" lên đầu, chạy lại: các nhóm vẫn được sắp a, b, c.
>
> Bước năm: gõ ví dụ thực thi trễ: q là Where x lớn hơn 1, sau đó thêm số 4 vào list, rồi in q chấm Count. Chạy: 3.
>
> Bước sáu: đặt breakpoint ở dòng tạo q, chạy Debug và rê chuột lên q. Rider hiện mục Results View, kèm lưu ý rằng mở nó ra sẽ thực thi truy vấn: một bằng chứng rằng q chỉ là công thức, chưa có kết quả. Thêm ToList vào cuối dòng tạo q, chạy lại: 2.

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào đường gạch đỏ dưới g.Count, kết quả các nhóm, cửa sổ Debug với "Results View", hai kết quả 3 và 2 đặt cạnh nhau. Phím tắt hiện thành biểu tượng phím.

### Cảnh 11 · Bài tập 14.8 (13:10 – 14:00)

**Màn hình:** Đề bài tập 14.8 "Nhóm theo danh mục" (bài về nhà): gom sản phẩm theo danh mục (sắp xếp tên danh mục A→Z). Mỗi danh mục in số sản phẩm và tổng giá. Danh sách sản phẩm và class Product có sẵn trên dashboard.

```text
Phu kien: 3 san pham, tong 950,000
Thiet bi: 1 san pham, tong 3,200,000
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải trên dashboard (bài về nhà: xem lời giải sẽ tính 0 điểm)".

**Lời thoại:**

> Bài học này không có bài tập hướng dẫn riêng, nên mình giới thiệu bài 14.8 trong phần Bài về nhà. Với danh sách sản phẩm cho sẵn, bạn gom theo danh mục, sắp tên danh mục từ A đến Z, và in số sản phẩm cùng tổng giá của từng danh mục, đúng như mẫu.
>
> Video không giải bài này. Bạn tạm dừng và tự làm. Vì đây là bài về nhà, mở nút Bài giải sẽ tính 0 điểm, nên hãy cố tự làm trước.

**Hiệu ứng:** Đề bài giữ yên. Cuối cảnh hiện "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết Level 14 (14:00 – 14:40)

**Màn hình:** Thẻ tóm tắt:

- GroupBy(khoa) → các nhóm; mỗi nhóm có Key, Count(), Sum()...
- OrderBy(g => g.Key) để sắp nhóm
- LINQ là công thức, chỉ chạy khi cần kết quả (thực thi trễ)
- ToList() chạy ngay và chụp kết quả

Bên dưới: "Bài về nhà: 14.8 Nhóm theo danh mục · 14.9 Đọc code: thực thi trễ".

**Lời thoại:**

> Tóm lại, GroupBy chia danh sách thành các nhóm theo khóa; mỗi nhóm có Key và dùng được Count, Sum như một danh sách. LINQ chỉ là công thức, chỉ chạy khi bạn cần kết quả, và ToList giúp chạy ngay và chụp kết quả lại. Bạn làm bài về nhà 14.8 và 14.9. Chúc mừng bạn đã hoàn thành Level 14. Hẹn gặp bạn ở Level 15: enum và struct.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| Results View | Ri dân Viu |
| string.Join | x trinh chấm Doin |
| theoDanhMuc | theo danh mục |
| GroupBy | Grúp Bai |
| OrderBy | O đơ Bai |
| Category | Ca tơ go ri |
| Product | Pro đắc |
| Price | Prai |
| Where | Que |
| Select | Xi léc |
| Count | Cao |
| Sum | Xăm |
| First | Phơ xt |
| ToList | Tu Lít |
| Key | Ki |
| words | uơn |
| groups | grúp |
| products | pro đắc |
| tong | tổng |
| list | lít |
| LINQ | lin |
| Debug | Đi bấc |
| breakpoint | brếch poi |
| foreach | pho ít |
| N0 | en không |
| List | Lít |
| string | x trinh |
| decimal | đê xi mồ |
| var | va |

## Thông tin dựng video

- The one message: "GroupBy chia nhom theo khoa; LINQ la cong thuc chi chay khi can ket qua, ToList de chup lai."
- Thư mục: `kich-ban/Level 14 - Bai hoc 3 - GroupBy va thuc thi tre`
