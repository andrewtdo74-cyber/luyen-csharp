# Kịch bản video – Level 10 · Bài học 1: List<T>

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 10 · List<T> (mã `t10a`) |
| Người xem | Đã biết mảng, foreach, phương thức |
| Mục tiêu sau video | Tạo List<T> và hiểu <T>; dùng Add, Insert, Remove, RemoveAt, Contains, Count, Sort; truy cập list[i]; biết khi nào dùng mảng, khi nào dùng List |
| Thời lượng ước tính | khoảng 15 phút |
| Bài tập cuối video | Bài tập 10.1 "Danh sách việc cần làm"; bài về nhà 10.2, 10.8 (dự án mốc 3) |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 10 · Bài 1", tiêu đề "List<T>". Mục tiêu:

- Danh sách tự co giãn
- Thêm, chèn, xóa phần tử
- Chọn mảng hay List

**Lời thoại:**

> Chào bạn, chào mừng đến Level 10. Mảng rất hữu ích, nhưng có một nhược điểm lớn: kích thước cố định. Tạo mảng bốn ngăn thì mãi mãi chỉ có bốn ngăn. Hôm nay bạn học List, một danh sách tự co giãn: thêm bao nhiêu cũng được, xóa lúc nào cũng được.

**Hiệu ứng:** Logo mờ vào; một dãy ngăn tự dài ra khi có phần tử mới, co lại khi có phần tử bị xóa.

### Cảnh 2 · Nhắc lại Level 7 (00:35 – 01:15)

**Màn hình:**

```csharp
int[] nums = new int[4];
nums[4] = 10;   // IndexOutOfRangeException
```

**Lời thoại:**

> Nhắc lại Level 7: mảng tạo bằng new int ngoặc vuông 4 có đúng bốn ngăn, chỉ số từ 0 tới 3. Muốn thêm phần tử thứ năm thì không được; truy cập ngăn số 4 là crash. Mảng chỉ phù hợp khi bạn biết trước số lượng và số lượng không đổi.

**Hiệu ứng:** Mảng 4 ngăn; một phần tử thứ 5 cố chen vào thì bị bật ra, nhãn đỏ "cố định".

### Cảnh 3 · Đặt vấn đề (01:15 – 02:00)

**Màn hình:** Danh sách việc cần làm trên tờ giấy: thêm việc mới ở cuối, gạch bỏ một việc ở giữa, chen một việc gấp lên đầu.

**Lời thoại:**

> Hãy nghĩ tới danh sách việc cần làm trong ngày. Bạn thêm việc mới bất cứ lúc nào, gạch bỏ việc đã xong, chen một việc gấp lên đầu. Số lượng việc thay đổi liên tục. Dùng mảng cho trường hợp này thì phải tự tạo mảng mới mỗi lần thêm bớt, rất phiền. List sinh ra cho đúng tình huống này.

**Hiệu ứng:** Tờ danh sách thay đổi liên tục: dòng mới hiện ở cuối, một dòng giữa bị gạch, một dòng chen lên đầu.

### Cảnh 4 · Tạo List và ý nghĩa của <T> (02:00 – 03:40)

**Màn hình:**

```csharp
var names = new List<string> { "An", "Binh" };
List<int> diem = new List<int>();
Console.WriteLine(names.Count);   // 2
Console.WriteLine(names[0]);      // An
```

**Lời thoại:**

> Tạo một List bằng new List, rồi trong cặp dấu nhỏ hơn lớn hơn là kiểu của phần tử. List string là danh sách các chuỗi. List int là danh sách các số nguyên. Chữ T trong tên bài List T là viết tắt của type, nghĩa là kiểu: bạn điền kiểu mình muốn vào chỗ T.
>
> Bạn có thể cho sẵn vài phần tử trong ngoặc nhọn, hoặc để trống với ngoặc tròn rỗng.
>
> Giống mảng, List truy cập phần tử bằng chỉ số trong ngoặc vuông, bắt đầu từ 0. Nhưng có một khác biệt nhỏ dễ nhầm: số phần tử của List là chấm Count, không phải chấm Length như mảng.

**Hiệu ứng:** Chữ "<string>" và "<int>" tô vàng có nhãn "kiểu phần tử"; names[0] chỉ vào ô "An"; nhãn "Count (không phải Length)".

### Cảnh 5 · Đoán trước (03:40 – 04:30)

**Màn hình:**

```csharp
var names = new List<string> { "An", "Binh" };
names.Add("Chi");
names.Insert(0, "Dung");
names.Remove("Binh");
names.RemoveAt(0);
Console.WriteLine(string.Join(", ", names));
```

Đếm ngược 5 giây.

**Lời thoại:**

> Có bốn phương thức mới trong đoạn code này. Đoán theo tên của chúng: Add, Insert, Remove, RemoveAt. Cuối cùng danh sách còn những tên nào? [dừng 5 giây]

**Hiệu ứng:** Bốn tên phương thức nhấp nháy lần lượt.

### Cảnh 6 · Giải thích từng thao tác (04:30 – 06:30)

**Màn hình:** Kết quả: `An, Chi`. Bảng theo dõi:

| Sau lệnh | names |
|---|---|
| tạo | An, Binh |
| Add("Chi") | An, Binh, Chi |
| Insert(0, "Dung") | Dung, An, Binh, Chi |
| Remove("Binh") | Dung, An, Chi |
| RemoveAt(0) | An, Chi |

**Lời thoại:**

> Kết quả còn lại An và Chi. Mình theo dõi từng lệnh.
>
> Ban đầu danh sách có An và Bình. Add thêm Chi vào cuối, thành ba tên.
>
> Insert 0 phẩy Dũng chèn Dũng vào vị trí 0, tức đầu danh sách. Các phần tử còn lại tự lùi về sau một chỗ.
>
> Remove Bình xóa theo giá trị: tìm phần tử bằng "Bình" và xóa nó. Nếu có nhiều phần tử trùng, chỉ phần tử đầu tiên bị xóa.
>
> RemoveAt 0 xóa theo vị trí: xóa phần tử ở chỉ số 0, chính là Dũng. Các phần tử phía sau tự dồn lên.
>
> Để ý: sau mỗi lệnh thêm hoặc xóa, chỉ số của các phần tử có thể thay đổi. An lúc đầu ở vị trí 0, sau Insert thì ở vị trí 1, rồi lại về 0.

**Hiệu ứng:** Danh sách là một dãy ô; mỗi lệnh làm ô mới trượt vào (Add ở cuối, Insert ở đầu đẩy các ô khác lùi) hoặc ô bị rút ra (Remove, RemoveAt) và các ô sau dồn lên. Nhãn chỉ số dưới ô cập nhật theo.

### Cảnh 7 · Contains, Sort và duyệt List (06:30 – 08:00)

**Màn hình:**

```csharp
bool has = names.Contains("An");   // True
names.Sort();
foreach (var n in names) Console.WriteLine(n);
for (int i = 0; i < names.Count; i++)
    Console.WriteLine($"{i + 1}. {names[i]}");
```

**Lời thoại:**

> Contains kiểm tra danh sách có chứa một giá trị không, trả về true hoặc false. Sort sắp xếp danh sách: số thì tăng dần, chữ thì theo bảng chữ cái.
>
> Duyệt List giống hệt duyệt mảng. Dùng foreach khi chỉ cần đọc từng phần tử. Dùng for với chỉ số từ 0 tới nhỏ hơn Count khi cần vị trí, ví dụ để in danh sách có đánh số. Để ý mẹo i cộng 1: chỉ số bắt đầu từ 0, nhưng người đọc quen đánh số từ 1.

**Hiệu ứng:** Contains: kính lúp quét danh sách, dừng ở "An", hiện True. Sort: các ô trượt về đúng thứ tự. Danh sách đánh số 1., 2. hiện ra.

### Cảnh 8 · Thử thay đổi: mảng hay List (08:00 – 09:10)

**Màn hình:**

| Tình huống | Chọn |
|---|---|
| 12 tháng trong năm | Mảng |
| Danh sách việc cần làm | List |
| Điểm 4 môn cố định | Mảng |
| Sách trong thư viện (thêm, bớt) | List |

**Lời thoại:**

> Vậy khi nào dùng mảng, khi nào dùng List? Quy tắc đơn giản: biết trước số lượng và không đổi thì dùng mảng; cần thêm bớt thường xuyên thì dùng List.
>
> Bạn thử chọn cho tình huống thứ tư trên màn hình: danh sách sách trong thư viện, có thể nhập thêm sách mới hoặc thanh lý sách cũ. [dừng 3 giây] Là List, vì số lượng thay đổi. Đây cũng chính là cách bạn sẽ làm trong mốc 3 của dự án thư viện ở bài về nhà 10.8.

**Hiệu ứng:** Bảng hiện từng dòng; ô "Chọn" của dòng 4 để trống, sau 3 giây điền "List".

### Cảnh 9 · Ba lỗi hay gặp (09:10 – 10:20)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| Gạch đỏ names.Length | List dùng Count |
| Crash ArgumentOutOfRangeException | Chỉ số ≥ Count hoặc âm |
| Crash khi xóa phần tử trong foreach | Không sửa List khi đang duyệt bằng foreach |

**Lời thoại:**

> Ba lỗi hay gặp. Thứ nhất, viết names chấm Length và Rider gạch đỏ: List dùng Count. Thứ hai, chương trình crash với ArgumentOutOfRangeException: chỉ số lớn hơn hoặc bằng Count, hoặc âm. Thứ ba, chương trình crash khi bạn xóa phần tử bên trong vòng foreach đang duyệt chính danh sách đó. foreach không cho phép danh sách thay đổi trong lúc duyệt. Nếu cần xóa, hãy dùng vòng for chạy ngược từ cuối về đầu, hoặc gom các phần tử cần xóa lại rồi xóa sau.

**Hiệu ứng:** Mỗi thẻ lật ra; ở thẻ 3, một ô bị rút ra khỏi danh sách trong khi mũi tên foreach đang chạy, cả danh sách rung đỏ.

### Cảnh 10 · Làm mẫu trong Rider (10:20 – 13:20)

**Màn hình:** Mô phỏng Rider, 6 bước "Bước N/6":

1. Mở Program.cs, Ctrl + A, Delete.
2. Gõ `var gioHang = new List<string>();` và ba lệnh `gioHang.Add(...)`: "Sua", "Banh mi", "Trung".
3. Cố ý gõ `gioHang.Length`: gạch đỏ. Gõ `gioHang.` để xem danh sách gợi ý, chọn Count.
4. Gõ `gioHang.Insert(0, "Ca phe");` và `gioHang.Remove("Banh mi");`.
5. In có đánh số bằng `for (int i = 0; i < gioHang.Count; i++)`. Chạy: `1. Ca phe`, `2. Sua`, `3. Trung`.
6. Đặt breakpoint sau lệnh Remove, chạy Debug, rê chuột lên biến gioHang: Rider hiện nội dung danh sách và Count = 3.

**Lời thoại:**

> Bây giờ mình làm trong Rider.
>
> Bước một: mở Program chấm xi ét, Control cộng A rồi Delete.
>
> Bước hai: tạo một giỏ hàng là List string rỗng. Thêm ba món bằng Add: sữa, bánh mì, trứng.
>
> Bước ba: mình cố ý gõ gioHang chấm Length. Rider gạch đỏ, vì List không có Length. Xóa đi, gõ gioHang chấm, danh sách gợi ý hiện ra; bạn sẽ thấy Count trong đó.
>
> Bước bốn: chèn cà phê lên đầu bằng Insert 0, và xóa bánh mì bằng Remove.
>
> Bước năm: in giỏ hàng có đánh số bằng vòng for, i từ 0 tới nhỏ hơn Count, in i cộng 1, dấu chấm, và tên món. Chạy: cà phê, sữa, trứng.
>
> Bước sáu: một mẹo kiểm tra List nhanh. Đặt breakpoint ở dòng ngay sau lệnh Remove, chạy Debug. Khi chương trình dừng, rê chuột lên tên biến gioHang: Rider hiện cả danh sách bên trong, kèm Count bằng 3. Bạn có thể bấm mũi tên nhỏ để xem từng phần tử.

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào đường gạch đỏ dưới Length, danh sách gợi ý có Count, khung Run, cửa sổ nhỏ hiện nội dung List khi rê chuột. Phím tắt hiện thành biểu tượng phím.

### Cảnh 11 · Bài tập 10.1 (13:20 – 14:10)

**Màn hình:** Đề bài tập 10.1 "Danh sách việc cần làm": tạo `List<string>` việc cần làm, thêm 3 việc, xóa việc thứ 2, chèn một việc vào đầu danh sách, rồi in đánh số. Dòng có sẵn:

```csharp
var todos = new List<string>();
```

```text
1. Uong ca phe
2. Hoc C#
3. Tap the duc
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải của bài tập 10.1 trên dashboard".

**Lời thoại:**

> Giờ đến bài tập 10.1. Dashboard có sẵn một List rỗng tên todos. Bạn thêm ba việc, xóa việc thứ hai, chèn một việc mới lên đầu, rồi in danh sách có đánh số sao cho ra đúng ba dòng như mẫu trên màn hình.
>
> Video không giải bài này. Bạn tạm dừng và tự làm. Cần xem lời giải thì bấm nút Bài giải bên cạnh bài tập trên dashboard.

**Hiệu ứng:** Đề bài giữ yên. Cuối cảnh hiện "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết (14:10 – 14:50)

**Màn hình:** Thẻ tóm tắt:

- new List<T>() — T là kiểu phần tử
- Add · Insert · Remove · RemoveAt · Contains · Sort
- list[i] từ 0 · Count (không phải Length)
- Số lượng cố định → mảng · thêm bớt → List

Bên dưới: "Bài về nhà: 10.2 Lọc điểm cao · 10.8 Dự án thư viện · Mốc 3".

**Lời thoại:**

> Tóm lại, List là danh sách tự co giãn, T là kiểu phần tử. Add thêm vào cuối, Insert chèn vào vị trí, Remove xóa theo giá trị, RemoveAt xóa theo vị trí. Số phần tử là Count. Dùng mảng khi số lượng cố định, dùng List khi cần thêm bớt. Sau bài tập 10.1, bạn làm bài về nhà 10.2 và 10.8, mốc 3 của dự án thư viện. Hẹn gặp bạn ở bài sau: Dictionary, HashSet, Queue và Stack.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| ArgumentOutOfRangeException | A guy mần ao ốp rên ích xép sần |
| IndexOutOfRangeException | In đéc ao ốp rên ích xép sần |
| List<T> | Lít Ti |
| List | Lít |
| RemoveAt | Ri mu Át |
| Remove | Ri mu |
| Insert | In xớt |
| Contains | Con tên |
| Add | Át |
| Sort | Xo |
| Count | Cao |
| Length | Leng |
| string.Join | x trinh chấm Doin |
| foreach | pho ít |
| type | tai |
| names | nêm |
| gioHang | giỏ hàng |
| todos | tu đu |
| True | Tru |
| true | tru |
| false | phôn |
| string | x trinh |
| int | in |
| var | va |

## Thông tin dựng video

- The one message: "List tu co gian: Add, Insert, Remove; so phan tu la Count."
- Thư mục: `kich-ban/Level 10 - Bai hoc 1 - List T`
