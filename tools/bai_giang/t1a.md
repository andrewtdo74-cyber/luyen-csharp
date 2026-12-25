--- LESSON t1a | Console.WriteLine — in một dòng
VIDEO: https://youtu.be/ArFCXHEPk_g
## Bạn sẽ học được gì
Học xong bài này, bạn sẽ:
- Hiểu từng phần của câu lệnh `Console.WriteLine("...")`, và tự gõ đúng nó.
- Tự viết chương trình in ra nhiều dòng chữ theo đúng thứ tự mong muốn, kể cả dòng trống.
- Đọc được thông báo lỗi khi gõ sai, và tự sửa.

:::note Trước khi bắt đầu
Bạn cần mở được project `HocCSharp` và file `Program.cs` trong Rider (Level 0). Hãy mở sẵn Rider bên cạnh trang này: đọc tới đâu, gõ thử tới đó. Tự gõ bằng tay (không sao chép) sẽ giúp bạn nhớ nhanh hơn rất nhiều.
:::

## 1. Bạn viết ở đâu, kết quả hiện ở đâu?
Một **chương trình** giống như một tờ giấy ghi việc cần làm, đưa cho máy tính. Máy đọc từng dòng, **từ trên xuống dưới**, và làm đúng từng việc.

Trong Rider có 3 chỗ bạn cần nhớ:

:::fig Hình 1. Ba chỗ quan trọng trong Rider
{{rider}}
:::

1. **Nút Run** (hình tam giác xanh, góc trên bên phải), hoặc phím tắt **Shift + F10**: bấm để máy bắt đầu làm theo chương trình.
2. **File `Program.cs`**: tờ giấy dặn việc. Bạn gõ code ở đây.
3. **Khung Run** ở dưới cùng: nơi hiện chữ mà chương trình in ra. Trong bài này gọi là **màn hình kết quả**.

## 2. Câu lệnh đầu tiên: in một dòng chữ
Đây là câu lệnh in chữ `Xin chao` ra màn hình kết quả:
```csharp
Console.WriteLine("Xin chao");
```
Câu lệnh nhìn hơi lạ, nhưng mỗi phần đều có nghĩa rất đơn giản:

:::fig Hình 2. Các phần của một câu lệnh in chữ
{{parts}}
:::

| Phần | Nghĩa là | Ghi nhớ |
|---|---|---|
| `Console` | màn hình chữ (màn hình kết quả) | viết hoa chữ **C** |
| `.` | "của nó", nối `Console` với việc cần làm | dấu chấm, không có khoảng trắng hai bên |
| `WriteLine` | viết ra một dòng ("write" = viết, "line" = dòng) | viết hoa chữ **W** và chữ **L** |
| `( )` | cặp ngoặc đựng thứ cần in | mở ngoặc thì phải có đóng ngoặc |
| `"Xin chao"` | chữ cần in, đặt giữa hai dấu **nháy kép** | máy in y nguyên chữ ở giữa hai dấu nháy |
| `;` | hết câu lệnh, giống dấu chấm cuối câu | **mỗi** câu lệnh đều phải có |

Khi chạy, màn hình kết quả hiện:
```text
Xin chao
```
Chỉ có chữ **nằm giữa hai dấu nháy kép** được in ra. Các phần còn lại (`Console`, `WriteLine`, ngoặc, nháy, chấm phẩy) là phần "ra lệnh", không bao giờ hiện trên màn hình kết quả.

### Gõ các ký tự đặc biệt trên bàn phím
| Ký tự | Cách gõ (bàn phím Windows thông thường) |
|---|---|
| `"` nháy kép | giữ **Shift** + phím `'` (phím ngay bên trái phím Enter) |
| `(` và `)` | **Shift + 9** và **Shift + 0** |
| `;` chấm phẩy | phím ngay bên phải phím **L** |
| `.` dấu chấm | phím ngay bên trái phím `/`, ở hàng dưới cùng |

:::tip Tắt bộ gõ tiếng Việt khi gõ code
Nếu đang bật Unikey hoặc EVKey, chữ có thể bị biến thành có dấu (ví dụ gõ `chao` thành `chào`), hoặc dấu nháy bị đổi thành dạng nháy cong. Hãy chuyển sang chế độ gõ tiếng Anh (thường bấm **Ctrl + Shift** hoặc **Alt + Z**) trước khi gõ code.
:::

Khi gõ `Console.`, Rider sẽ hiện một danh sách gợi ý. Gõ tiếp vài chữ `WriteL` rồi nhấn **Enter**, Rider tự điền `WriteLine` giúp bạn. Rider cũng thường tự thêm dấu đóng ngoặc và đóng nháy, bạn chỉ cần kiểm tra lại cho đủ cặp.

## 3. In nhiều dòng
Muốn in mấy dòng, viết mấy câu lệnh `Console.WriteLine`, mỗi câu lệnh một dòng code:
```csharp
Console.WriteLine("Mot");
Console.WriteLine("Hai");
Console.WriteLine();
Console.WriteLine("Ba");
```
**Đoán trước:** chương trình in ra mấy dòng? Viết ra giấy rồi mới mở kết quả.

:::reveal Xem kết quả
```text
Mot
Hai

Ba
```
Có 4 dòng, dòng thứ 3 là **dòng trống**.
:::

:::fig Hình 3. Mỗi dòng code cho ra đúng một dòng kết quả, theo đúng thứ tự
{{order}}
:::

Hai điều cần nhớ từ ví dụ này:
- **Thứ tự code = thứ tự dòng kết quả.** Máy làm dòng 1 trước, rồi dòng 2, dòng 3, dòng 4. Muốn đổi thứ tự in ra, bạn đổi thứ tự các dòng code.
- **`Console.WriteLine();`** (để trống trong ngoặc, không có nháy) in ra **một dòng trống**. Dùng nó để tách các đoạn chữ cho dễ nhìn.

Bấm **Bước tiếp** để tự thấy máy làm từng dòng một, và chữ hiện ra trên màn hình đúng lúc nào:

:::chay In bốn dòng, từ trên xuống
Console.WriteLine("Mot");
Console.WriteLine("Hai");
Console.WriteLine();
Console.WriteLine("Ba");
:::

## 4. Vì sao gọi là "WriteLine"?
`WriteLine` làm hai việc: **in chữ**, rồi **xuống dòng**. Giống như bạn gõ một dòng chữ trong Word rồi nhấn **Enter**: lần gõ sau sẽ bắt đầu ở đầu dòng mới.

:::fig Hình 4. Sau mỗi lần WriteLine, vị trí viết nhảy xuống đầu dòng mới
{{cursor}}
:::

Vì vậy, dù chữ dài hay ngắn, mỗi lệnh `WriteLine` đều cho ra **một dòng riêng**. Ở bài sau ("Write và WriteLine") bạn sẽ học lệnh `Write`: in chữ mà **không** xuống dòng.

## 5. Chữ trong nháy kép được in y nguyên
Máy không "hiểu" chữ bạn đặt trong nháy kép. Nó chỉ chép y nguyên từng ký tự ra màn hình, kể cả khoảng trắng.
```csharp
Console.WriteLine("Xin chao");
Console.WriteLine("   Xin chao");      // 3 khoang trang o dau
Console.WriteLine("XIN    CHAO !!!");
```
:::reveal Xem kết quả
```text
Xin chao
   Xin chao
XIN    CHAO !!!
```
Khoảng trắng ở đầu dòng 2 được giữ nguyên, nên dòng đó bị **thụt vào**. Bạn có thể dùng cách này để in danh sách thụt lề cho đẹp.
:::

Thử so sánh hai lệnh này, chỉ khác nhau ở dấu nháy:

:::fig Hình 5. Có nháy kép là chữ, không có nháy kép là phép tính
{{quote}}
:::

Có nháy kép thì `5 + 3` chỉ là 5 ký tự để in ra. Bỏ nháy kép đi thì máy hiểu đó là **phép cộng**, tính ra `8` rồi mới in. Bạn sẽ dùng điều này nhiều ở Level 3. Trong Level 1, cứ nhớ: **muốn in chữ thì luôn đặt chữ trong nháy kép**.

## 6. Chú thích: dòng ghi chú cho người đọc
Dòng bắt đầu bằng hai dấu gạch chéo `//` gọi là **chú thích**. Máy **bỏ qua** hoàn toàn, không in ra, không chạy.
```csharp
// In loi chao
Console.WriteLine("Xin chao");
// Console.WriteLine("Dong nay bi tat");
Console.WriteLine("Tam biet");   // chu thich cung dat duoc o cuoi dong
```
:::reveal Xem kết quả
```text
Xin chao
Tam biet
```
Dòng thứ 3 có `//` ở đầu nên bị "tắt", máy không in `Dong nay bi tat`.
:::

Chú thích có hai công dụng:
- **Ghi chú** cho bản thân: đoạn code này để làm gì.
- **Tắt tạm** một dòng code mà không cần xóa. Trong Rider, đặt con trỏ vào dòng đó rồi bấm **Ctrl + /** để bật hoặc tắt chú thích nhanh.

## Lỗi hay gặp
Rider gạch chân **đỏ** dưới chỗ sai, và chương trình **không chạy được** cho tới khi bạn sửa xong. Rê chuột lên chỗ gạch đỏ để đọc thông báo. Thông báo bằng tiếng Anh, phần dưới đây dịch giúp bạn những lỗi hay gặp nhất. Mỗi lỗi có một khung so sánh: **kéo thanh ở giữa** qua lại để xem bản sai (bên trái) và bản đã sửa (bên phải).

### 1. Quên dấu `;` ở cuối
:::doi Quên dấu ; ở cuối lệnh
Console.WriteLine("Xin chao")[[ ]]
LOI: ; expected
---
Console.WriteLine("Xin chao")[[;]]
KQ: Xin chao
:::
Rider báo: `; expected`, nghĩa là "đáng lẽ phải có dấu `;` ở đây".

### 2. Viết sai chữ hoa, chữ thường
C# **phân biệt chữ hoa và chữ thường**. Với máy, `console` và `Console` là hai tên khác nhau.
:::doi console viết thường
[[console]].WriteLine("Xin chao");
LOI: The name 'console' does not exist in the current context
---
[[Console]].WriteLine("Xin chao");
KQ: Xin chao
:::
- `console` viết thường, Rider báo: `The name 'console' does not exist in the current context`, nghĩa là "không có cái tên nào là 'console' cả".
- `writeline` viết thường (ví dụ `Console.writeline(...)`), Rider báo: `'Console' does not contain a definition for 'writeline'`, nghĩa là "Console không có lệnh nào tên 'writeline'".

Chữ **bên trong** nháy kép thì hoa hay thường đều được, máy in đúng như bạn viết.

### 3. Thiếu dấu nháy đóng
:::doi Thiếu dấu nháy đóng
Console.WriteLine("Xin chao[[);]]
LOI: Newline in constant
---
Console.WriteLine("Xin chao[["]]);
KQ: Xin chao
:::
Rider báo: `Newline in constant`, nghĩa là "chữ trong nháy bị kéo tới hết dòng mà chưa thấy nháy đóng". Lỗi này thường kéo theo vài lỗi khác cùng lúc (như `; expected`, `) expected`). Sửa xong dấu nháy thì các lỗi kia cũng tự hết.

### 4. Quên dấu nháy kép
:::doi Chữ không nằm trong nháy kép
Console.WriteLine([[Xin chao]]);
LOI: Syntax error, ',' expected
---
Console.WriteLine([["Xin chao"]]);
KQ: Xin chao
:::
Không có nháy kép, máy tưởng `Xin` và `chao` là tên của thứ gì đó trong code, nên báo lỗi (thường là `Syntax error, ',' expected`). Chữ muốn in ra phải nằm trong `" "`.

### 5. Dấu nháy cong (khi sao chép từ Word, Zalo, Messenger)
:::doi Nháy cong và nháy thẳng
Console.WriteLine([[“]]Xin chao[[”]]);
LOI: Unexpected character '“'
---
Console.WriteLine([["]]Xin chao[["]]);
KQ: Xin chao
:::
Nhìn rất giống nhau, nhưng `“ ”` là dấu nháy **cong** của văn bản thường, còn code cần dấu nháy **thẳng** `" "`. Rider báo: `Unexpected character '“'`, nghĩa là "gặp một ký tự lạ". Cách sửa: xóa hai dấu nháy đó và tự gõ lại bằng bàn phím.

### 6. Thiếu dấu đóng ngoặc
:::doi Thiếu dấu đóng ngoặc
Console.WriteLine("Xin chao"[[;]]
LOI: ) expected
---
Console.WriteLine("Xin chao"[[)]];
KQ: Xin chao
:::
Rider báo: `) expected`, nghĩa là "đáng lẽ phải có dấu `)` ở đây".

:::key Mẹo kiểm tra khi Rider báo đỏ
Đọc lại dòng bị gạch đỏ, kiểm tra lần lượt 4 thứ: **(1)** đủ cặp nháy kép `" "` thẳng, **(2)** đủ cặp ngoặc `( )`, **(3)** có dấu `;` ở cuối, **(4)** `Console` và `WriteLine` viết hoa đúng chỗ. Hầu hết lỗi ở Level 1 nằm ở 4 chỗ này.
:::

## Tóm tắt bài học
| Viết | Ý nghĩa |
|---|---|
| `Console.WriteLine("abc");` | In `abc` rồi xuống dòng |
| `Console.WriteLine();` | In một dòng trống |
| `// ghi chu` | Chú thích, máy bỏ qua |

- Máy làm từng dòng **từ trên xuống**. Thứ tự code = thứ tự dòng kết quả.
- Mỗi lệnh `WriteLine` cho ra **một dòng**.
- Chỉ chữ trong **nháy kép** được in ra, in **y nguyên**, kể cả khoảng trắng.
- Mỗi câu lệnh kết thúc bằng `;`. Viết đúng chữ hoa: `Console.WriteLine`.

## Tự kiểm tra
Tự trả lời trước, rồi mới mở đáp án.

:::reveal Câu 1. Muốn in 3 dòng chữ, cần ít nhất mấy lệnh Console.WriteLine?
**3 lệnh**, mỗi lệnh in một dòng. (Ở bài "Ký tự đặc biệt trong chuỗi" bạn sẽ học cách in nhiều dòng bằng một lệnh, nhưng lúc này cứ một lệnh một dòng.)
:::

:::reveal Câu 2. Lệnh `Console.WriteLine("Toi ten la An");` in ra gì?
```text
Toi ten la An
```
Chỉ phần nằm giữa hai dấu nháy được in ra, không có dấu nháy.
:::

:::reveal Câu 3. Dòng `Console.Writeline("Hello");` sai ở đâu?
Chữ `l` trong `Writeline` phải viết hoa: `WriteLine`. C# phân biệt chữ hoa và chữ thường.
:::

:::reveal Câu 4. Code có 4 dòng: in A, in B (nhưng dòng này có // ở đầu), in dòng trống, in C. Kết quả có mấy dòng?
**3 dòng**: `A`, một dòng trống, rồi `C`. Dòng có `//` ở đầu là chú thích nên không chạy.
:::

## Thử thay đổi trong Rider
1. Gõ lại ví dụ "Mot, Hai, Ba" ở phần 3. Đổi chỗ dòng `"Mot"` và `"Hai"`, đoán kết quả, rồi chạy lại.
2. Xóa dấu `;` ở một dòng rồi chạy: đọc thông báo lỗi Rider hiện ra, sau đó sửa lại.
3. Đổi `Console` thành `console` (viết thường): xem Rider gạch đỏ chỗ nào, rê chuột để đọc lỗi.
4. Thêm 3 khoảng trắng vào đầu chữ trong một dòng, chạy lại để thấy dòng đó thụt vào.
5. Đặt con trỏ vào một dòng, bấm **Ctrl + /** hai lần: lần đầu dòng bị tắt, lần sau bật lại.
