# Kịch bản video – Level 8 · Bài học 2: char và StringBuilder

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 8 · char và StringBuilder (mã `t8b`) |
| Người xem | Đã biết phương thức của string, string bất biến, foreach |
| Mục tiêu sau video | Kiểm tra ký tự bằng char.IsDigit, IsLetter, IsUpper, IsWhiteSpace; đổi ký tự bằng char.ToUpper; hiểu ký tự là số (mã 65 = 'A'); ghép chuỗi nhiều lần bằng StringBuilder (Append, ToString) |
| Thời lượng ước tính | khoảng 15 phút |
| Bài tập cuối video | Bài tập 8.3 "Đếm nguyên âm, chữ số"; bài về nhà 8.6 |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 8 · Bài 2", tiêu đề "char và StringBuilder". Mục tiêu:

- Kiểm tra từng ký tự: chữ, số, dấu cách
- Hiểu ký tự cũng là một con số
- Ghép chuỗi nhanh bằng StringBuilder

**Lời thoại:**

> Chào bạn. Ở bài trước, bạn làm việc với cả chuỗi. Hôm nay mình đi sâu xuống từng ký tự: làm sao biết một ký tự là chữ cái, chữ số hay dấu cách, và một bí mật thú vị là mỗi ký tự thực ra là một con số. Cuối bài, mình học StringBuilder, công cụ ghép chuỗi nhanh khi phải ghép rất nhiều lần.

**Hiệu ứng:** Logo mờ vào; chữ "A" lật mặt sau thành số 65.

### Cảnh 2 · Nhắc lại bài trước (00:35 – 01:15)

**Màn hình:**

```csharp
string s = "Hello";
char c = s[0];   // 'H'
s.ToUpper();     // khong doi s
```

**Lời thoại:**

> Nhắc lại: chuỗi giống như mảng các ký tự, s ngoặc vuông 0 lấy ra ký tự đầu tiên, có kiểu char và nằm trong nháy đơn. Và string là bất biến: mọi phương thức đều tạo ra chuỗi mới. Điều bất biến này sẽ quan trọng ở cuối bài hôm nay.

**Hiệu ứng:** Ô ký tự 'H' tách ra khỏi chuỗi, có nhãn "char"; chuỗi s có ổ khóa "bất biến".

### Cảnh 3 · Đặt vấn đề (01:15 – 02:00)

**Màn hình:** Chuỗi `Hoc CSharp 2026`. Câu hỏi: "Có bao nhiêu chữ số? Bao nhiêu dấu cách?"

**Lời thoại:**

> Bạn có chuỗi "Học CSharp 2026". Hỏi: trong đó có bao nhiêu chữ số, bao nhiêu dấu cách? Bạn biết cách duyệt từng ký tự bằng foreach. Nhưng với mỗi ký tự, làm sao biết nó là chữ số? Viết if c bằng bằng '0' hoặc c bằng bằng '1', cứ thế tới '9' thì quá dài. Kiểu char có sẵn công cụ cho việc này.

**Hiệu ứng:** Chuỗi tách thành các ô; các ô chữ số và dấu cách có dấu hỏi.

### Cảnh 4 · Các hàm kiểm tra ký tự (02:00 – 03:50)

**Màn hình:**

| Hàm | Đúng khi | Ví dụ |
|---|---|---|
| char.IsDigit(c) | c là chữ số 0–9 | char.IsDigit('5') → true |
| char.IsLetter(c) | c là chữ cái | char.IsLetter('a') → true |
| char.IsUpper(c) | c là chữ hoa | char.IsUpper('A') → true |
| char.IsWhiteSpace(c) | c là khoảng trắng | char.IsWhiteSpace(' ') → true |
| char.ToUpper(c) | trả về bản chữ hoa | char.ToUpper('a') → 'A' |
| char.ToLower(c) | trả về bản chữ thường | char.ToLower('B') → 'b' |

**Lời thoại:**

> Các hàm này được gọi qua chữ char, dấu chấm, tên hàm, rồi đưa ký tự vào trong ngoặc. Bốn hàm đầu bắt đầu bằng chữ Is, nghĩa là "có phải là", và trả về true hoặc false.
>
> char chấm IsDigit hỏi: có phải chữ số không? char chấm IsLetter hỏi: có phải chữ cái không? char chấm IsUpper hỏi: có phải chữ hoa không? char chấm IsWhiteSpace hỏi: có phải khoảng trắng không?
>
> Hai hàm cuối không hỏi mà đổi: char chấm ToUpper trả về bản chữ hoa của ký tự, char chấm ToLower trả về bản chữ thường. Nếu ký tự không phải chữ cái, ví dụ chữ số, nó được trả về y nguyên.

**Hiệu ứng:** Mỗi hàm hiện như một chiếc cổng kiểm tra: ký tự đi qua, đèn xanh true hoặc đỏ false.

### Cảnh 5 · Đoán trước (03:50 – 04:30)

**Màn hình:**

```csharp
int code = (int)'A';
char next = (char)('A' + 1);
Console.WriteLine($"{code} {next}");
```

Đếm ngược 5 giây.

**Lời thoại:**

> Câu hỏi hơi lạ: ép chữ A hoa sang kiểu int, rồi lấy chữ A cộng 1 và ép sang char. Bạn đoán dòng cuối in ra gì? [dừng 5 giây]

**Hiệu ứng:** Các phần (int) và (char) nhấp nháy.

### Cảnh 6 · Ký tự cũng là số (04:30 – 06:00)

**Màn hình:** Kết quả: `65 B`. Bảng mã nhỏ:

| Ký tự | A | B | C | … | a | b | … | 0 | 1 |
|---|---|---|---|---|---|---|---|---|---|
| Mã | 65 | 66 | 67 | … | 97 | 98 | … | 48 | 49 |

**Lời thoại:**

> Kết quả là 65 và chữ B. Trong máy tính, mỗi ký tự thực ra được lưu bằng một con số gọi là mã ký tự. Chữ A hoa có mã 65, B là 66, C là 67, cứ thế liên tiếp. Chữ a thường bắt đầu từ 97. Chữ số 0 có mã 48.
>
> Ép kiểu int lên một char cho bạn thấy mã của nó. Còn chữ A cộng 1 là 65 cộng 1 bằng 66, ép ngược về char thì được chữ B.
>
> Vì các chữ cái có mã liên tiếp, bạn có thể làm toán trên ký tự: lấy chữ cái kế tiếp, hoặc tính một chữ cái nằm ở vị trí thứ mấy trong bảng chữ cái bằng c trừ chữ a. Bài về nhà 8.6 về mã hóa Caesar dùng đúng mẹo này.

**Hiệu ứng:** Các chữ cái xếp trên một thước số từ 65 trở đi; 'A' + 1 nhảy một nấc sang 'B'.

### Cảnh 7 · Vì sao cần StringBuilder (06:00 – 07:30)

**Màn hình:**

```csharp
string s = "";
for (int i = 0; i < 5; i++)
    s += i + ",";
// moi lan += tao ra mot chuoi moi
```

Minh họa: 5 chuỗi được tạo ra rồi bỏ đi: "0,", "0,1,", "0,1,2,"…

**Lời thoại:**

> Giờ sang phần thứ hai. Giả sử bạn ghép chuỗi trong vòng lặp bằng cộng bằng. Nhìn thì đơn giản, nhưng nhớ lại: string là bất biến. Mỗi lần cộng bằng, máy không sửa chuỗi cũ, mà tạo ra một chuỗi hoàn toàn mới, chép lại toàn bộ nội dung cũ, rồi thêm phần mới vào. Chuỗi cũ bị bỏ đi.
>
> Với năm lần thì không sao. Nhưng với mười nghìn lần, máy phải tạo ra mười nghìn chuỗi, mỗi chuỗi dài hơn chuỗi trước, và chương trình chạy chậm đi thấy rõ.
>
> Giống như mỗi lần muốn thêm một chữ vào tờ giấy, bạn lại chép tay cả tờ sang tờ mới. StringBuilder giống một cuốn sổ cho phép viết thêm trực tiếp vào trang đang có.

**Hiệu ứng:** Mỗi lượt lặp tạo ra một tờ giấy mới dài hơn, tờ cũ bị vò vứt vào thùng rác; bộ đếm "số chuỗi tạo ra" tăng.

### Cảnh 8 · Dùng StringBuilder (07:30 – 09:10)

**Màn hình:**

```csharp
using System.Text;

var sb = new StringBuilder();
for (int i = 0; i < 5; i++)
    sb.Append(i).Append(',');
sb.Length--;                   // bo dau phay cuoi
string result = sb.ToString(); // "0,1,2,3,4"
Console.WriteLine(result);
```

**Lời thoại:**

> StringBuilder nằm trong thư viện System chấm Text, nên dòng đầu tiên của file cần có using System chấm Text. Chữ using nghĩa là "dùng thư viện này".
>
> Tạo một StringBuilder bằng new StringBuilder, ngoặc rỗng. Để thêm nội dung, gọi chấm Append, nghĩa là "nối thêm vào cuối". Append có thể nối số, chữ hay ký tự, và gọi nối tiếp được: Append i, rồi Append dấu phẩy.
>
> Sau vòng lặp, nội dung là 0 phẩy 1 phẩy 2 phẩy 3 phẩy 4 phẩy, thừa một dấu phẩy cuối. sb chấm Length trừ trừ giảm độ dài đi 1, tức là cắt bỏ ký tự cuối. Đây là điều string thường không làm được, vì string bất biến.
>
> Cuối cùng, chấm ToString chuyển nội dung thành một string bình thường để in ra hoặc dùng tiếp. Bạn đoán kết quả in ra là gì? [dừng 3 giây] Là 0, 1, 2, 3, 4, cách nhau dấu phẩy, không còn dấu phẩy thừa ở cuối.

**Hiệu ứng:** Cuốn sổ "sb" được viết thêm từng ký tự vào cùng một trang, không có tờ giấy mới nào bị vứt. sb.Length--: ký tự phẩy cuối bị tẩy xóa. ToString: trang sổ được "đóng khung" thành chuỗi.

### Cảnh 9 · Ba lỗi hay gặp (09:10 – 10:10)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| Gạch đỏ chữ StringBuilder | Thiếu using System.Text; ở đầu file |
| So sánh c == "a" báo lỗi | char dùng nháy đơn: c == 'a' |
| In sb ra kết quả lạ hoặc so sánh sai | Gọi sb.ToString() để lấy string |

**Lời thoại:**

> Ba lỗi hay gặp. Thứ nhất, Rider gạch đỏ chữ StringBuilder: thiếu dòng using System chấm Text ở đầu file. Thứ hai, viết c bằng bằng "a" với nháy kép: c là char, còn "a" nháy kép là string, hai kiểu khác nhau. Ký tự phải dùng nháy đơn. Thứ ba, quên gọi ToString khi cần một string thật sự, ví dụ để so sánh hoặc dùng phương thức của string.

**Hiệu ứng:** Mỗi thẻ lật ra; ở thẻ 2, nháy kép và nháy đơn đặt cạnh nhau, nháy đơn có dấu tích.

### Cảnh 10 · Làm mẫu trong Rider (10:10 – 13:20)

**Màn hình:** Mô phỏng Rider, 6 bước "Bước N/6":

1. Mở Program.cs, Ctrl + A, Delete.
2. Gõ `string s = "Hoc CSharp 2026";`, `int chuSo = 0;` và `foreach (char c in s) if (char.IsDigit(c)) chuSo++;`, in chuSo: 4.
3. In `(int)'A'` và `(char)('A' + 1)`: 65 và B.
4. Cố ý gõ `var sb = new StringBuilder();` khi chưa có using: gạch đỏ. Bấm Alt + Enter, chọn thêm `using System.Text;`: Rider tự thêm dòng ở đầu file.
5. Viết vòng lặp `sb.Append(i).Append(',')`, rồi `sb.Length--;`.
6. In `sb.ToString()`: `0,1,2,3,4`.

**Lời thoại:**

> Bây giờ mình làm trong Rider.
>
> Bước một: mở Program chấm xi ét, Control cộng A rồi Delete.
>
> Bước hai: tạo chuỗi "Học CSharp 2026" và biến đếm chuSo bằng 0. Viết foreach, với mỗi char c trong s, nếu char chấm IsDigit của c thì chuSo cộng cộng. In chuSo: 4.
>
> Bước ba: in mã của chữ A hoa và ký tự kế tiếp: 65 và B.
>
> Bước bốn: gõ var sb bằng new StringBuilder. Vì chưa có dòng using, Rider gạch đỏ chữ StringBuilder. Đây là lúc dùng một phím tắt rất hay: đặt con trỏ vào chữ bị gạch đỏ, bấm Alt cộng Enter. Rider hiện các cách sửa; bạn chọn dòng thêm using System chấm Text. Rider tự thêm dòng đó lên đầu file, và gạch đỏ biến mất.
>
> Bước năm: viết vòng for từ 0 tới 4, mỗi lượt sb chấm Append i, chấm Append dấu phẩy. Sau vòng lặp, sb chấm Length trừ trừ để bỏ dấu phẩy cuối.
>
> Bước sáu: in sb chấm ToString. Kết quả: 0, 1, 2, 3, 4.

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào char.IsDigit, đường gạch đỏ dưới StringBuilder, menu Alt + Enter với dòng "using System.Text", dòng using tự xuất hiện ở đầu file. Phím Alt + Enter hiện thành biểu tượng phím.

### Cảnh 11 · Bài tập 8.3 (13:20 – 14:10)

**Màn hình:** Đề bài tập 8.3 "Đếm nguyên âm, chữ số": nhập chuỗi, đếm số nguyên âm (a e i o u, không phân biệt hoa thường), số chữ số, số khoảng trắng.

```text
Chuoi: Hoc CSharp 2026
Nguyen am: 2
Chu so: 4
Khoang trang: 2
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải của bài tập 8.3 trên dashboard".

**Lời thoại:**

> Giờ đến bài tập 8.3. Bạn nhập một chuỗi, rồi đếm ba thứ: số nguyên âm a, e, i, o, u, không phân biệt hoa thường; số chữ số; và số khoảng trắng. In theo đúng mẫu trên màn hình.
>
> Video không giải bài này. Bạn tạm dừng và tự làm. Cần xem lời giải thì bấm nút Bài giải bên cạnh bài tập trên dashboard.

**Hiệu ứng:** Đề bài giữ yên. Cuối cảnh hiện "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết Level 8 (14:10 – 14:50)

**Màn hình:** Thẻ tóm tắt:

- char.IsDigit / IsLetter / IsUpper / IsWhiteSpace → true/false
- char.ToUpper / ToLower
- Ký tự là số: (int)'A' = 65 · (char)('A' + 1) = 'B'
- StringBuilder: Append nhiều lần, ToString() ở cuối (using System.Text;)

Bên dưới: "Bài về nhà: 8.6 Mã hóa Caesar".

**Lời thoại:**

> Tóm lại, kiểu char có sẵn các hàm kiểm tra chữ số, chữ cái, chữ hoa, khoảng trắng, và đổi hoa thường. Mỗi ký tự thực ra là một con số, nên bạn có thể làm toán trên ký tự. Và khi cần ghép chuỗi nhiều lần, hãy dùng StringBuilder với Append, rồi ToString ở cuối. Sau bài tập 8.3, bạn làm bài về nhà 8.6. Hẹn gặp bạn ở Level 9: phương thức, cách tự tạo công cụ của riêng bạn.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| char.IsWhiteSpace | cha chấm Ít Oai Xpết |
| char.IsDigit | cha chấm Ít Đi dít |
| char.IsLetter | cha chấm Ít Lét tơ |
| char.IsUpper | cha chấm Ít Ắp pơ |
| char.ToUpper | cha chấm Tu Ắp pơ |
| char.ToLower | cha chấm Tu Lâu ơ |
| StringBuilder | X trinh Biu đơ |
| System.Text | Xít tầm chấm Téc |
| using | diu ding |
| Append | Ơ pen |
| ToString | Tu x trinh |
| Length | Leng |
| foreach | pho ít |
| chuSo | chữ số |
| sb | ét bê |
| Is | Ít |
| char | cha |
| string | x trinh |
| CSharp | Xi Sáp |
| Hello | Hé lô |
| Alt + Enter | An cộng En tơ |
| Alt | An |
| true | tru |
| false | phôn |
| int | in |

## Thông tin dựng video

- The one message: "char co ham kiem tra san; ky tu la so; ghep nhieu lan thi dung StringBuilder."
- Thư mục: `kich-ban/Level 08 - Bai hoc 2 - char va StringBuilder`
