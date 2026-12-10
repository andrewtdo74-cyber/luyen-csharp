# Kịch bản video – Level 0 · Bài học 1: Chương trình là gì?

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 0 · Chương trình là gì? (mã `s0a`) |
| Người xem | Người chưa từng lập trình, chưa cài gì |
| Mục tiêu sau video | Hiểu chương trình là danh sách chỉ dẫn; chạy là máy làm lần lượt từ trên xuống; đọc được 4 phần của một lệnh in chữ |
| Thời lượng ước tính | khoảng 12 phút |
| Bài tập cuối video | Bài tập 0.1 "Chạy chương trình là gì?" (câu hỏi trắc nghiệm) |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:40)

**Màn hình:** Logo chữ "Luyện C#", dòng "Level 0 · Bài 1", tiêu đề lớn "Chương trình là gì?". Sau đó hiện 3 mục tiêu:

- Chương trình là gì
- "Chạy chương trình" nghĩa là gì
- Đọc hiểu một dòng code đầu tiên

**Lời thoại:**

> Chào bạn, mừng bạn đến với Luyện C#. Đây là video đầu tiên của cả khóa học, nên mình sẽ bắt đầu từ con số không: bạn không cần biết gì về máy tính hay lập trình cả.
>
> Hôm nay mình chưa cài phần mềm nào. Mình chỉ làm rõ ba điều: chương trình là gì, chạy chương trình nghĩa là gì, và đọc hiểu một dòng code đầu tiên. Hiểu được ba điều này, các bài sau sẽ dễ hơn rất nhiều.

**Hiệu ứng:** Logo mờ dần vào, tiêu đề trượt lên góc trái, ba mục tiêu hiện lần lượt theo giọng đọc.

### Cảnh 2 · Bắt đầu từ thứ quen thuộc (00:40 – 01:50)

**Màn hình:** Một tờ công thức nấu mì gói, 4 bước đánh số:

1. Đun sôi 400 ml nước
2. Cho mì vào
3. Chờ 3 phút
4. Cho gói gia vị vào, trộn đều

**Lời thoại:**

> Trước khi nói về máy tính, mình nhìn một thứ rất quen: công thức nấu mì gói. Công thức có bốn bước, đánh số rõ ràng. Người nấu làm bước một trước, rồi bước hai, bước ba, bước bốn. Không ai cho gia vị vào trước khi đun nước cả.
>
> Công thức này có hai đặc điểm. Thứ nhất, nó là một danh sách chỉ dẫn. Thứ hai, người nấu làm lần lượt từng chỉ dẫn theo đúng thứ tự từ trên xuống. Bạn hãy giữ hình ảnh này trong đầu, vì chương trình máy tính cũng giống hệt như vậy.

**Hiệu ứng:** Bốn bước hiện lần lượt; một bàn tay chỉ vào từng bước theo thứ tự khi giọng đọc tới "làm bước một trước".

### Cảnh 3 · Đặt vấn đề (01:50 – 02:35)

**Màn hình:** Một người nhìn vào máy tính, bong bóng suy nghĩ: "Làm sao để máy tính làm việc mình muốn?"

**Lời thoại:**

> Máy tính rất nhanh, nhưng nó không tự biết phải làm gì. Nó không hiểu khi bạn nói "in giúp mình một lời chào". Muốn máy làm một việc, mình phải đưa cho nó một danh sách chỉ dẫn thật rõ ràng, viết bằng một thứ ngôn ngữ mà nó hiểu. Danh sách chỉ dẫn đó chính là chương trình, và ngôn ngữ mình học trong khóa này là C Sharp.

**Hiệu ứng:** Bong bóng suy nghĩ biến thành một tờ giấy ghi các dòng chỉ dẫn, rồi tờ giấy bay vào màn hình máy tính.

### Cảnh 4 · Chương trình và chạy chương trình (02:35 – 04:00)

**Màn hình:** Hai thẻ định nghĩa đặt cạnh nhau:

| Từ | Nghĩa |
|---|---|
| Chương trình | Danh sách chỉ dẫn viết cho máy tính |
| Chạy chương trình | Yêu cầu máy làm lần lượt các chỉ dẫn, từ trên xuống dưới |

Bên dưới là chương trình 2 dòng:

```csharp
Console.WriteLine("Xin chao!");
Console.WriteLine("Toi dang hoc C#");
```

**Lời thoại:**

> Giờ mình định nghĩa cho rõ. Chương trình là danh sách chỉ dẫn viết cho máy tính. Mỗi dòng như trên màn hình là một chỉ dẫn.
>
> Chạy chương trình là yêu cầu máy thực hiện các chỉ dẫn đó, lần lượt từ dòng đầu tiên xuống dòng cuối cùng. Giống như người nấu mì đọc công thức từ bước một tới bước bốn.
>
> Chương trình trên màn hình có hai chỉ dẫn. Khi chạy, máy làm chỉ dẫn thứ nhất, xong rồi mới làm chỉ dẫn thứ hai. Còn hai chỉ dẫn này cụ thể làm gì, mình sẽ đọc từng phần ngay sau đây.

**Hiệu ứng:** Hai thẻ định nghĩa hiện lần lượt. Khi nói "lần lượt từ dòng đầu tiên", một mũi tên vàng chạy dọc từ dòng 1 xuống dòng 2 của code.

### Cảnh 5 · Đoán trước (04:00 – 04:45)

**Màn hình:** Khung code như cảnh 4, khung kết quả bên phải để trống với dấu hỏi. Đồng hồ đếm ngược 5 giây.

**Lời thoại:**

> Trước khi mình giải thích, bạn thử đoán: khi chạy hai dòng này, màn hình sẽ hiện ra chữ gì? Gợi ý nhỏ: hãy để ý những chữ nằm giữa hai dấu nháy kép. Bạn tạm dừng video, viết câu trả lời ra giấy, rồi xem tiếp nhé. [dừng 5 giây]

**Hiệu ứng:** Hai cặp dấu nháy kép nhấp nháy nhẹ màu vàng trong lúc đếm ngược.

### Cảnh 6 · Đọc từng phần của một lệnh (04:45 – 06:45)

**Màn hình:** Khung kết quả hiện:

```text
Xin chao!
Toi dang hoc C#
```

Sau đó dòng đầu tiên phóng to, tách thành 4 mảnh có nhãn: `Console` (cửa sổ chữ), `WriteLine` (viết ra một dòng), `"Xin chao!"` (chữ sẽ in), `;` (hết một chỉ dẫn).

**Lời thoại:**

> Kết quả là hai dòng: "Xin chào!", rồi "Tôi đang học C Sharp". Bây giờ mình phóng to dòng đầu tiên và đọc từng phần.
>
> Phần đầu tiên là chữ Console. Console là cửa sổ chữ, nơi chương trình hiện kết quả ra cho bạn xem. Bạn có thể hình dung nó như một tờ giấy trắng mà máy sẽ viết lên.
>
> Tiếp theo là dấu chấm, rồi chữ WriteLine. WriteLine nghĩa là "viết ra một dòng". Đọc liền lại, Console chấm WriteLine nghĩa là: viết một dòng lên cửa sổ chữ.
>
> Phần trong ngoặc tròn là thứ cần viết. Chữ "Xin chào!" nằm giữa hai dấu nháy kép, và máy sẽ in y nguyên những gì nằm giữa hai dấu nháy đó, không thêm, không bớt.
>
> Cuối cùng là dấu chấm phẩy. Nó đánh dấu hết một chỉ dẫn, giống như dấu chấm ở cuối một câu văn. Thiếu dấu chấm phẩy, máy sẽ không hiểu chỉ dẫn này kết thúc ở đâu.

**Hiệu ứng:** Mỗi mảnh sáng lên và hiện nhãn đúng lúc giọng đọc tới, các mảnh khác mờ đi. Cuối cảnh 4 mảnh ghép lại thành dòng code ban đầu.

### Cảnh 7 · Vì sao code không có dấu tiếng Việt (06:45 – 07:40)

**Màn hình:** Hai dòng so sánh:

```csharp
Console.WriteLine("Xin chao!");
```

bên cạnh một ô cảnh báo vàng: "Trong khóa này: chữ trong code luôn viết không dấu."

**Lời thoại:**

> Có thể bạn thắc mắc: tại sao lại viết "Xin chao" mà không có dấu? C Sharp in được tiếng Việt có dấu, nhưng cửa sổ chữ trên Windows đôi khi hiện sai các ký tự có dấu, ra những ký hiệu lạ. Để bạn không bị rối khi mới học, mọi chữ trong code của khóa này đều viết không dấu. Còn lời giảng và hướng dẫn thì vẫn có dấu đầy đủ như bình thường.

**Hiệu ứng:** Một ví dụ chữ có dấu bị hiện thành ký hiệu lạ (ô vuông, dấu hỏi) rồi được thay bằng bản không dấu.

### Cảnh 8 · Thử thay đổi (07:40 – 08:40)

**Màn hình:** Đổi chỗ hai dòng:

```csharp
Console.WriteLine("Toi dang hoc C#");
Console.WriteLine("Xin chao!");
```

Kết quả hiện sau 3 giây:

```text
Toi dang hoc C#
Xin chao!
```

**Lời thoại:**

> Giờ mình thử đổi chỗ hai dòng code: dòng "Tôi đang học" lên trên, dòng "Xin chào" xuống dưới. Bạn đoán xem kết quả thay đổi thế nào? [dừng 3 giây] Vì máy làm lần lượt từ trên xuống, nên giờ dòng "Tôi đang học C Sharp" được in trước, "Xin chào!" in sau. Thứ tự các dòng code chính là thứ tự máy làm việc. Đây là ý quan trọng nhất của bài hôm nay.

**Hiệu ứng:** Hai dòng code trượt đổi chỗ cho nhau. Mũi tên vàng chạy từ trên xuống lần nữa, kết quả hiện theo đúng thứ tự mới.

### Cảnh 9 · Ba điều hay nhầm (08:40 – 09:30)

**Màn hình:** Ba thẻ:

| Hay nhầm | Thực ra |
|---|---|
| Máy in cả chữ Console.WriteLine | Chỉ in phần trong dấu nháy kép |
| Máy làm dòng cuối trước | Luôn làm từ trên xuống |
| Dấu chấm phẩy không quan trọng | Thiếu là chương trình không chạy |

**Lời thoại:**

> Người mới thường nhầm ba điều. Thứ nhất, nghĩ rằng máy sẽ in cả chữ Console chấm WriteLine ra màn hình. Thực ra đó là tên lệnh; máy chỉ in phần chữ nằm trong dấu nháy kép. Thứ hai, nghĩ rằng máy có thể làm dòng nào trước cũng được. Thực ra máy luôn làm từ trên xuống. Thứ ba, nghĩ rằng dấu chấm phẩy chỉ để cho đẹp. Thực ra thiếu nó là chương trình không chạy được.

**Hiệu ứng:** Mỗi thẻ lật từ mặt "Hay nhầm" sang mặt "Thực ra" khi giọng đọc tới.

### Cảnh 10 · Xem trước trong Rider (09:30 – 11:10)

**Màn hình:** Mô phỏng cửa sổ Rider (chỉ để xem trước, chưa cần làm theo), 6 bước có nhãn "Bước N/6":

1. Cửa sổ Rider với khung code ở giữa, khung danh sách file bên trái.
2. Khung code có sẵn hai dòng của bài.
3. Con trỏ chuột chỉ vào nút tam giác xanh ở thanh công cụ trên cùng.
4. Bấm nút: khung Run mở ra ở dưới, hiện hai dòng kết quả.
5. Cố ý xóa dấu chấm phẩy ở cuối dòng 1: Rider gạch đỏ.
6. Gõ lại dấu chấm phẩy: gạch đỏ biến mất, chạy lại bình thường.

**Lời thoại:**

> Để bạn hình dung, mình cho bạn xem trước chương trình này chạy trong Rider, phần mềm mà bạn sẽ cài ở bài sau. Bây giờ bạn chỉ cần xem, chưa cần làm theo.
>
> Bước một: đây là cửa sổ Rider. Khung lớn ở giữa là nơi viết code, khung bên trái là danh sách các file.
>
> Bước hai: trong khung code đã có sẵn hai dòng chỉ dẫn của bài hôm nay.
>
> Bước ba: ở thanh công cụ phía trên có một nút hình tam giác màu xanh. Đó là nút Run, nghĩa là chạy.
>
> Bước bốn: bấm nút này, máy bắt đầu làm các chỉ dẫn từ trên xuống. Khung Run mở ra ở phía dưới và hiện đúng hai dòng chữ.
>
> Bước năm: mình thử cố ý làm sai, xóa dấu chấm phẩy ở cuối dòng một. Rider lập tức gạch một đường đỏ để báo có lỗi, và chương trình sẽ không chạy được.
>
> Bước sáu: gõ lại dấu chấm phẩy, đường gạch đỏ biến mất, bấm Run lại thì chạy bình thường. Từ bài sau, bạn sẽ tự làm được tất cả những việc này.

**Hiệu ứng:** Nhãn "Bước N/6" ở góc. Phóng to vào khung code, nút Run, khung Run và đường gạch đỏ theo từng bước. Con trỏ chuột di chuyển chậm, có vòng tròn vàng khi nhấp. Góc màn hình có nhãn nhỏ "Xem trước — chưa cần làm theo".

### Cảnh 11 · Bài tập 0.1 (11:10 – 11:50)

**Màn hình:** Đề bài tập 0.1:

"Khi bạn bấm Run, máy tính làm gì với chương trình dưới đây?"

```csharp
Console.WriteLine("A");
Console.WriteLine("B");
```

Cuối cảnh: màn "Tạm dừng và tự làm", bên dưới ghi "Lời giải: nút Bài giải của bài tập 0.1 trên dashboard".

**Lời thoại:**

> Giờ đến bài tập đầu tiên của bạn. Mở dashboard, vào bài tập 0.1. Đề bài hỏi: khi bấm Run, máy tính làm gì với chương trình hai dòng in chữ A và chữ B. Bạn chọn một đáp án trong bốn đáp án có sẵn.
>
> Video không giải bài này. Bạn hãy tạm dừng và tự chọn. Nếu cần xem lời giải, hãy bấm nút Bài giải ngay bên cạnh bài tập trên dashboard.

**Hiệu ứng:** Đề bài giữ yên; không hiện đáp án. Cuối cảnh hiện nhãn "Tạm dừng và tự làm" kèm biểu tượng nút tạm dừng.

### Cảnh 12 · Tổng kết (11:50 – 12:20)

**Màn hình:** Thẻ tóm tắt:

- Chương trình = danh sách chỉ dẫn
- Chạy = máy làm lần lượt từ trên xuống
- Chỉ phần trong dấu nháy kép được in ra

Bên dưới: "Bài sau: Cài công cụ trên Windows".

**Lời thoại:**

> Tóm lại, chương trình là danh sách chỉ dẫn, chạy chương trình là để máy làm lần lượt các chỉ dẫn từ trên xuống, và lệnh Console chấm WriteLine in ra đúng phần chữ nằm trong dấu nháy kép. Sau khi làm bài tập 0.1, hẹn gặp bạn ở bài sau: mình sẽ cùng cài hai công cụ để bạn tự viết và chạy chương trình trên máy của mình.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây cuối; logo "Luyện C#" mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| ml | mi li lít |

## Thông tin dựng video

- The one message: "Chuong trinh la danh sach chi dan; chay la may lam lan luot tu tren xuong."
- Thư mục: `kich-ban/Level 00 - Bai hoc 1 - Chuong trinh la gi`
