# Kịch bản video – Level 7 · Bài học 1: Mảng một chiều và foreach

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 7 · Mảng một chiều và foreach (mã `t7a`) |
| Người xem | Đã biết biến, vòng lặp for/while, cộng dồn |
| Mục tiêu sau video | Tạo mảng bằng { } và new; truy cập phần tử bằng chỉ số từ 0; dùng Length; duyệt bằng for và foreach; tránh IndexOutOfRangeException; dùng Array.Sort, Array.Reverse, Array.IndexOf |
| Thời lượng ước tính | khoảng 16 phút |
| Bài tập cuối video | Bài tập 7.1 "Tổng và trung bình", 7.2 "Tìm min, max"; bài về nhà 7.3 (nhiệm vụ bắt buộc), 7.4, 7.5, 7.6 |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 7 · Bài 1", tiêu đề "Mảng một chiều và foreach". Mục tiêu:

- Lưu nhiều giá trị trong một biến
- Lấy và sửa từng phần tử
- Duyệt cả mảng bằng vòng lặp

**Lời thoại:**

> Chào bạn, chào mừng đến Level 7. Đến giờ, mỗi biến của bạn chỉ chứa một giá trị. Nhưng thực tế mình hay làm việc với cả một danh sách: điểm của cả lớp, giá của mọi sản phẩm. Hôm nay bạn học mảng, cách lưu nhiều giá trị cùng kiểu dưới một cái tên duy nhất.

**Hiệu ứng:** Logo mờ vào; một dãy hộp nối liền nhau trượt vào cạnh tiêu đề.

### Cảnh 2 · Nhắc lại Level 6 (00:35 – 01:15)

**Màn hình:**

```csharp
int sum = 0;
for (int i = 1; i <= 100; i++) sum += i;
```

**Lời thoại:**

> Ở Level 6, bạn đã dùng vòng lặp để làm một việc nhiều lần, và mẫu cộng dồn để tính tổng. Nhưng các con số ở đó là 1, 2, 3 tăng dần đều. Nếu các con số là điểm thật của học sinh, không theo quy luật nào, thì chúng được cất ở đâu để vòng lặp lấy ra?

**Hiệu ứng:** Dãy số 1, 2, 3 tăng đều biến thành dãy điểm lộn xộn 7, 9, 5, 8 có dấu hỏi.

### Cảnh 3 · Đặt vấn đề (01:15 – 02:00)

**Màn hình:**

```csharp
int diem1 = 7;
int diem2 = 9;
int diem3 = 5;
// ... diem40?
```

**Lời thoại:**

> Một lớp có bốn mươi học sinh. Nếu mỗi điểm là một biến riêng, bạn phải tạo bốn mươi biến, diem1 tới diem40. Muốn tính tổng, bạn phải cộng bốn mươi tên biến bằng tay, và vòng lặp cũng không giúp được, vì nó không thể tự đổi tên biến từ diem1 sang diem2. Mình cần một cái hộp lớn có nhiều ngăn đánh số, để vòng lặp lấy lần lượt từng ngăn.

**Hiệu ứng:** Các biến nhân lên tràn màn hình; sau đó gom lại thành một tủ có nhiều ngăn đánh số.

### Cảnh 4 · Mảng và chỉ số (02:00 – 04:10)

**Màn hình:**

```csharp
int[] nums = { 5, 8, 2, 9 };
Console.WriteLine(nums[0]);       // 5
Console.WriteLine(nums.Length);   // 4
nums[2] = 7;
```

Hình tủ 4 ngăn: ngăn 0 = 5, ngăn 1 = 8, ngăn 2 = 2 (đổi thành 7), ngăn 3 = 9.

**Lời thoại:**

> Mảng là một dãy ngăn liền nhau, mỗi ngăn chứa một giá trị, và mọi ngăn cùng một kiểu.
>
> Cách tạo: int, cặp ngoặc vuông, tên mảng. Cặp ngoặc vuông nói rằng đây là mảng các số int, không phải một số int. Rồi bằng, và danh sách giá trị trong ngoặc nhọn, cách nhau dấu phẩy. Mảng nums có bốn ngăn.
>
> Mỗi ngăn có một số thứ tự gọi là chỉ số. Điểm quan trọng nhất: chỉ số bắt đầu từ 0, không phải 1. Ngăn đầu tiên là nums ngoặc vuông 0, chứa 5. Ngăn cuối cùng là nums ngoặc vuông 3, chứa 9.
>
> nums chấm Length cho biết mảng có bao nhiêu ngăn, ở đây là 4. Vì chỉ số bắt đầu từ 0, chỉ số lớn nhất luôn là Length trừ 1.
>
> Muốn sửa một ngăn, bạn gán vào nó: nums ngoặc vuông 2 bằng 7 thay số 2 bằng số 7.

**Hiệu ứng:** Tủ 4 ngăn hiện ra; nhãn chỉ số 0, 1, 2, 3 dưới mỗi ngăn, số 0 có viền vàng "bắt đầu từ 0". nums[2] = 7: số 2 trong ngăn bị thay bằng 7.

### Cảnh 5 · Đoán trước (04:10 – 04:50)

**Màn hình:**

```csharp
int[] a = { 10, 20, 30 };
Console.WriteLine(a[1] + a[a.Length - 1]);
```

Đếm ngược 5 giây.

**Lời thoại:**

> Bạn thử đoán: dòng thứ hai in ra số nào? Gợi ý: a chấm Length bằng mấy, và a ngoặc vuông 1 là ngăn thứ mấy? [dừng 5 giây]

**Hiệu ứng:** Tủ 3 ngăn với số 10, 20, 30; các nhãn chỉ số nhấp nháy.

### Cảnh 6 · Giải thích (04:50 – 06:00)

**Màn hình:** Kết quả: `50`.

**Lời thoại:**

> Kết quả là 50. a ngoặc vuông 1 là ngăn có chỉ số 1, tức ngăn thứ hai, chứa 20, không phải 10. a chấm Length bằng 3, trừ 1 bằng 2, nên a ngoặc vuông 2 là ngăn cuối, chứa 30. 20 cộng 30 bằng 50.
>
> Cách viết a ngoặc vuông a chấm Length trừ 1 là cách chuẩn để lấy phần tử cuối cùng, dù mảng dài bao nhiêu.

**Hiệu ứng:** Ngăn 1 và ngăn 2 sáng lên, giá trị bay ra cộng lại thành 50.

### Cảnh 7 · Duyệt mảng bằng for và foreach (06:00 – 08:00)

**Màn hình:**

```csharp
for (int i = 0; i < nums.Length; i++)
    Console.Write(nums[i] + " ");

foreach (int x in nums)
    Console.Write(x + " ");
```

**Lời thoại:**

> Giờ đến sức mạnh thật sự của mảng: kết hợp với vòng lặp.
>
> Với vòng for, biến i chạy từ 0 tới nhỏ hơn nums chấm Length. Để ý: nhỏ hơn, không phải nhỏ hơn hoặc bằng, vì chỉ số cuối là Length trừ 1. Mỗi lượt, nums ngoặc vuông i lấy ra ngăn thứ i.
>
> C Sharp còn có một vòng lặp chuyên cho việc duyệt: foreach, nghĩa là "với mỗi". Đọc là: với mỗi số x trong nums, làm việc này. Bạn không cần quản lý chỉ số; mỗi lượt, x lần lượt là giá trị của từng ngăn, từ đầu tới cuối.
>
> Khi nào dùng cái nào? foreach gọn hơn khi bạn chỉ cần đọc từng giá trị. Còn khi cần biết vị trí, hoặc cần sửa giá trị trong mảng, thì dùng for, vì foreach không cho sửa phần tử.

**Hiệu ứng:** Với for: con trỏ i nhảy qua từng ngăn, hiện "nums[0]", "nums[1]"… Với foreach: một chiếc khay x trượt qua từng ngăn, nhặt giá trị ra, không có nhãn chỉ số.

### Cảnh 8 · Thử thay đổi: hàm có sẵn của Array (08:00 – 09:20)

**Màn hình:**

```csharp
int[] nums = { 5, 8, 2, 9 };
Array.Sort(nums);                   // 2 5 8 9
Array.Reverse(nums);                // 9 8 5 2
int idx = Array.IndexOf(nums, 8);   // 1
int khong = Array.IndexOf(nums, 4); // -1
```

**Lời thoại:**

> C Sharp có sẵn một số hàm làm việc với mảng, nằm trong Array. Array chấm Sort sắp xếp mảng tăng dần, thay đổi chính mảng đó. Array chấm Reverse đảo ngược thứ tự.
>
> Array chấm IndexOf tìm vị trí của một giá trị. Sau khi sắp xếp rồi đảo, mảng là 9, 8, 5, 2. Bạn đoán Array chấm IndexOf của 8 bằng mấy? [dừng 3 giây] Bằng 1, vì 8 nằm ở ngăn chỉ số 1. Còn tìm số 4 không có trong mảng thì kết quả là âm 1, nghĩa là "không tìm thấy".
>
> Trong một số bài tập, đề bài sẽ yêu cầu không dùng các hàm này, để bạn tự luyện cách làm bằng vòng lặp.

**Hiệu ứng:** Các ngăn trượt đổi chỗ khi Sort, rồi lật ngược khi Reverse. IndexOf: một kính lúp quét qua ngăn, dừng ở 8, hiện "1"; với 4, quét hết, hiện "-1".

### Cảnh 9 · Ba lỗi hay gặp (09:20 – 10:30)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| Crash: IndexOutOfRangeException | Chỉ số vượt quá Length - 1, thường do i <= Length |
| Bỏ sót phần tử đầu | Vòng lặp bắt đầu i = 1 thay vì 0 |
| Gạch đỏ khi sửa x trong foreach | foreach chỉ đọc; dùng for để sửa |

**Lời thoại:**

> Ba lỗi hay gặp. Thứ nhất, chương trình crash với IndexOutOfRangeException, nghĩa là chỉ số nằm ngoài phạm vi. Ví dụ mảng bốn ngăn mà truy cập ngăn chỉ số 4. Lỗi này thường do viết nhỏ hơn hoặc bằng Length thay vì nhỏ hơn. Thứ hai, bỏ sót phần tử đầu tiên: vòng lặp bắt đầu từ 1 thay vì 0. Thứ ba, Rider gạch đỏ khi bạn gán giá trị mới cho x trong foreach: foreach chỉ để đọc, muốn sửa thì dùng for.

**Hiệu ứng:** Mỗi thẻ lật ra; ở thẻ 1, con trỏ i nhảy ra ngoài tủ vào ngăn "4" không tồn tại, tủ rung đỏ.

### Cảnh 10 · Làm mẫu trong Rider (10:30 – 13:40)

**Màn hình:** Mô phỏng Rider, 6 bước "Bước N/6":

1. Mở Program.cs, Ctrl + A, Delete.
2. Gõ `int[] diem = { 7, 9, 5, 8 };`, in `diem[0]` và `diem.Length`: 7 và 4.
3. Viết `for (int i = 0; i < diem.Length; i++) Console.WriteLine($"diem[{i}] = {diem[i]}");`. Chạy: 4 dòng.
4. Viết `int sum = 0; foreach (int x in diem) sum += x;` và in sum: 29.
5. Cố ý đổi điều kiện for thành `i <= diem.Length`: chạy, in 4 dòng rồi crash với IndexOutOfRangeException ở khung Run. Sửa lại `<`.
6. Thêm `Array.Sort(diem);` rồi in mảng bằng foreach: 5 7 8 9.

**Lời thoại:**

> Bây giờ mình làm trong Rider.
>
> Bước một: mở Program chấm xi ét, Control cộng A rồi Delete.
>
> Bước hai: tạo mảng diem gồm bốn số 7, 9, 5, 8. In diem ngoặc vuông 0 và diem chấm Length. Chạy: 7 và 4.
>
> Bước ba: viết vòng for với i từ 0, điều kiện i nhỏ hơn diem chấm Length. Mỗi lượt in "diem, ngoặc vuông i, bằng", kèm giá trị. Chạy: bốn dòng, mỗi dòng cho thấy chỉ số và giá trị.
>
> Bước bốn: tính tổng bằng foreach. Tạo sum bằng 0, với mỗi x trong diem thì sum cộng bằng x. In sum: 29.
>
> Bước năm: mình cố ý đổi điều kiện vòng for thành nhỏ hơn hoặc bằng. Chạy lên, bốn dòng được in, rồi chương trình crash: khung Run hiện lỗi IndexOutOfRangeException, vì ở lượt cuối i bằng 4, mà mảng không có ngăn số 4. Để ý Rider không gạch đỏ trước khi chạy; lỗi này chỉ lộ ra lúc chạy. Mình sửa lại thành nhỏ hơn.
>
> Bước sáu: thêm dòng Array chấm Sort diem, rồi in lại mảng bằng foreach. Kết quả 5, 7, 8, 9 đã được sắp xếp tăng dần.

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào dấu < và <=, khung Run với dòng lỗi đỏ IndexOutOfRangeException, kết quả sau Sort. Phím tắt hiện thành biểu tượng phím.

### Cảnh 11 · Bài tập 7.1 và 7.2 (13:40 – 14:40)

**Màn hình:**

- Bài tập 7.1 "Tổng và trung bình": cho `int[] a = { 4, 8, 15, 16, 23, 42 };`. Tính tổng và trung bình (2 chữ số lẻ):

```text
Tong = 108
Trung binh = 18.00
```

- Bài tập 7.2 "Tìm min, max": với `int[] a = { 7, -3, 12, 5, 12, 0 };`, tìm giá trị nhỏ nhất, lớn nhất và vị trí của số lớn nhất, **không dùng** hàm có sẵn:

```text
Min = -3
Max = 12 tai vi tri 2
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải của từng bài tập trên dashboard".

**Lời thoại:**

> Giờ đến bài tập. Bài tập 7.1: với mảng sáu số cho sẵn, tính tổng và trung bình, trung bình in hai chữ số lẻ. Bài tập 7.2: với mảng sáu số khác, tự tìm số nhỏ nhất, số lớn nhất và vị trí của số lớn nhất, không dùng hàm có sẵn. Để ý số 12 xuất hiện hai lần; đề bài muốn vị trí của lần xuất hiện đầu tiên.
>
> Video không giải hai bài này. Bạn tạm dừng và tự làm. Cần xem lời giải thì bấm nút Bài giải bên cạnh từng bài tập trên dashboard.

**Hiệu ứng:** Hai đề hiện lần lượt. Cuối cảnh hiện "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết (14:40 – 15:20)

**Màn hình:** Thẻ tóm tắt:

- int[] a = { ... }; · new int[n]
- Chỉ số từ 0 tới a.Length - 1
- for: cần chỉ số hoặc sửa · foreach: chỉ đọc
- Array.Sort, Array.Reverse, Array.IndexOf (-1 nếu không có)

Bên dưới: "Bài về nhà: 7.3 Nhập mảng và đếm số chẵn (nhiệm vụ bắt buộc) · 7.4 Đảo mảng tại chỗ · 7.5 Sắp xếp nổi bọt · 7.6 Chỉ số mảng".

**Lời thoại:**

> Tóm lại, mảng là dãy ngăn cùng kiểu, chỉ số bắt đầu từ 0 và kết thúc ở Length trừ 1. Duyệt bằng for khi cần chỉ số hoặc cần sửa, bằng foreach khi chỉ cần đọc. Array có sẵn các hàm sắp xếp, đảo ngược, tìm vị trí. Bài về nhà gồm 7.3, 7.4, 7.5 và 7.6, trong đó 7.3 là nhiệm vụ bắt buộc. Hẹn gặp bạn ở bài sau: mảng hai chiều.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| foreach | pho ít |
| IndexOutOfRangeException | In đéc ao ốp rên ích xép sần |
| Array.IndexOf | A rây chấm In đéc ốp |
| Array.Sort | A rây chấm Xo |
| Array.Reverse | A rây chấm Ri vớt |
| Array | A rây |
| IndexOf | In đéc ốp |
| Length | Leng |
| nums | nam |
| diem | điểm |
| idx | i đê ích |
| sum | xăm |
| in | in |
| int | in |

## Thông tin dựng video

- The one message: "Mang la day ngan cung kieu, chi so tu 0 toi Length - 1."
- Thư mục: `kich-ban/Level 07 - Bai hoc 1 - Mang mot chieu va foreach`
