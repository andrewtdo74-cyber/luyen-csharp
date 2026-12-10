# Kịch bản video – Level 0 · Bài học 5: Đóng và tự mở lại project

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 0 · Đóng và tự mở lại project (mã `s0e`) |
| Người xem | Đã chạy và sửa được Program.cs |
| Mục tiêu sau video | Đóng solution, mở lại HocCSharp từ màn hình chào hoặc bằng Open; nắm quy ước làm bài cho cả khóa (viết trong Program.cs, dán code đã chạy vào dashboard) |
| Thời lượng ước tính | khoảng 12 phút |
| Bài tập cuối video | Bài tập 0.5 "Tự mở lại và sửa lần nữa" (đánh dấu 3 bước) |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 0 · Bài 5", tiêu đề "Đóng và tự mở lại project". Mục tiêu:

- Đóng project đúng cách
- Tự mở lại lần sau
- Quy ước làm bài cho cả khóa

**Lời thoại:**

> Chào bạn, đây là bài cuối cùng của Level 0. Bạn đã chạy và sửa được chương trình. Nhưng ngày mai mở máy lên, bạn có tìm lại được project của mình không? Hôm nay mình sẽ tập đóng và tự mở lại project, và thống nhất cách làm bài cho cả khóa học.

**Hiệu ứng:** Logo mờ vào; ba mục tiêu hiện lần lượt.

### Cảnh 2 · Nhắc lại bài trước (00:35 – 01:15)

**Màn hình:** Vòng tròn "Sửa code → Chạy → So kết quả" và dòng code:

```csharp
Console.WriteLine("Xin chao, toi la Andrew!");
```

**Lời thoại:**

> Ở bài trước, bạn đã sửa phần chữ trong dấu nháy kép, bấm chạy, và thấy câu chào của chính mình trong khung Run. Bạn cũng đã làm quen với vòng sửa, chạy, so kết quả. Hôm nay mình sẽ lặp lại vòng đó, nhưng sau khi đã đóng và mở lại project.

**Hiệu ứng:** Vòng tròn quay một vòng; dòng code sáng lên.

### Cảnh 3 · Đặt vấn đề (01:15 – 01:55)

**Màn hình:** Màn hình máy tính tắt rồi bật lại; bong bóng: "Project của mình đâu rồi?"

**Lời thoại:**

> Hãy tưởng tượng: hôm nay bạn học xong, tắt máy đi ngủ. Ngày mai bật máy, mở Rider lên. Project HocCSharp nằm ở đâu? Làm sao mở lại đúng file Program chấm xi ét để làm bài tiếp? Nếu không tự làm được việc này, mỗi lần học bạn sẽ mất thời gian đi tìm.

**Hiệu ứng:** Màn hình tắt, bật lại; dấu hỏi nhấp nháy trên biểu tượng thư mục.

### Cảnh 4 · Đóng và mở lại (01:55 – 03:30)

**Màn hình:** Hai cách mở lại:

| Cách | Khi nào dùng |
|---|---|
| Bấm HocCSharp trong danh sách bên trái màn hình chào | Thường dùng nhất |
| Bấm Open, tìm thư mục ở ô Location, chọn HocCSharp.sln | Khi danh sách không có |

**Lời thoại:**

> Để đóng project, bạn vào menu File, chọn Close Solution. Rider sẽ đóng project và quay về màn hình chào. Đóng như vậy gọn gàng hơn là tắt hẳn Rider, nhưng tắt hẳn cũng không sao.
>
> Để mở lại, có hai cách. Cách thứ nhất, thường dùng nhất: ở màn hình chào, bên trái có danh sách các project mở gần đây. Bạn chỉ cần bấm vào HocCSharp.
>
> Cách thứ hai, dùng khi danh sách không có: bấm nút Open, tìm tới thư mục bạn đã chọn ở ô Location lúc tạo project, ví dụ ổ D, thư mục HocCSharp. Chọn file HocCSharp chấm s l n, hoặc chọn chính thư mục đó. File có đuôi chấm s l n là file solution, giống như cái nhãn trên tập hồ sơ.

**Hiệu ứng:** Mô phỏng menu File → Close Solution; màn hình chào hiện danh sách, HocCSharp sáng lên. Sau đó hộp thoại Open với đường dẫn D:\HocCSharp.

### Cảnh 5 · Đoán trước (03:30 – 04:10)

**Màn hình:** Câu hỏi: "Đóng project rồi mở lại, đoạn code bạn sửa hôm trước còn không?" Đếm ngược 5 giây.

**Lời thoại:**

> Bạn thử đoán: sau khi đóng project rồi mở lại, câu chào mà bạn đã sửa ở bài trước còn nằm trong Program chấm xi ét không, hay quay về "Hello, World!"? [dừng 5 giây]

**Hiệu ứng:** Hai thẻ "Còn nguyên" và "Mất, quay về Hello, World!" hiện cạnh nhau, chưa chọn.

### Cảnh 6 · Code được lưu trong file (04:10 – 05:20)

**Màn hình:** Mở lại Program.cs, vẫn thấy:

```csharp
Console.WriteLine("Xin chao, toi la Andrew!");
```

Bên cạnh: hình thư mục D:\HocCSharp chứa file Program.cs.

**Lời thoại:**

> Code vẫn còn nguyên. Vì Rider đã lưu code của bạn vào file Program chấm xi ét nằm trong thư mục project trên ổ cứng. Đóng Rider, tắt máy, thậm chí vài tuần sau mở lại, file vẫn ở đó với đúng nội dung bạn viết lần cuối.
>
> Điều này cũng có nghĩa là: nếu bạn sửa code cho bài tập mới, code cũ sẽ bị thay thế. Đó là lý do mình cần một quy ước làm bài rõ ràng, mình nói ngay sau đây.

**Hiệu ứng:** Thẻ "Còn nguyên" được tích. Mũi tên từ khung code tới biểu tượng file trên ổ cứng, có nhãn "đã lưu".

### Cảnh 7 · Quy ước cho cả khóa (05:20 – 06:40)

**Màn hình:** Hai quy ước đánh số:

1. Mọi bài tập viết trong Program.cs của HocCSharp; làm bài mới thì xóa code cũ (hoặc tạo project mới nếu muốn giữ).
2. Chạy đúng trong Rider xong, dán code vừa chạy vào dashboard để lưu lại.

**Lời thoại:**

> Có hai quy ước dùng cho cả khóa học.
>
> Quy ước một: mọi bài tập đều viết trong file Program chấm xi ét của project HocCSharp. Khi làm bài mới, bạn xóa code cũ đi rồi viết code mới. Nếu muốn giữ lại code cũ, bạn có thể tạo một project mới cho bài đó.
>
> Quy ước hai: chạy đúng trong Rider rồi, bạn dán bản code vừa chạy vào dashboard để lưu lại. Dashboard chỉ lưu những gì bạn dán hoặc gõ trên web; nó không tự đọc được file trong Rider. Như vậy, dù code trong Rider bị thay bằng bài mới, bài cũ vẫn được lưu trên dashboard.

**Hiệu ứng:** Hai quy ước hiện lần lượt. Mô phỏng thao tác chọn toàn bộ code trong Rider, sao chép, dán vào ô code trên dashboard.

### Cảnh 8 · Thử thay đổi (06:40 – 07:30)

**Màn hình:** Sau khi mở lại, sửa:

```csharp
Console.WriteLine("Toi da tu mo lai project!");
```

Kết quả hiện sau 3 giây.

**Lời thoại:**

> Giờ mình thử: sau khi mở lại project, đổi lời chào thành "Tôi đã tự mở lại project!". Bạn đoán khung Run sẽ hiện gì khi bấm chạy? [dừng 3 giây] Đúng là câu mới. Vậy là bạn đã đi trọn một vòng: đóng, mở lại, sửa, chạy, so kết quả.

**Hiệu ứng:** Chữ cũ xóa, chữ mới gõ vào; kết quả hiện ra.

### Cảnh 9 · Hai lỗi hay gặp (07:30 – 08:30)

**Màn hình:** Hai thẻ:

| Triệu chứng | Cách xử lý |
|---|---|
| Không thấy HocCSharp trong danh sách | Bấm Open, tìm thư mục đã chọn ở ô Location, chọn HocCSharp.sln hoặc thư mục |
| Mở lại thấy code của bài khác | Bạn đã sửa đè ở lần trước; code cũ nằm trên dashboard nếu đã dán |

**Lời thoại:**

> Hai lỗi hay gặp. Thứ nhất, màn hình chào không có HocCSharp trong danh sách, thường do bạn đã xóa danh sách hoặc cài lại Rider. Bạn bấm Open, tìm tới thư mục đã chọn ở ô Location, rồi chọn file HocCSharp chấm s l n hoặc chính thư mục đó.
>
> Thứ hai, mở lại thấy code của bài khác chứ không phải bài mình cần. Đó là vì bạn đã viết đè lên ở lần trước. Code cũ không còn trong Rider, nhưng nếu bạn đã dán lên dashboard theo quy ước hai, nó vẫn còn ở đó.

**Hiệu ứng:** Mỗi thẻ lật ra khi giọng đọc tới; thẻ đang nói có viền vàng.

### Cảnh 10 · Làm mẫu trong Rider (08:30 – 10:50)

**Màn hình:** Mô phỏng Rider, 6 bước có nhãn "Bước N/6":

1. Menu File → Close Solution; về màn hình chào.
2. Bấm HocCSharp trong danh sách bên trái; project mở ra.
3. Khung Explorer: bấm đúp Program.cs.
4. Sửa câu chào, bấm Shift + F10, thấy câu mới.
5. Cố ý mở nhầm: bấm Open, chọn một thư mục khác không có file .sln; Rider không mở được project HocCSharp. Quay lại chọn đúng D:\HocCSharp.
6. Chọn toàn bộ code (Ctrl + A), sao chép (Ctrl + C), dán vào ô code của bài tập trên dashboard (Ctrl + V).

**Lời thoại:**

> Bây giờ mình làm mẫu, bạn làm theo.
>
> Bước một: vào menu File, chọn Close Solution. Rider quay về màn hình chào.
>
> Bước hai: ở danh sách bên trái, bấm vào HocCSharp. Project mở lại.
>
> Bước ba: trong khung Explorer, bấm đúp vào Program chấm xi ét. Code của bạn vẫn còn nguyên.
>
> Bước bốn: đổi lời chào thêm một lần, bấm Shift cộng F10, và thấy câu mới trong khung Run.
>
> Bước năm: mình thử cố ý mở nhầm. Mình bấm Open và chọn một thư mục không liên quan. Rider không tìm thấy solution nào, nên không mở được HocCSharp. Mình quay lại, tìm đúng thư mục ổ D, HocCSharp, và chọn file chấm s l n. Lần này mở được.
>
> Bước sáu: theo quy ước hai, mình bấm Control cộng A để chọn toàn bộ code, Control cộng C để sao chép, rồi vào dashboard, bấm vào ô code của bài tập và Control cộng V để dán.

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào menu File, danh sách project, khung Explorer, hộp thoại Open và ô code trên dashboard. Phím tắt Ctrl + A, Ctrl + C, Ctrl + V, Shift + F10 hiện thành biểu tượng phím.

### Cảnh 11 · Bài tập 0.5 (10:50 – 11:30)

**Màn hình:** Bài tập 0.5 "Tự mở lại và sửa lần nữa", 3 ô đánh dấu:

- Đóng solution, quay về màn hình chào của Rider
- Mở lại HocCSharp và tìm được Program.cs
- Đổi lời chào, chạy lại và thấy câu mới trong khung Run

Cuối cảnh: "Tạm dừng và tự làm" · "Cần xem lại: nút Bài giải của bài tập 0.5 trên dashboard".

**Lời thoại:**

> Bài tập 0.5 yêu cầu bạn làm đủ cả ba bước mà không nhìn lại hướng dẫn: đóng solution, mở lại HocCSharp và tìm được Program chấm xi ét, rồi đổi lời chào và chạy lại.
>
> Bạn tạm dừng video và tự làm nhé. Nếu cần xem lại, bấm nút Bài giải ngay bên cạnh bài tập trên dashboard.

**Hiệu ứng:** Ba ô để trống. Cuối cảnh hiện nhãn "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết Level 0 (11:30 – 12:10)

**Màn hình:** Thẻ tóm tắt:

- Đóng: File → Close Solution
- Mở lại: bấm HocCSharp ở màn hình chào, hoặc Open
- Chạy đúng xong thì dán code vào dashboard

Bên dưới: "Hoàn thành Level 0 · Bài sau: Console.WriteLine — in một dòng".

**Lời thoại:**

> Tóm lại, đóng project bằng File, Close Solution; mở lại bằng cách bấm HocCSharp ở màn hình chào, hoặc dùng Open; và chạy đúng xong thì dán code vào dashboard. Chúc mừng bạn đã hoàn thành Level 0! Từ bài sau, mình bắt đầu Level 1 và viết những chương trình đầu tiên của riêng bạn.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây; huy hiệu "Level 0 hoàn thành" bật lên; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| Close Solution | Clâu xô lu sần |
| File | Phai |
| Open | Âu pần |
| Location | Lô kê sần |
| Explorer | Ích xplo rơ |
| Hello, World! | Hé lô, Guơn! |
| HocCSharp.sln | Học Xi Sáp chấm ét eo en |
| HocCSharp | Học Xi Sáp |
| project | pro dếch |
| Ctrl + A | Con trôn cộng A |
| Ctrl + C | Con trôn cộng Xi |
| Ctrl + V | Con trôn cộng Vi |
| s l n | ét eo en |

## Thông tin dựng video

- The one message: "Tu mo lai HocCSharp, sua, chay, roi dan code vao dashboard."
- Thư mục: `kich-ban/Level 00 - Bai hoc 5 - Dong va tu mo lai project`
