# Kịch bản video – Level 16 · Bài học 3: Dự án tổng hợp: quản lý thư viện

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 16 · Dự án tổng hợp: quản lý thư viện (mã `t16c`) |
| Người xem | Đã học xong Level 0–16 và làm các mốc 1–4 của dự án thư viện |
| Mục tiêu sau video | Biết bản đồ kiến thức dùng trong dự án; biết cách làm một chương trình lớn: khung menu trước, từng chức năng một, thử trường hợp xấu, lưu file sau cùng; biết tự kiểm tra bằng 3 tình huống |
| Thời lượng ước tính | khoảng 15 phút |
| Bài tập cuối video | Bài tập 16.6 "Dự án thư viện · Mốc 5" (nhiệm vụ bắt buộc) và 16.7 "Bài cuối: thêm chức năng trả sách" |

Lưu ý dựng: phần làm mẫu dùng một chương trình nhỏ khác (danh sách việc cần làm) để minh họa cách làm, không làm sẵn bài thư viện.

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 16 · Bài 3", tiêu đề "Dự án tổng hợp: quản lý thư viện". Mục tiêu:

- Nhìn lại mọi thứ đã học
- Cách xây một chương trình lớn
- Cách tự kiểm tra chương trình

**Lời thoại:**

> Chào bạn, đây là bài học cuối cùng của khóa Luyện C Sharp. Hôm nay mình không học cú pháp mới. Thay vào đó, bạn sẽ ghép mọi thứ đã học thành một chương trình hoàn chỉnh: phần mềm quản lý thư viện, có menu, có dữ liệu, và lưu được ra file. Quan trọng hơn, bạn sẽ học cách làm một chương trình lớn mà không bị rối.

**Hiệu ứng:** Logo mờ vào; các mảnh ghép mang tên các level bay vào ghép thành hình cuốn sách.

### Cảnh 2 · Nhìn lại hành trình dự án (00:35 – 01:25)

**Màn hình:** Dòng thời gian các mốc dự án:

- Mốc 1 (Level 2): in phiếu sách
- Mốc 2 (Level 6): menu nhận lệnh
- Mốc 3 (Level 10): quản lý nhiều tên sách
- Mốc 4 (Level 13): lưu thư viện vào file
- Mốc 5 (Level 16): chương trình hoàn chỉnh

**Lời thoại:**

> Nhìn lại một chút. Dự án thư viện đã đi cùng bạn suốt khóa học. Ở Level 2, bạn in một phiếu sách. Ở Level 6, bạn làm menu lặp nhận lệnh. Ở Level 10, bạn quản lý nhiều tên sách bằng List và tách thành hàm. Ở Level 13, bạn lưu thư viện vào file. Hôm nay là mốc 5: ghép tất cả thành một chương trình hoàn chỉnh.

**Hiệu ứng:** Dòng thời gian hiện từng mốc, mỗi mốc có dấu tích; mốc 5 nhấp nháy vàng.

### Cảnh 3 · Đặt vấn đề (01:25 – 02:10)

**Màn hình:** Một màn hình code dài 150 dòng gõ một mạch, chạy lên báo 12 lỗi đỏ cùng lúc.

**Lời thoại:**

> Một chương trình hoàn chỉnh có thể dài hàng trăm dòng. Sai lầm phổ biến nhất của người mới là cố viết hết một mạch từ đầu tới cuối, rồi mới bấm chạy. Kết quả là hàng chục lỗi cùng lúc, không biết bắt đầu sửa từ đâu, và dễ nản. Lập trình viên có kinh nghiệm không làm như vậy.

**Hiệu ứng:** Khối code dài sụp xuống với nhiều dấu X đỏ.

### Cảnh 4 · Bản đồ kiến thức (02:10 – 03:50)

**Màn hình:**

| Phần | Kiến thức | Level |
|---|---|---|
| Menu lặp đến khi thoát | while, switch | 5–6 |
| Nhập liệu an toàn | ReadLine, kiểm tra rỗng | 4, 13 |
| Danh sách sách | List<Book> | 10 |
| Class Book | property, constructor, ToString | 11 |
| Tìm, lọc, sắp xếp | LINQ | 14 |
| Lưu và nạp | File, kiểm tra tồn tại | 13 |
| Chia nhỏ | hàm LoadBooks, SaveBooks, ShowBooks | 9 |

**Lời thoại:**

> Trước khi viết, hãy nhìn bản đồ: mỗi phần của chương trình dùng kiến thức từ level nào. Menu lặp tới khi thoát dùng while và switch. Nhập liệu an toàn dùng ReadLine và kiểm tra chuỗi rỗng. Danh sách sách là một List các đối tượng Book. Class Book có property, constructor và ToString. Tìm, lọc, sắp xếp dùng LINQ. Lưu và nạp dùng File. Và toàn bộ được chia nhỏ thành các hàm có tên rõ ràng.
>
> Bạn thấy không, chẳng có gì mới. Mọi mảnh ghép bạn đều đã có. Việc còn lại là lắp chúng theo đúng thứ tự.

**Hiệu ứng:** Bảng hiện từng dòng; mỗi dòng có biểu tượng mảnh ghép, rơi vào vị trí trên hình cuốn sách.

### Cảnh 5 · Đoán trước: bắt đầu từ đâu? (03:50 – 04:30)

**Màn hình:** Bốn lựa chọn:

- A. Viết class Book thật đầy đủ trước
- B. Viết phần lưu file trước
- C. Viết khung menu chạy được trước
- D. Viết tất cả rồi chạy một lần

Đếm ngược 5 giây.

**Lời thoại:**

> Bạn thử đoán: theo bạn, nên bắt đầu viết từ phần nào? [dừng 5 giây]

**Hiệu ứng:** Bốn thẻ lựa chọn hiện, chưa đánh dấu.

### Cảnh 6 · Bốn bước làm một chương trình lớn (04:30 – 06:30)

**Màn hình:** Bốn bước đánh số:

1. Viết khung menu trước, mỗi lựa chọn chỉ in "chua lam". Chạy được rồi mới làm tiếp.
2. Làm từng chức năng một, chạy thử ngay sau mỗi chức năng.
3. Thử cả trường hợp xấu: lựa chọn ngoài menu, tên không có, sách đã được mượn.
4. Cuối cùng mới thêm lưu file; kiểm tra bằng cách thoát rồi chạy lại.

**Lời thoại:**

> Câu trả lời là C: viết khung menu chạy được trước. Đây là bước một trong bốn bước.
>
> Bước một: viết khung menu. Vòng lặp while true, in menu, đọc lựa chọn, và switch. Mỗi lựa chọn tạm thời chỉ in "chưa làm". Chạy thử: menu hiện ra, chọn 0 thì thoát. Bạn đã có một chương trình chạy được, dù chưa làm gì.
>
> Bước hai: làm từng chức năng một. Thay "chưa làm" của lựa chọn 1 bằng code thật, chạy thử ngay. Đúng rồi mới sang lựa chọn 2. Mỗi lần chỉ thay đổi một chút, nên nếu có lỗi, bạn biết ngay nó nằm ở đâu.
>
> Bước ba: thử những trường hợp xấu: chọn số không có trong menu, tìm tên sách không tồn tại, mượn một cuốn đang được mượn.
>
> Bước bốn: khi mọi chức năng đã chạy đúng, mới thêm phần lưu và nạp file. Kiểm tra bằng cách thoát chương trình, chạy lại, xem dữ liệu còn không.

**Hiệu ứng:** Bốn bước hiện như bốn bậc thang; mỗi bậc có biểu tượng: khung nhà (1), viên gạch từng viên (2), kính lúp tìm lỗi (3), ổ cứng (4). Thẻ C ở cảnh 5 được tích.

### Cảnh 7 · Chia nhỏ thành hàm và class (06:30 – 08:00)

**Màn hình:**

```csharp
var books = LoadBooks(FilePath);
while (true)
{
    // menu ...
}

static List<Book> LoadBooks(string path) { /* ... */ }
static void SaveBooks(string path, List<Book> books) { /* ... */ }
static void ShowBooks(List<Book> books) { /* ... */ }

class Book
{
    // Title, Author, IsBorrowed, constructor, ToString
}
```

**Lời thoại:**

> Một mẹo giữ chương trình gọn: phần code chính chỉ nên làm nhiệm vụ điều phối, còn mỗi việc cụ thể nằm trong một hàm có tên rõ ràng. LoadBooks nạp sách từ file. SaveBooks lưu sách ra file. ShowBooks in danh sách. Khi đọc code chính, bạn hiểu ngay chương trình làm gì mà không cần đọc chi tiết.
>
> Class Book giữ dữ liệu của một cuốn sách: tên, tác giả, đang được mượn hay không. Override ToString để in một cuốn sách gọn gàng bằng một dòng.
>
> Đây chỉ là bộ khung gợi ý cách tổ chức. Phần ruột của từng hàm là việc của bạn trong bài tập.

**Hiệu ứng:** Code chính hiện như bảng điều khiển với các nút LoadBooks, ShowBooks, SaveBooks; mỗi nút nối tới một hộp hàm đóng kín (phần ruột được che mờ).

### Cảnh 8 · Thử thay đổi: tự kiểm tra bằng 3 tình huống (08:00 – 09:20)

**Màn hình:** Bảng ví dụ cho chức năng "Mượn sách":

| Tình huống | Nhập | Mong đợi |
|---|---|---|
| Thành công | clean code | Da muon: Clean Code |
| Trường hợp đặc biệt | Clean Code (đã mượn) | Sach dang duoc muon. |
| Không tìm thấy | Abc | Khong tim thay sach. |

**Lời thoại:**

> Làm sao biết chương trình đúng? Với mỗi chức năng, chuẩn bị ba tình huống. Một: thành công. Hai: trường hợp đặc biệt, như sách đã được mượn rồi. Ba: không tìm thấy.
>
> Lấy ví dụ chức năng mượn sách. Gõ "clean code" viết thường: phải mượn được, vì tìm không phân biệt hoa thường. Gõ lại "Clean Code" lần nữa thì sao? Bạn đoán chương trình nên báo gì? [dừng 3 giây] Phải báo sách đang được mượn. Còn gõ "Abc" thì báo không tìm thấy.
>
> Chạy đủ ba tình huống cho mọi chức năng, và đối chiếu với kết quả mẫu trên dashboard. Đây là thói quen của lập trình viên thực thụ.

**Hiệu ứng:** Ba dòng bảng hiện lần lượt; ô "Mong đợi" của dòng 2 để trống rồi điền sau 3 giây. Mỗi dòng có dấu tích khi "chạy thử".

### Cảnh 9 · Ba lỗi hay gặp (09:20 – 10:30)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| Gõ "clean code" không tìm thấy "Clean Code" | So sánh không phân biệt hoa thường: StringComparison.OrdinalIgnoreCase |
| Chọn 0 mà menu không thoát | break trong switch chỉ thoát switch, không thoát while |
| Chạy lại mà mất dữ liệu | Quên gọi SaveBooks trước khi thoát |

**Lời thoại:**

> Ba lỗi hay gặp trong dự án này. Thứ nhất, gõ tên sách viết thường mà không tìm thấy: bạn so sánh có phân biệt hoa thường. Dùng Equals với StringComparison chấm OrdinalIgnoreCase như ở Level 8. Thứ hai, chọn 0 mà menu không thoát: lệnh break nằm bên trong switch chỉ thoát khỏi switch, không thoát khỏi vòng while. Hãy xử lý lựa chọn 0 bằng một câu if trước switch, như khung trong bài 16.7. Thứ ba, chạy lại mà mất dữ liệu: bạn quên lưu trước khi thoát.

**Hiệu ứng:** Mỗi thẻ lật ra; ở thẻ 2, break có mũi tên chỉ thoát vòng nhỏ "switch", vòng lớn "while" vẫn quay.

### Cảnh 10 · Làm mẫu: khung menu cho một chương trình nhỏ (10:30 – 13:20)

**Màn hình:** Mô phỏng Rider, chương trình minh họa "Viec can lam" (không phải thư viện), 6 bước "Bước N/6":

1. Mở Program.cs, Ctrl + A, Delete. Gõ `var todos = new List<string>();`.
2. Gõ khung: `while (true)`, in menu `1. Xem  2. Them  0. Thoat`, đọc `string choice = Console.ReadLine() ?? "";`.
3. Gõ `switch (choice)` với `case "1"` và `case "2"` chỉ in "chua lam", `default` in "Lua chon khong hop le.". Cố ý thêm `case "0": break;` để thoát.
4. Chạy, chọn 0: menu vẫn hiện lại (break chỉ thoát switch). Dừng bằng nút vuông đỏ. Sửa: trước switch thêm `if (choice == "0") { Console.WriteLine("Tam biet!"); break; }`, xóa case "0". Chạy: chọn 0 thì thoát.
5. Thay "chua lam" của case "2" bằng code thêm việc; chạy thử ngay.
6. Thay case "1" bằng code in danh sách đánh số; chạy thử, thêm 2 việc rồi xem.

**Lời thoại:**

> Bây giờ mình làm mẫu cách xây khung, trên một chương trình nhỏ khác: danh sách việc cần làm. Bài thư viện là phần bạn tự làm.
>
> Bước một: mở Program chấm xi ét, Control cộng A rồi Delete. Tạo List string tên todos.
>
> Bước hai: viết vòng while true. Trong vòng: in menu "1 Xem, 2 Thêm, 0 Thoát", rồi đọc lựa chọn. Để ý mình viết Console chấm ReadLine chấm hỏi chấm hỏi chuỗi rỗng, để lựa chọn không bao giờ là null.
>
> Bước ba: viết switch lựa chọn. Case 1 và case 2 tạm thời chỉ in "chưa làm". Default in "Lựa chọn không hợp lệ". Mình cố ý thêm case 0 với break để thoát.
>
> Bước bốn: chạy, chọn 0. Menu vẫn hiện lại! Vì break ở đây chỉ thoát khỏi switch, vòng while vẫn tiếp tục. Mình bấm nút vuông đỏ để dừng. Sửa lại: ngay trước switch, nếu lựa chọn là 0 thì in "Tạm biệt" và break. break này nằm trực tiếp trong while nên thoát được. Xóa case 0. Chạy lại: chọn 0 là thoát.
>
> Bước năm: giờ khung đã chạy, mới làm chức năng thật. Thay "chưa làm" của lựa chọn 2 bằng code hỏi tên việc và thêm vào danh sách. Chạy thử ngay.
>
> Bước sáu: làm tiếp lựa chọn 1, in danh sách có đánh số. Chạy, thêm hai việc rồi chọn xem. Mỗi bước nhỏ đều chạy được, nên không bao giờ bị ngập trong lỗi.

**Hiệu ứng:** Nhãn "Bước N/6". Góc màn hình có nhãn "Ví dụ minh họa — không phải bài thư viện". Phóng to vào khung while/switch, dòng "chua lam", menu lặp lại khi chọn 0 (nhãn đỏ "break chỉ thoát switch"), nút vuông đỏ, câu if trước switch. Phím tắt hiện thành biểu tượng phím.

### Cảnh 11 · Bài tập 16.6 và 16.7 (13:20 – 14:20)

**Màn hình:**

- Bài tập 16.6 "Dự án thư viện · Mốc 5: Chương trình hoàn chỉnh" (nhiệm vụ bắt buộc): menu lặp `1. Xem  2. Them  3. Muon  4. Dang muon  0. Thoat`; mượn sách không phân biệt hoa thường; lưu vào `thu-vien.txt` khi thoát; lần đầu chưa có file thì dùng 2 sách mẫu. Kết quả mẫu đầy đủ trên dashboard.
- Bài tập 16.7 "Bài cuối: thêm chức năng trả sách": thêm lựa chọn `5. Tra` vào chương trình của bài 16.6, xử lý 3 tình huống.

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải trên dashboard (bài về nhà: xem lời giải sẽ tính 0 điểm)".

**Lời thoại:**

> Giờ đến hai bài cuối cùng. Bài 16.6 là mốc 5 của dự án thư viện và là nhiệm vụ bắt buộc: chương trình có menu xem, thêm, mượn, liệt kê sách đang mượn và thoát, lưu dữ liệu ra file. Kết quả mẫu đầy đủ các tình huống nằm trên dashboard. Bài 16.7 là bài cuối của khóa: thêm chức năng trả sách với ba tình huống. Đây là bài đo khả năng tự làm với một yêu cầu mới.
>
> Video không giải hai bài này. Hãy làm theo bốn bước vừa học. Đây là bài về nhà, nên mở nút Bài giải sẽ tính 0 điểm. Mình tin bạn tự làm được.

**Hiệu ứng:** Hai đề hiện lần lượt. Cuối cảnh hiện "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết toàn khóa (14:20 – 15:10)

**Màn hình:** Thẻ tóm tắt:

- Khung menu trước, từng chức năng một
- Chạy thử sau mỗi thay đổi
- 3 tình huống: thành công · đặc biệt · không tìm thấy
- Lưu file sau cùng, kiểm tra bằng cách chạy lại

Bên dưới: "Hoàn thành khóa Luyện C# · Bài về nhà: 16.6 (nhiệm vụ bắt buộc) · 16.7 Bài cuối".

**Lời thoại:**

> Tóm lại, để làm một chương trình lớn: viết khung menu chạy được trước, làm từng chức năng một và chạy thử ngay, kiểm tra ba tình huống cho mỗi chức năng, và thêm lưu file sau cùng.
>
> Bạn đã đi một chặng đường dài: từ dòng Console chấm WriteLine đầu tiên, tới biến, vòng lặp, class, LINQ, file, async và event. Khi hoàn thành bài 16.6 và 16.7, bạn đã tự tay viết một phần mềm hoàn chỉnh. Cảm ơn bạn đã học cùng Luyện C Sharp. Chúc mừng bạn, và hẹn gặp bạn trong những dự án tiếp theo.

**Hiệu ứng:** Thẻ tóm tắt giữ vài giây; sau đó các mảnh ghép của mọi level bay lên tạo thành huy hiệu "Hoàn thành Luyện C#"; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| StringComparison.OrdinalIgnoreCase | X trinh Com pe ri sần chấm O đi nồ Ít no Kết |
| thu-vien.txt | thư viện chấm tê ích tê |
| LoadBooks | Lâu Búc |
| SaveBooks | Xêu Búc |
| ShowBooks | Sâu Búc |
| IsBorrowed | Ít Bo râu |
| FilePath | Phai Pát |
| ToString | Tu x trinh |
| ReadLine | Rít lai |
| Equals | I quồ |
| Title | Tai tồ |
| Author | O thơ |
| Book | Búc |
| books | búc |
| todos | tu đu |
| choice | choi |
| switch | xuýt |
| while | oai |
| break | brếch |
| case | kết |
| default | đi phôn |
| LINQ | lin |
| File | Phai |
| List<Book> | Lít Búc |
| List | Lít |
| async | ây xinh |
| event | i ven |
| Abc | a bê xê |
| clean code | clin cốt |
| Clean Code | Clin Cốt |
| string | x trinh |
| void | voi |
| static | xta tích |
| var | va |

## Thông tin dựng video

- The one message: "Chuong trinh lon: khung menu truoc, tung chuc nang mot, chay thu ngay, luu file sau cung."
- Thư mục: `kich-ban/Level 16 - Bai hoc 3 - Du an tong hop quan ly thu vien`
