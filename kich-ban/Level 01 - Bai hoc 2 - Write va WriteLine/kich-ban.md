# Kịch bản video mẫu – Write và WriteLine

Bản chính thức (có thể đã được sửa): Claude Doc "Kịch bản video mẫu – Write và WriteLine". File này là bản để Claude Code đọc khi dựng video.

## Thông tin chung

Video bài giảng cho bài học "Write và WriteLine — cùng dòng hay xuống dòng" (Level 1, bài 2 trong dashboard Luyện C#), dài khoảng 14 phút, gồm 12 cảnh, dạy theo đúng nhịp một buổi học trên lớp: nhắc bài cũ → nêu vấn đề → giảng → cho học viên đoán → giải thích → thử sửa → lỗi hay gặp → làm mẫu → giao bài.

| Mục | Nội dung |
|---|---|
| Bài học | Level 1 · Write và WriteLine (mã bài học `t1b` trong dashboard) |
| Người xem | Người chưa từng lập trình, đã xem video "Console.WriteLine — in một dòng" |
| Mục tiêu sau video | Tự chọn đúng `Write` hoặc `WriteLine` để in chữ cùng dòng hoặc xuống dòng; tự sửa được lỗi chữ dính nhau và chữ rơi xuống dòng |
| Thời lượng ước tính | 13 phút 50 giây (khoảng 140 từ/phút, cộng các khoảng dừng để học viên suy nghĩ) |
| Khung hình | 16:9, 1920×1080, xem trên máy tính hoặc YouTube |
| Giọng | Giọng AI tiếng Việt, tốc độ chậm vừa, như giáo viên đang giảng; xưng "mình – bạn" |
| Chữ trên màn hình | Tiếng Việt có dấu; mọi đoạn code và output đều không dấu, giống hệt trong dashboard |
| Phong cách đề xuất | Nền sáng, chữ đen, một màu nhấn vàng (giống dashboard), code đặt trong khung tối kiểu cửa sổ Rider |
| Bài tập cuối video | Bài 1.3 "Nhãn gian hàng" và 3 bài về nhà 1.7, 1.8, 1.9. Video chỉ nêu đề, không gợi ý, không giải; lời giải xem ở nút Bài giải trên dashboard |

**Quy ước trong kịch bản**

- **Màn hình**: những gì hiện trên video.
- **Lời thoại**: câu giọng AI đọc nguyên văn. Phần trong ngoặc vuông như `[dừng 5 giây]` là chỉ dẫn, không đọc.
- **Hiệu ứng**: chuyển động gợi ý cho người dựng (motion-studio).
- Mốc thời gian là ước tính; mỗi cảnh co giãn theo độ dài file giọng `voice/canh-NN.mp3`.

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo chữ "Luyện C#" hiện giữa màn hình, bên dưới là dòng "Level 1 · Bài 2" và tiêu đề lớn "Write và WriteLine". Sau đó tiêu đề thu nhỏ lên góc trái, hiện 2 gạch đầu dòng mục tiêu:

- In hai đoạn chữ trên cùng một dòng
- Chủ động cho chữ xuống dòng khi cần

**Lời thoại:**

> Chào bạn, mừng bạn quay lại với Luyện C#. Đây là bài thứ hai của Level 1. Ở bài trước, bạn đã biết cách in một dòng chữ ra màn hình. Hôm nay mình sẽ học cách kiểm soát chính xác chữ nằm ở dòng nào: khi nào hai đoạn chữ đứng cạnh nhau trên cùng một dòng, và khi nào chúng tách ra hai dòng. Cuối bài, bạn sẽ tự làm một bài tập nhỏ với kiến thức này.

**Hiệu ứng:** Logo mờ dần vào, tiêu đề trượt lên. Hai mục tiêu hiện lần lượt đúng lúc giọng đọc tới.

### Cảnh 2 · Nhắc lại bài trước (00:35 – 01:50)

**Màn hình:** Khung code bên trái, khung kết quả bên phải.

```csharp
Console.WriteLine("Mot");
Console.WriteLine("Hai");
```

```text
Mot
Hai
```

**Lời thoại:**

> Trước hết, mình nhắc lại bài trước một chút. Trên màn hình là hai lệnh Console chấm WriteLine. Mình đọc kỹ từng phần của một lệnh nhé.
>
> Chữ Console là cửa sổ chữ nơi chương trình hiện kết quả. Dấu chấm nghĩa là "của": ta đang dùng một chức năng của Console. WriteLine là tên chức năng đó, nghĩa là viết ra một dòng. Phần trong cặp ngoặc tròn là thứ cần in, và vì đó là chữ nên phải đặt trong cặp dấu nháy kép. Cuối cùng là dấu chấm phẩy, giống dấu chấm kết thúc một câu.
>
> Máy chạy từ trên xuống dưới, mỗi lần một lệnh. Lệnh thứ nhất in chữ "Một" rồi xuống dòng, lệnh thứ hai in chữ "Hai" rồi xuống dòng. Vì vậy "Một" nằm ở dòng thứ nhất, "Hai" nằm ở dòng thứ hai. Bạn có thể nhớ đơn giản: có bao nhiêu lệnh WriteLine thì có bấy nhiêu dòng.

**Hiệu ứng:** Lệnh đầu tiên tách thành 5 mảnh có nhãn: `Console` (cửa sổ), dấu chấm (của), `WriteLine` (viết một dòng), `("Mot")` (thứ cần in), dấu chấm phẩy (hết lệnh). Mỗi mảnh sáng lên đúng lúc giọng đọc tới rồi ghép lại. Sau đó từng dòng code sáng lên và dòng kết quả tương ứng hiện ra bên phải, nối bằng một mũi tên mảnh.

### Cảnh 3 · Đặt vấn đề (01:50 – 02:35)

**Màn hình:** Một thẻ tên mẫu, giống nhãn dán ở quầy hàng:

```text
Ma A01
```

Bên dưới là câu hỏi: "Phần `Ma` và phần `A01` đến từ hai nơi khác nhau. Làm sao ghép lại trên cùng một dòng?"

**Lời thoại:**

> Bây giờ giả sử bạn cần in một nhãn như thế này: chữ "Mã", một khoảng trắng, rồi mã số "A không một". Trong thực tế, phần nhãn và phần mã số thường được in bằng hai lệnh riêng, vì mã số có thể thay đổi. Nếu dùng hai lệnh WriteLine như bài trước, điều gì sẽ xảy ra? Đúng vậy, chúng sẽ bị tách thành hai dòng. Vậy mình cần một lệnh in mà không xuống dòng.

**Hiệu ứng:** Thử hai lệnh WriteLine trên màn hình: kết quả hiện hai dòng "Ma" và "A01", có dấu gạch chéo đỏ nhỏ bên cạnh.

### Cảnh 4 · Giới thiệu Write và hình ảnh cây bút (02:35 – 04:05)

**Màn hình:** Một trang giấy kẻ dòng, có một "cây bút" (con trỏ nhấp nháy màu vàng) đứng ở đầu dòng 1. Hai cột so sánh:

| Lệnh | In chữ | Sau đó cây bút ở đâu |
|---|---|---|
| `Console.Write("...")` | Có | Ngay sau chữ vừa in, cùng dòng |
| `Console.WriteLine("...")` | Có | Đầu dòng kế tiếp |

**Lời thoại:**

> Cách dễ nhớ nhất là tưởng tượng cửa sổ console là một trang giấy, và máy tính cầm một cây bút. Mỗi lệnh in sẽ viết chữ tại đúng chỗ cây bút đang đứng. Write và WriteLine viết chữ giống hệt nhau, cách gõ cũng giống hệt nhau. Điểm khác duy nhất là: viết xong thì cây bút đi đâu.
>
> Với lệnh Console chấm Write, viết xong, cây bút dừng ngay sau chữ cuối cùng vừa viết, vẫn trên dòng đó. Lệnh in tiếp theo sẽ viết nối vào cùng dòng.
>
> Còn với WriteLine, phần "Line" ở cuối nghĩa là "dòng". Viết xong, cây bút xuống đầu dòng mới. Lệnh in tiếp theo sẽ bắt đầu ở dòng dưới.
>
> Nếu bạn từng gõ văn bản trên máy tính thì sẽ thấy rất quen: Write giống như gõ chữ mà không bấm phím Enter, còn WriteLine giống như gõ chữ rồi bấm Enter một cái.

**Hiệu ứng:** Minh họa song song: bên trái, cây bút viết "Xin " rồi đứng yên sau dấu cách (nhãn "Write"); bên phải, cây bút viết "Xin" rồi nhảy xuống đầu dòng 2 (nhãn "WriteLine"). Chữ "Line" trong WriteLine được tô vàng khi giọng đọc tới. Cuối cảnh, cạnh nhãn WriteLine hiện biểu tượng phím Enter; cạnh nhãn Write là phím Enter bị gạch mờ.

### Cảnh 5 · Đoán trước (04:05 – 04:55)

**Màn hình:** Chỉ có khung code, khung kết quả để trống với dấu hỏi. Đồng hồ đếm ngược 5 giây ở góc.

```csharp
Console.Write("Xin ");
Console.WriteLine("chao");
Console.WriteLine("An");
```

**Lời thoại:**

> Giờ đến lượt bạn. Nhìn ba dòng code này và đoán xem: ba từ "Xin", "chào" và "An" sẽ nằm trên mấy dòng? Từ nào đi cùng từ nào? Bạn hãy tạm dừng video, viết câu trả lời ra giấy, rồi bấm xem tiếp. `[dừng 5 giây]`

**Hiệu ứng:** Khi đếm ngược, cây bút vàng nhấp nháy ở đầu khung kết quả.

### Cảnh 6 · Giải thích từng dòng (04:55 – 06:35)

**Màn hình:** Cùng khung code cảnh 5. Khung kết quả hiện dần theo từng lệnh, cây bút di chuyển theo:

```text
Xin chao
An
```

**Lời thoại:**

> Mình cùng chạy từng dòng nhé, và sau mỗi dòng mình sẽ hỏi: cây bút đang ở đâu.
>
> Dòng một là lệnh Write, in chữ "Xin" kèm một khoảng trắng. Vì là Write nên cây bút dừng ngay sau khoảng trắng đó, vẫn trên dòng thứ nhất.
>
> Dòng hai là WriteLine, in chữ "chào". Chữ "chào" được viết đúng chỗ cây bút đang đứng, nên nó nối vào sau chữ "Xin", thành "Xin chào". Vì là WriteLine, viết xong cây bút xuống đầu dòng thứ hai.
>
> Dòng ba cũng là WriteLine, in chữ "An" ở đầu dòng thứ hai, rồi cây bút lại xuống đầu dòng thứ ba. Dòng thứ ba này trống, nên trên màn hình bạn không thấy gì.
>
> Vậy kết quả là hai dòng: "Xin chào", rồi "An". Nếu bạn đoán đúng, chúc mừng bạn. Nếu chưa đúng cũng không sao, hãy nhớ câu hỏi then chốt: viết xong, cây bút đi đâu?

**Hiệu ứng:** Dòng code đang giảng sáng lên, các dòng khác mờ đi. Khoảng trắng sau chữ "Xin" được đánh dấu bằng một ô vàng nhỏ để người xem thấy nó tồn tại. Cạnh khung kết quả có nhãn nhỏ "Bút đang ở: dòng 1 / dòng 2 / dòng 3", cập nhật sau mỗi lệnh.

### Cảnh 7 · Khoảng trắng quan trọng thế nào (06:35 – 07:50)

**Màn hình:** Ba phiên bản đặt cạnh nhau.

```csharp
// Ban A
Console.Write("Xin ");
Console.WriteLine("chao");
// Ban B
Console.Write("Xin");
Console.WriteLine("chao");
// Ban C
Console.Write("Xin");
Console.WriteLine(" chao");
```

Kết quả: bản A `Xin chao`, bản B `Xinchao`, bản C `Xin chao`.

**Lời thoại:**

> Có một chi tiết rất nhỏ mà người mới hay quên: khoảng trắng. Máy in y nguyên những gì nằm trong dấu nháy kép, không tự thêm khoảng trắng giúp bạn.
>
> Ở bản A, sau chữ "Xin" có một dấu cách nằm bên trong nháy kép, nên hai từ tách nhau. Ở bản B không có, nên hai từ dính liền thành "Xinchào". Bản C cho kết quả giống bản A, vì dấu cách được đặt ở đầu chữ "chào". Nghĩa là dấu cách nằm ở cuối chuỗi trước hay đầu chuỗi sau đều được, miễn là nằm bên trong dấu nháy kép.
>
> Còn khoảng trắng nằm ngoài nháy kép, ví dụ giữa dấu ngoặc và dấu nháy, thì máy bỏ qua, không in ra.

**Hiệu ứng:** Ba bản lần lượt hiện. Phóng to vào `"Xin "`, `"Xin"` và `" chao"`, khoảng trắng hiện thành một ô vàng có chú thích "dấu cách". Kết quả bản B rung nhẹ khi hiện "Xinchao". Cuối cảnh hiện thêm ví dụ `Console.Write( "Xin" );`, các khoảng trắng ngoài nháy kép được gạch mờ, chú thích "không in".

### Cảnh 8 · Thử thay đổi (07:50 – 08:50)

**Màn hình:** Code cảnh 5, lệnh đầu tiên đổi từ `Write` thành `WriteLine`, chữ "Line" tô vàng.

```csharp
Console.WriteLine("Xin ");
Console.WriteLine("chao");
Console.WriteLine("An");
```

Kết quả hiện sau 3 giây:

```text
Xin
chao
An
```

**Lời thoại:**

> Bây giờ mình thử thay đổi một chỗ duy nhất: đổi lệnh đầu tiên từ Write thành WriteLine. Trước khi xem kết quả, bạn thử đoán: chữ "chào" sẽ nằm ở đâu? `[dừng 3 giây]` Vì lệnh đầu giờ là WriteLine, viết xong chữ "Xin" thì cây bút xuống dòng. Chữ "chào" rơi xuống dòng hai, chữ "An" xuống dòng ba. Chỉ đổi bốn ký tự, kết quả từ hai dòng thành ba dòng. Khi tự luyện, bạn hãy tập thói quen này: sửa một chỗ, đoán trước, rồi mới chạy để kiểm tra.

**Hiệu ứng:** Chữ "Line" gõ thêm vào từng ký tự như đang gõ phím. Cây bút trong khung kết quả nhảy xuống dòng ngay sau chữ "Xin".

### Cảnh 9 · Ba lỗi hay gặp (08:50 – 09:40)

**Màn hình:** Ba thẻ xếp hàng ngang, mỗi thẻ có triệu chứng và cách kiểm tra.

| Triệu chứng | Kiểm tra chỗ nào |
|---|---|
| Hai từ dính nhau | Khoảng trắng bên trong dấu nháy kép |
| Một chữ rơi xuống dòng sau | Lệnh ngay trước nó là Write hay WriteLine |
| Rider gạch đỏ, không chạy | Cặp nháy kép, cặp ngoặc, dấu chấm phẩy, chữ hoa |

**Lời thoại:**

> Trước khi làm bài, mình tổng kết ba lỗi hay gặp nhất. Thứ nhất, hai từ dính vào nhau: hãy kiểm tra khoảng trắng bên trong dấu nháy kép. Thứ hai, một chữ bị rơi xuống dòng dưới: hãy nhìn lệnh ngay trước nó, xem đó là Write hay WriteLine. Thứ ba, Rider gạch đỏ và không cho chạy: thường là thiếu một dấu nháy, thiếu dấu ngoặc, thiếu dấu chấm phẩy ở cuối, hoặc viết thường chữ C trong từ Console.

**Hiệu ứng:** Mỗi thẻ lật ra đúng lúc giọng đọc tới; thẻ đang nói có viền vàng.

### Cảnh 10 · Làm mẫu trong Rider (09:40 – 12:30)

**Màn hình:** Mô phỏng cửa sổ Rider giống thật, đi qua 6 bước, mỗi bước có nhãn "Bước N/6" ở góc:

1. Cửa sổ Rider với project HocCSharp. Bên trái là khung danh sách file, file `Program.cs` được tô sáng rồi nhấp đúp để mở.
2. Khung soạn code ở giữa còn code cũ: bấm Ctrl + A (chọn tất cả), rồi Delete.
3. Gõ `Console.` thì Rider hiện danh sách gợi ý; gõ thêm `Wri`, danh sách còn `Write` và `WriteLine`; chọn `Write`, bấm Enter. Gõ `(`, Rider tự thêm `)`; gõ `"`, Rider tự thêm nháy đóng. Gõ `Xin ` (có dấu cách), bấm End ra cuối dòng, gõ `;`.
4. Enter xuống dòng, gõ tiếp hai lệnh WriteLine còn lại.
5. Bấm nút tam giác xanh trên thanh công cụ (hoặc Shift + F10). Khung Run mở ở dưới, hiện kết quả và dòng `Process finished with exit code 0.`
6. Cố ý xóa dấu chấm phẩy cuối dòng 2: Rider gạch đỏ chỗ thiếu; rê chuột vào hiện thông báo `; expected`. Gõ lại dấu chấm phẩy, gạch đỏ biến mất.

**Lời thoại:**

> Bây giờ mình làm lại toàn bộ trong Rider, từng bước một, để bạn làm theo được ngay.
>
> Bước một: mở Rider và mở project Học C Sharp bạn đã tạo ở bài bắt đầu. Bên trái là khung danh sách file. Bạn nhấp đúp vào file Program chấm xi ét để mở nó ra.
>
> Bước hai: khung lớn ở giữa là nơi viết code. Nếu trong đó còn code cũ, bấm Control cộng A để chọn tất cả, rồi bấm Delete để xóa.
>
> Bước ba: gõ chữ Console rồi gõ dấu chấm. Ngay lúc đó Rider hiện ra một danh sách gợi ý. Bạn gõ tiếp ba chữ W, R, I, danh sách chỉ còn lại Write và WriteLine. Dùng phím mũi tên chọn Write rồi bấm Enter. Tiếp theo gõ dấu ngoặc mở: Rider tự thêm dấu ngoặc đóng cho bạn. Gõ dấu nháy kép: Rider cũng tự thêm dấu nháy đóng. Bạn gõ chữ "Xin" và một dấu cách, bấm phím End để đưa con trỏ ra cuối dòng, rồi gõ dấu chấm phẩy.
>
> Bước bốn: bấm Enter để xuống dòng, rồi gõ tiếp hai lệnh WriteLine còn lại theo cách tương tự.
>
> Bước năm: bấm nút tam giác xanh trên thanh công cụ, hoặc phím tắt Shift cộng F10. Khung Run mở ra ở phía dưới và hiện kết quả. Dòng cuối "Process finished with exit code 0" là Rider tự thêm vào, nghĩa là chương trình đã chạy xong bình thường; nó không phải do code của bạn in ra.
>
> Bước sáu: mình thử cố ý làm sai để bạn biết Rider báo lỗi thế nào. Mình xóa dấu chấm phẩy ở cuối dòng hai. Rider lập tức gạch một đường đỏ ở chỗ thiếu. Rê chuột vào đường gạch, Rider ghi "chấm phẩy expected", nghĩa là đang thiếu dấu chấm phẩy. Gõ lại dấu chấm phẩy, đường gạch đỏ biến mất. Mỗi khi thấy gạch đỏ, bạn cứ rê chuột vào để đọc lời nhắc trước khi chạy.

**Hiệu ứng:** Mỗi bước có nhãn "Bước N/6" ở góc. Phóng to vào vùng đang thao tác: danh sách file, danh sách gợi ý, nút Run, đường gạch đỏ. Con trỏ chuột di chuyển chậm, có vòng tròn vàng mỗi lần nhấp. Phím tắt hiện thành biểu tượng phím trên màn hình (Ctrl + A, Delete, Enter, End, Shift + F10). Gõ code theo tốc độ người thật, đúng nhịp giọng đọc.

### Cảnh 11 · Bài tập: Nhãn gian hàng (12:30 – 13:15)

**Màn hình:** Đề bài 1.3 và kết quả cần đạt.

```text
Ma A01
Da nhan
```

Yêu cầu: dùng **hai** lệnh riêng để in `Ma` và `A01` trên cùng một dòng, lệnh thứ ba in `Da nhan` ở dòng kế tiếp.

Cuối cảnh: màn "Tạm dừng và tự làm", bên dưới ghi "Lời giải: nút Bài giải của bài 1.3 trên dashboard".

**Lời thoại:**

> Giờ đến bài tập. Bạn còn nhớ cái nhãn ở đầu bài chứ? Hãy dùng hai lệnh riêng để in chữ "Mã" và mã số "A không một" trên cùng một dòng, cách nhau một khoảng trắng. Sau đó dùng lệnh thứ ba để in chữ "Đã nhận" ở dòng tiếp theo.
>
> Video sẽ không giải bài này. Bạn hãy tạm dừng video, mở Rider và tự làm. Nếu cần xem lời giải, hãy mở bài 1.3 trên dashboard và bấm nút Bài giải ngay bên cạnh bài, không cần xem lại video.

**Hiệu ứng:** Đề bài giữ yên trên màn hình; không hiện gợi ý hay code lời giải. Cuối cảnh hiện nhãn "Tạm dừng và tự làm" kèm biểu tượng nút tạm dừng.

### Cảnh 12 · Tổng kết và giao bài về nhà (13:15 – 13:50)

**Màn hình:** Thẻ tóm tắt hai dòng:

- `Write`: in, cây bút ở lại cùng dòng
- `WriteLine`: in, cây bút xuống dòng mới

Bên dưới: "Bài về nhà: 1.7 Đọc code · 1.8 Danh thiếp · 1.9 Sửa lỗi chữ bị dính".

**Lời thoại:**

> Tóm lại bài hôm nay chỉ có một ý: Write in xong thì ở lại cùng dòng, WriteLine in xong thì xuống dòng. Khi kết quả khác mong đợi, hãy tự hỏi: viết xong, cây bút đi đâu, và khoảng trắng nằm ở đâu.
>
> Sau khi làm bài 1.3, bạn mở tab Bài về nhà để làm ba bài 1.7, 1.8 và 1.9. Phần này không có trợ giúp sẵn, nên hãy tự làm trước. Nếu thật sự bí, nút Bài giải vẫn ở đó, nhưng bài đó sẽ được tính 0 điểm. Hẹn gặp bạn ở bài sau: ký tự đặc biệt trong chuỗi.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây cuối để người xem chụp lại; logo "Luyện C#" mờ dần.

## Hướng dẫn phát âm cho giọng AI

| Chữ trên màn hình | Nên để giọng đọc là | Ghi chú |
|---|---|---|
| C# | Xi sáp | Tên ngôn ngữ |
| Console | Con xôn | |
| Write | Rai | |
| WriteLine | Rai lai | Nhấn vào "lai" khi giảng sự khác biệt |
| Program.cs | Prô gram chấm xi ét | |
| Rider | Rai đờ | Tên phần mềm |
| Run | Ran | |
| Shift + F10 | Shíp cộng ép mười | |
| A01 | A không một | |
| Process finished with exit code 0 | Prô xet phi nis đ quít éc xit côt dê rô | Hoặc chỉ nói "dòng thông báo kết thúc của Rider" |
| Ctrl + A | Con trôn cộng A | |
| Delete | Đi lít | Tên phím |
| Enter | En tơ | Tên phím |
| End | En | Tên phím |
| ; expected | Chấm phẩy ích xpéc tịt | Thông báo lỗi thiếu dấu chấm phẩy |

**Thiết lập giọng đề xuất**

- Tốc độ 0,9× so với mặc định: người mới cần thời gian nhìn code trong lúc nghe.
- Ngắt 0,5 giây sau mỗi đoạn trong lời thoại (mỗi đoạn bắt đầu bằng `>` trong kịch bản là một đoạn).
- Các chỗ `[dừng N giây]` là khoảng lặng thật trong file âm thanh, không phải chữ để đọc.
- Xuất mỗi cảnh thành một file riêng (`canh-01.mp3` … `canh-12.mp3`).

## Quy tắc chung đã chốt (áp dụng cho mọi bài)

- **Nhịp bài giảng:** nhắc bài cũ → vấn đề → giảng → đoán → giải thích → thử sửa → lỗi hay gặp → làm mẫu → bài tập → tổng kết.
- **Giảng kỹ:** tách từng phần của lệnh ra giải thích; sau mỗi bước nói rõ máy đang làm gì; có ví dụ đời thường; chấp nhận video dài hơn.
- **Xưng hô:** "mình – bạn".
- **Cảnh làm mẫu:** mô phỏng Rider, đi từng bước có đánh số, phóng to chỗ đang thao tác, hiện phím tắt trên màn hình, có một lần cố ý làm sai để xem Rider báo lỗi.
- **Bài tập cuối video:** chỉ nêu đề và kết quả cần đạt, không gợi ý, không giải. Lời giải nằm ở nút Bài giải trên dashboard.
