# Kịch bản video – Level 8 · Bài học 1: Phương thức của string

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 8 · Phương thức của string (mã `t8a`) |
| Người xem | Đã biết biến string, mảng, vòng lặp |
| Mục tiêu sau video | Dùng Length, Trim, ToUpper/ToLower, Contains, Replace, IndexOf, Substring, StartsWith, Split, string.Join; truy cập s[i]; hiểu string bất biến; so sánh chuỗi |
| Thời lượng ước tính | khoảng 16 phút |
| Bài tập cuối video | Bài tập 8.1 "Chuẩn hóa họ tên", 8.2 "Đếm từ"; bài về nhà 8.4, 8.5 (nhiệm vụ bắt buộc), 8.7 |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 8 · Bài 1", tiêu đề "Phương thức của string". Mục tiêu:

- Làm sạch và đổi dạng chuỗi
- Tìm, cắt, thay thế trong chuỗi
- Tách chuỗi thành mảng và ghép lại

**Lời thoại:**

> Chào bạn, chào mừng đến Level 8. Chữ là loại dữ liệu bạn gặp nhiều nhất: tên người, địa chỉ, email, tin nhắn. Người dùng lại hay gõ lộn xộn: thừa dấu cách, chữ hoa chữ thường lẫn lộn. Hôm nay bạn học các công cụ có sẵn của string để làm sạch, tìm kiếm, cắt ghép chuỗi.

**Hiệu ứng:** Logo mờ vào; chuỗi "  nGuyEN   van an " được "là phẳng" thành "Nguyen Van An".

### Cảnh 2 · Nhắc lại (00:35 – 01:15)

**Màn hình:**

```csharp
string ten = Console.ReadLine();
Console.WriteLine($"Xin chao, {ten}!");
```

**Lời thoại:**

> Từ Level 2 và 4, bạn đã tạo biến string và đọc chữ người dùng gõ bằng ReadLine. Ở Level 7, bạn đã làm việc với mảng và chỉ số bắt đầu từ 0. Hôm nay bạn sẽ thấy một chuỗi cũng giống như một mảng các ký tự, và có rất nhiều công cụ sẵn để xử lý nó.

**Hiệu ứng:** Chuỗi "Andrew" tách thành các ô ký tự có chỉ số 0–5, giống mảng.

### Cảnh 3 · Đặt vấn đề (01:15 – 02:00)

**Màn hình:** Người dùng gõ:

```text
Ho ten:    nguyen van an
```

Mong muốn: `NGUYEN VAN AN (13 ky tu)`.

**Lời thoại:**

> Người dùng gõ họ tên với ba dấu cách thừa ở đầu, và toàn chữ thường. Bạn muốn in ra họ tên viết hoa, không có khoảng trắng thừa, kèm số ký tự. Tự viết vòng lặp để bỏ khoảng trắng và đổi từng chữ thì khá vất vả. May mắn là string có sẵn các phương thức làm đúng những việc này.

**Hiệu ứng:** Các dấu cách thừa được tô đỏ; chữ thường có mũi tên chỉ sang chữ hoa.

### Cảnh 4 · Phương thức là gì, và string bất biến (02:00 – 03:50)

**Màn hình:**

```csharp
string s = "  Hello CSharp  ";
Console.WriteLine(s.Length);   // 16
string t = s.Trim();           // "Hello CSharp"
Console.WriteLine(s);          // "  Hello CSharp  " (khong doi)
```

**Lời thoại:**

> Phương thức là một việc mà một giá trị biết làm. Bạn gọi nó bằng tên biến, dấu chấm, tên phương thức, và cặp ngoặc tròn. Bạn đã dùng kiểu này với Console chấm WriteLine rồi.
>
> s chấm Length, không có ngoặc, là độ dài chuỗi, tính cả dấu cách: 16. s chấm Trim, có ngoặc, là phương thức bỏ khoảng trắng ở hai đầu, cho ra "Hello CSharp".
>
> Có một điều rất quan trọng: string là bất biến, nghĩa là không thể thay đổi. Mọi phương thức đều trả về một chuỗi mới, còn chuỗi gốc vẫn y nguyên. Sau khi gọi s chấm Trim, biến s vẫn còn khoảng trắng. Muốn giữ kết quả, bạn phải cất nó vào biến, hoặc gán lại: s bằng s chấm Trim.

**Hiệu ứng:** Trim tạo ra một chuỗi mới bay sang hộp t; hộp s vẫn giữ chuỗi cũ, có biểu tượng ổ khóa "bất biến".

### Cảnh 5 · Bộ công cụ của string (03:50 – 06:00)

**Màn hình:**

| Phương thức | Làm gì | Ví dụ với s = "  Hello CSharp  " |
|---|---|---|
| ToUpper() / ToLower() | IN HOA / in thường | "  HELLO CSHARP  " |
| Contains("CSharp") | Có chứa không? | true |
| Replace("Hello", "Hi") | Thay thế | "  Hi CSharp  " |
| IndexOf("C") | Vị trí đầu tiên | 8 |
| Substring(2, 5) | Cắt từ vị trí 2, lấy 5 ký tự | "Hello" |
| StartsWith("  He") | Bắt đầu bằng? | true |
| s[2] | Ký tự ở vị trí 2 | 'H' |

**Lời thoại:**

> Đây là những công cụ dùng nhiều nhất. ToUpper đổi thành chữ in hoa, ToLower đổi thành chữ thường. Contains kiểm tra chuỗi có chứa một đoạn chữ hay không, trả về true hoặc false. Replace thay mọi chỗ xuất hiện của đoạn chữ thứ nhất bằng đoạn chữ thứ hai.
>
> IndexOf tìm vị trí xuất hiện đầu tiên. Vị trí cũng đếm từ 0 như mảng, và tính cả dấu cách: chữ C nằm ở vị trí 8. Nếu không tìm thấy, IndexOf trả về âm 1.
>
> Substring cắt ra một đoạn: số thứ nhất là vị trí bắt đầu, số thứ hai là số ký tự muốn lấy. Substring 2 phẩy 5 lấy năm ký tự bắt đầu từ vị trí 2, ra "Hello". StartsWith kiểm tra chuỗi có bắt đầu bằng một đoạn chữ không.
>
> Cuối cùng, giống mảng, s ngoặc vuông 2 lấy ra ký tự ở vị trí 2, là chữ H hoa. Để ý kết quả là một char, đặt trong nháy đơn.

**Hiệu ứng:** Chuỗi s hiện dạng các ô ký tự đánh số 0–15. Mỗi phương thức làm sáng phần liên quan: IndexOf chỉ vào ô 8; Substring khoanh ô 2–6.

### Cảnh 6 · Đoán trước (06:00 – 06:45)

**Màn hình:**

```csharp
string email = "  An.Nguyen@Gmail.com ";
Console.WriteLine(email.Trim().ToLower());
```

Đếm ngược 5 giây.

**Lời thoại:**

> Bạn thử đoán: dòng thứ hai in ra gì? Để ý hai phương thức được gọi nối tiếp nhau. [dừng 5 giây]

**Hiệu ứng:** ".Trim()" và ".ToLower()" nhấp nháy luân phiên.

### Cảnh 7 · Gọi nối tiếp (06:45 – 07:50)

**Màn hình:** Kết quả: `an.nguyen@gmail.com`.

**Lời thoại:**

> Kết quả là địa chỉ email viết thường, không còn khoảng trắng. Bạn có thể gọi nhiều phương thức nối tiếp nhau, và máy làm từ trái sang phải. Đầu tiên email chấm Trim cho ra một chuỗi mới đã bỏ khoảng trắng. Sau đó chấm ToLower được gọi trên chuỗi mới đó, cho ra chuỗi viết thường. Giống một dây chuyền: mỗi trạm nhận kết quả của trạm trước.
>
> Mẹo này rất hay dùng để chuẩn hóa dữ liệu người dùng nhập, trước khi so sánh hay lưu lại.

**Hiệu ứng:** Chuỗi đi qua dây chuyền hai trạm: trạm "Trim" cắt bỏ khoảng trắng, trạm "ToLower" đổi chữ hoa thành thường.

### Cảnh 8 · Split, Join và so sánh chuỗi (07:50 – 09:30)

**Màn hình:**

```csharp
string csv = "an,binh,chi";
string[] parts = csv.Split(',');            // ["an", "binh", "chi"]
string joined = string.Join(" - ", parts);  // "an - binh - chi"

string a = "Hello", b = "hello";
Console.WriteLine(a == b);   // False
Console.WriteLine(string.Equals(a, b, StringComparison.OrdinalIgnoreCase)); // True
```

**Lời thoại:**

> Split tách một chuỗi thành mảng, tại mỗi chỗ có ký tự phân cách. Chuỗi "an phẩy bình phẩy chi" tách tại dấu phẩy thành mảng ba phần tử. Để ý: dấu phẩy trong Split đặt trong nháy đơn, vì nó là một ký tự.
>
> Ngược lại, string chấm Join ghép một mảng thành chuỗi, chèn đoạn nối ở giữa. Ghép với " gạch ngang " được "an gạch ngang bình gạch ngang chi".
>
> Về so sánh: hai dấu bằng so sánh nội dung hai chuỗi, và phân biệt hoa thường. "Hello" viết hoa chữ H và "hello" viết thường được coi là khác nhau. Bạn đoán: muốn so sánh mà không phân biệt hoa thường thì sao? [dừng 3 giây] Có hai cách: đưa cả hai về chữ thường bằng ToLower rồi so sánh, hoặc dùng string chấm Equals với tùy chọn OrdinalIgnoreCase như trên màn hình.

**Hiệu ứng:** Split: chuỗi bị cắt tại các dấu phẩy, ba mảnh rơi vào ba ngăn mảng. Join: ba ngăn nối lại với " - " ở giữa. So sánh: cân thăng bằng nghiêng (False), rồi cân bằng khi bỏ qua hoa thường (True).

### Cảnh 9 · Ba lỗi hay gặp (09:30 – 10:40)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| Gọi ToUpper() mà chuỗi không đổi | String bất biến: gán lại s = s.ToUpper(); |
| Crash ArgumentOutOfRangeException ở Substring | Vị trí + số ký tự vượt quá Length |
| Split ra phần tử rỗng khi có nhiều dấu cách liền nhau | Dùng StringSplitOptions.RemoveEmptyEntries |

**Lời thoại:**

> Ba lỗi hay gặp. Thứ nhất, gọi s chấm ToUpper mà khi in s vẫn không đổi: vì string bất biến, bạn phải gán lại kết quả vào s. Thứ hai, Substring làm chương trình crash: vị trí bắt đầu cộng số ký tự vượt quá độ dài chuỗi. Thứ ba, tách câu bằng dấu cách mà giữa các từ có nhiều dấu cách liền nhau, Split sẽ tạo ra các phần tử rỗng. Thêm tùy chọn StringSplitOptions chấm RemoveEmptyEntries để bỏ chúng đi; bạn sẽ cần mẹo này cho bài tập 8.2.

**Hiệu ứng:** Mỗi thẻ lật ra; ở thẻ 3, các phần tử rỗng trong mảng hiện thành ô trống bị gạch bỏ.

### Cảnh 10 · Làm mẫu trong Rider (10:40 – 13:50)

**Màn hình:** Mô phỏng Rider, 6 bước "Bước N/6":

1. Mở Program.cs, Ctrl + A, Delete.
2. Gõ `string s = "  Hello CSharp  ";`, rồi `s.` — Rider hiện danh sách phương thức của string; chọn Trim.
3. Cố ý gõ `s.ToUpper();` đứng một mình rồi in s: chuỗi không đổi. Rider làm mờ hoặc gợi ý "giá trị trả về không được dùng". Sửa thành `s = s.Trim().ToUpper();`, in lại: `HELLO CSHARP`.
4. In `s.Length`, `s.IndexOf("C")`, `s.Substring(0, 5)`.
5. Cố ý gõ `s.Substring(8, 10)`: chạy, crash ArgumentOutOfRangeException. Sửa thành `s.Substring(6)` (lấy tới hết): `CSHARP`.
6. Gõ `string[] parts = "an,binh,chi".Split(',');` và `Console.WriteLine(string.Join(" - ", parts));`: `an - binh - chi`.

**Lời thoại:**

> Bây giờ mình làm trong Rider.
>
> Bước một: mở Program chấm xi ét, Control cộng A rồi Delete.
>
> Bước hai: tạo chuỗi s có khoảng trắng ở hai đầu. Gõ s rồi dấu chấm: Rider hiện ra danh sách dài tất cả phương thức của string, kèm mô tả ngắn. Đây là cách hay để khám phá thêm công cụ.
>
> Bước ba: mình cố ý viết s chấm ToUpper đứng riêng một dòng, rồi in s. Kết quả vẫn là chữ thường, vì giá trị mới bị bỏ đi. Rider cũng nhắc khéo bằng cách làm mờ hoặc gợi ý rằng giá trị trả về không được dùng. Mình sửa thành s bằng s chấm Trim chấm ToUpper. In lại: HELLO CSHARP, không còn khoảng trắng.
>
> Bước bốn: in độ dài, vị trí chữ C, và năm ký tự đầu bằng Substring 0 phẩy 5. Lúc này chuỗi đã bỏ khoảng trắng, nên các vị trí khác với ví dụ ban đầu: độ dài là 12, chữ C ở vị trí 6.
>
> Bước năm: mình cố ý gọi Substring 8 phẩy 10, lấy mười ký tự từ vị trí 8, trong khi chuỗi chỉ còn bốn ký tự từ đó. Chạy lên, chương trình crash với ArgumentOutOfRangeException. Mình sửa thành Substring 6, chỉ một số: khi chỉ có vị trí bắt đầu, Substring lấy tới hết chuỗi. Kết quả CSHARP.
>
> Bước sáu: tách chuỗi "an, bình, chi" bằng Split tại dấu phẩy, rồi ghép lại bằng string chấm Join với gạch ngang. Chạy: "an gạch ngang bình gạch ngang chi".

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào danh sách phương thức, dòng `s.ToUpper();` bị làm mờ, khung Run trước/sau khi gán lại, lỗi đỏ ở bước 5. Phím tắt hiện thành biểu tượng phím.

### Cảnh 11 · Bài tập 8.1 và 8.2 (13:50 – 14:50)

**Màn hình:**

- Bài tập 8.1 "Chuẩn hóa họ tên": nhập họ tên, xóa khoảng trắng hai đầu, in dạng IN HOA và số ký tự:

```text
Ho ten:    nguyen van an
NGUYEN VAN AN (13 ky tu)
```

- Bài tập 8.2 "Đếm từ": nhập một câu, đếm số từ (các từ cách nhau bởi một hoặc nhiều dấu cách):

```text
Cau: Toi   dang hoc  C# moi ngay
So tu: 6
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải của từng bài tập trên dashboard".

**Lời thoại:**

> Giờ đến bài tập. Bài tập 8.1: nhập họ tên, bỏ khoảng trắng hai đầu, in ra dạng in hoa kèm số ký tự trong ngoặc. Bài tập 8.2: nhập một câu mà giữa các từ có thể có nhiều dấu cách, rồi đếm số từ.
>
> Video không giải hai bài này. Bạn tạm dừng và tự làm. Cần xem lời giải thì bấm nút Bài giải bên cạnh từng bài tập trên dashboard.

**Hiệu ứng:** Hai đề hiện lần lượt. Cuối cảnh hiện "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết (14:50 – 15:30)

**Màn hình:** Thẻ tóm tắt:

- String bất biến: phương thức trả về chuỗi mới → gán lại
- Trim, ToUpper, ToLower, Contains, Replace, IndexOf, Substring, StartsWith
- Split: chuỗi → mảng · string.Join: mảng → chuỗi
- == phân biệt hoa thường

Bên dưới: "Bài về nhà: 8.4 Chuỗi đối xứng · 8.5 Viết hoa chữ cái đầu (nhiệm vụ bắt buộc) · 8.7 String bất biến".

**Lời thoại:**

> Tóm lại, string bất biến, nên mọi phương thức đều trả về chuỗi mới và bạn cần gán lại để giữ kết quả. Bạn đã có bộ công cụ làm sạch, tìm kiếm, cắt và thay thế. Split tách chuỗi thành mảng, Join ghép mảng thành chuỗi. Bài về nhà gồm 8.4, 8.5 và 8.7, trong đó 8.5 là nhiệm vụ bắt buộc. Hẹn gặp bạn ở bài sau: char và StringBuilder.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| StringSplitOptions.RemoveEmptyEntries | X trinh Xplít Óp sần chấm Ri mu Em ti En tri |
| StringComparison.OrdinalIgnoreCase | X trinh Com pe ri sần chấm O đi nồ Ít no Kết |
| ArgumentOutOfRangeException | A guy mần ao ốp rên ích xép sần |
| OrdinalIgnoreCase | O đi nồ Ít no Kết |
| string.Equals | x trinh chấm I quồ |
| string.Join | x trinh chấm Doin |
| StartsWith | Xtát guýt |
| Substring | Xấp x trinh |
| IndexOf | In đéc ốp |
| Contains | Con tên |
| Replace | Ri plết |
| ToUpper | Tu ắp pơ |
| ToLower | Tu lâu ơ |
| Trim | Trim |
| Split | Xplít |
| Join | Doin |
| Length | Leng |
| ReadLine | Rít lai |
| Hello CSharp | Hé lô Xi Sáp |
| HELLO CSHARP | Hé lô Xi Sáp |
| CSharp | Xi Sáp |
| CSHARP | Xi Sáp |
| Hello | Hé lô |
| string | x trinh |
| char | cha |
| true | tru |
| false | phôn |
| csv | xi ét vi |
| email | i meo |

## Thông tin dựng video

- The one message: "String bat bien: phuong thuc tra ve chuoi moi, nho gan lai."
- Thư mục: `kich-ban/Level 08 - Bai hoc 1 - Phuong thuc cua string`
