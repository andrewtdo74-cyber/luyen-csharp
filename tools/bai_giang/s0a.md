--- LESSON s0a | Chương trình là gì?
VIDEO: https://youtu.be/q4luUst1zl4
## Bạn sẽ học được gì
Bài này chưa cần gõ code. Đọc xong, bạn sẽ:
- Hiểu **chương trình** là gì và **chạy chương trình** nghĩa là gì.
- Biết máy tính đọc chương trình theo thứ tự nào.
- Nhìn một dòng code C# đơn giản và đoán được nó làm gì.

## 1. Chương trình = danh sách việc cần làm
Bạn đã từng đọc một công thức nấu ăn: "Bước 1 đun nước, bước 2 cho trà vào ấm…". Người nấu làm lần lượt từng bước, từ trên xuống.

**Chương trình** cũng vậy: là một danh sách **chỉ dẫn** (việc cần làm) bạn viết ra cho máy tính. **Chạy chương trình** là ra lệnh cho máy bắt đầu làm theo danh sách đó, từng dòng, **từ trên xuống dưới**.

:::fig Hình 1. Công thức nấu ăn và chương trình giống nhau ở chỗ nào
{{recipe}}
:::

Điểm khác lớn nhất: người nấu ăn có thể tự hiểu "cho ít đường" là bao nhiêu. Máy tính thì **không tự đoán**. Nó làm **đúng y từng chữ** bạn viết. Viết sai một ký tự, máy sẽ báo lỗi hoặc làm sai. Vì vậy học lập trình phần lớn là học cách viết **chính xác**.

**Lập trình** (hay "viết code") là việc viết ra những chỉ dẫn đó. **Code** là chữ bạn viết. **C#** (đọc là "xi sáp") là **ngôn ngữ lập trình** chúng ta dùng, giống như tiếng Anh hay tiếng Việt là ngôn ngữ của người.

## 2. Một chương trình C# thật
Bên dưới là một chương trình C# gồm 2 chỉ dẫn:
```csharp
Console.WriteLine("Xin chao!");
Console.WriteLine("Toi dang hoc C#");
```
Khi chạy, máy in ra màn hình:
```text
Xin chao!
Toi dang hoc C#
```
Máy làm dòng 1 trước (in `Xin chao!`), rồi mới làm dòng 2 (in `Toi dang hoc C#`). Nếu đổi chỗ hai dòng code, thứ tự hai dòng chữ in ra cũng đổi theo.

### Đọc từng phần
- `Console` là cửa sổ chữ, nơi chương trình hiện kết quả.
- `WriteLine` nghĩa là "viết ra một dòng" ("write" = viết, "line" = dòng).
- Phần nằm giữa hai dấu nháy kép `"..."` là chữ sẽ được in ra, máy in y nguyên.
- Dấu `;` đánh dấu hết một chỉ dẫn, giống dấu chấm cuối câu.

Bạn chưa cần nhớ hết những phần này. Bài đầu tiên của Level 1 sẽ giải thích kỹ từng phần, và bạn sẽ tự gõ nó.

## 3. Từ lúc viết code đến lúc thấy kết quả
Máy tính không hiểu trực tiếp chữ `Console.WriteLine`. Bên trong máy chỉ hiểu những lệnh rất nhỏ. Vì vậy cần một bộ công cụ **dịch** code C# sang thứ máy hiểu. Bộ công cụ đó tên là **.NET** (đọc là "đót nét"), bạn sẽ cài ở bài sau.

:::fig Hình 2. Chuyện gì xảy ra khi bạn bấm Run
{{flow}}
:::

Bạn chỉ cần làm bước 1 (viết code) và bấm nút **Run**. Các bước còn lại Rider và .NET tự làm.

:::note Ba từ sẽ gặp suốt khóa học
- **Code**: chữ bạn viết ra cho máy.
- **Chạy** (run): bảo máy làm theo code.
- **Kết quả** (output): những gì chương trình in ra màn hình.
:::

:::tip Vì sao trong code không có dấu tiếng Việt?
C# in được tiếng Việt có dấu, nhưng cửa sổ console trên Windows đôi khi hiện sai ký tự. Để tránh rối khi mới học, mọi chữ trong code của khóa này đều viết không dấu.
:::

## Tóm tắt bài học
- **Chương trình** là danh sách chỉ dẫn cho máy tính. **Chạy** là bảo máy làm theo.
- Máy làm lần lượt **từ trên xuống**, và làm **đúng y chữ**, không tự đoán.
- **.NET** dịch code C# cho máy hiểu. **Rider** là nơi bạn viết và chạy code.

## Tự kiểm tra
:::reveal Câu 1. Máy tính làm các dòng code theo thứ tự nào?
Lần lượt **từ trên xuống dưới**, mỗi lần một dòng.
:::

:::reveal Câu 2. Chương trình có 2 dòng: in "B" rồi in "A". Kết quả hiện ra thế nào?
```text
B
A
```
Dòng in "B" đứng trước nên chạy trước.
:::

:::reveal Câu 3. Vì sao viết code phải chính xác từng ký tự?
Vì máy tính không tự đoán ý bạn. Nó làm đúng y chữ bạn viết, sai một ký tự là báo lỗi hoặc ra kết quả sai.
:::
