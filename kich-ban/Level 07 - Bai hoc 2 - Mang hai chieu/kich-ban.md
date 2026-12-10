# Kịch bản video – Level 7 · Bài học 2: Mảng hai chiều

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 7 · Mảng hai chiều (mã `t7b`) |
| Người xem | Đã biết mảng một chiều, vòng lặp lồng |
| Mục tiêu sau video | Tạo mảng hai chiều int[,]; truy cập m[hang, cot]; lấy số hàng, số cột bằng GetLength(0), GetLength(1); duyệt bằng hai vòng for lồng nhau |
| Thời lượng ước tính | khoảng 14 phút |
| Bài tập cuối video | Bài tập 7.7 "Tổng từng hàng ma trận"; luyện thêm 7.11 |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 7 · Bài 2", tiêu đề "Mảng hai chiều". Mục tiêu:

- Lưu dữ liệu dạng bảng
- Truy cập theo hàng và cột
- Duyệt cả bảng bằng vòng lặp lồng

**Lời thoại:**

> Chào bạn. Ở bài trước, mảng là một dãy ngăn xếp thành một hàng. Nhưng nhiều dữ liệu có dạng bảng: bảng điểm nhiều môn của nhiều học sinh, sơ đồ ghế trong rạp phim, bàn cờ caro. Hôm nay bạn học mảng hai chiều, một mảng có cả hàng lẫn cột.

**Hiệu ứng:** Logo mờ vào; một dãy ngăn ngang nhân lên thành lưới ô vuông.

### Cảnh 2 · Nhắc lại (00:35 – 01:20)

**Màn hình:**

```csharp
int[] nums = { 5, 8, 2, 9 };
for (int row = 1; row <= 3; row++)
{
    for (int col = 1; col <= row; col++) Console.Write("*");
    Console.WriteLine();
}
```

**Lời thoại:**

> Nhắc lại hai thứ bạn đã biết. Một là mảng một chiều: dãy ngăn có chỉ số từ 0. Hai là vòng lặp lồng ở Level 6: vòng ngoài chạy một lượt thì vòng trong chạy hết, và mình dùng nó để vẽ tam giác theo hàng và cột. Hôm nay, hai thứ này kết hợp lại.

**Hiệu ứng:** Mảng một chiều và tam giác sao hiện cạnh nhau rồi nhập lại thành một lưới.

### Cảnh 3 · Đặt vấn đề (01:20 – 02:05)

**Màn hình:** Rạp phim nhỏ 2 hàng × 3 ghế; một ghế được tô vàng ở hàng 2, ghế 3. Bong bóng: "Ghế này là ghế số mấy?"

**Lời thoại:**

> Hãy hình dung một rạp phim nhỏ có 2 hàng, mỗi hàng 3 ghế. Khi mua vé, bạn không nói "ghế số 6", mà nói "hàng 2, ghế 3". Dữ liệu dạng bảng cần hai con số để chỉ một ô: số hàng và số cột. Mảng một chiều chỉ có một chỉ số, nên không diễn tả tự nhiên được. Mình cần mảng hai chiều.

**Hiệu ứng:** Ghế tô vàng có nhãn "hàng 2, ghế 3"; một mảng một chiều 6 ngăn hiện bên cạnh với dấu hỏi "ngăn 5?".

### Cảnh 4 · Tạo và truy cập mảng hai chiều (02:05 – 04:10)

**Màn hình:**

```csharp
int[,] grid = new int[2, 3];   // 2 hang, 3 cot, toan so 0
int[,] m = {
    { 1, 2, 3 },
    { 4, 5, 6 }
};
Console.WriteLine(m[1, 2]);    // 6
```

Lưới 2 × 3 với chỉ số hàng 0–1 bên trái, chỉ số cột 0–2 phía trên.

**Lời thoại:**

> Mảng hai chiều có một dấu phẩy trong cặp ngoặc vuông: int, ngoặc vuông, dấu phẩy, ngoặc vuông. Dấu phẩy đó nói rằng mảng có hai chiều.
>
> Cách tạo thứ nhất: new int ngoặc vuông 2 phẩy 3, tạo một bảng 2 hàng 3 cột, tất cả các ô ban đầu bằng 0. Cách thứ hai: viết giá trị trực tiếp. Mỗi hàng là một cặp ngoặc nhọn bên trong, các hàng cách nhau bằng dấu phẩy. Bảng m có hàng đầu là 1, 2, 3 và hàng hai là 4, 5, 6.
>
> Truy cập một ô bằng m, ngoặc vuông, số hàng, phẩy, số cột. Luôn là hàng trước, cột sau. Và giống mảng một chiều, chỉ số bắt đầu từ 0. Vậy m ngoặc vuông 1 phẩy 2 là hàng có chỉ số 1, tức hàng thứ hai, cột có chỉ số 2, tức cột thứ ba. Đó là số 6.

**Hiệu ứng:** Lưới 2 × 3 hiện ra; nhãn chỉ số hàng bên trái, chỉ số cột phía trên. m[1, 2]: một vệt sáng chạy dọc hàng 1, một vệt chạy dọc cột 2, giao nhau ở ô 6.

### Cảnh 5 · Đoán trước (04:10 – 04:50)

**Màn hình:** Cùng bảng m. Câu hỏi: `m[0, 1] + m[1, 0]` bằng bao nhiêu? Đếm ngược 5 giây.

**Lời thoại:**

> Bạn thử đoán: m ngoặc vuông 0 phẩy 1, cộng m ngoặc vuông 1 phẩy 0, bằng bao nhiêu? Nhớ: hàng trước, cột sau, và đếm từ 0. [dừng 5 giây]

**Hiệu ứng:** Hai ô liên quan nhấp nháy mờ.

### Cảnh 6 · Giải thích (04:50 – 05:50)

**Màn hình:** Kết quả: `6`.

**Lời thoại:**

> Kết quả là 6. m ngoặc vuông 0 phẩy 1 là hàng đầu, cột thứ hai, chứa 2. m ngoặc vuông 1 phẩy 0 là hàng thứ hai, cột đầu, chứa 4. 2 cộng 4 bằng 6.
>
> Để ý hai ô này nằm ở vị trí đối xứng nhau, vì mình đảo hàng và cột. Nhầm thứ tự hàng cột là lỗi rất phổ biến với mảng hai chiều.

**Hiệu ứng:** Hai ô sáng lên, giá trị bay ra cộng thành 6; một đường chéo mờ cho thấy chúng đối xứng.

### Cảnh 7 · Số hàng, số cột và duyệt cả bảng (05:50 – 07:50)

**Màn hình:**

```csharp
int rows = m.GetLength(0);   // 2
int cols = m.GetLength(1);   // 3
for (int r = 0; r < rows; r++)
{
    for (int c = 0; c < cols; c++)
        Console.Write(m[r, c] + " ");
    Console.WriteLine();
}
```

Kết quả:

```text
1 2 3
4 5 6
```

**Lời thoại:**

> Với mảng hai chiều, Length cho biết tổng số ô, ở đây là 6, nên ít dùng. Để lấy số hàng, bạn dùng m chấm GetLength, ngoặc tròn 0. Số 0 nghĩa là chiều thứ nhất, tức chiều hàng. Số cột là m chấm GetLength của 1, chiều thứ hai.
>
> Để đi qua mọi ô, bạn dùng hai vòng for lồng nhau, đúng như vẽ tam giác ở Level 6. Vòng ngoài với biến r chạy qua từng hàng. Vòng trong với biến c chạy qua từng cột của hàng đó. Mỗi lượt vòng trong in một ô m ngoặc vuông r phẩy c. Hết một hàng thì xuống dòng.
>
> Kết quả in ra đúng hình dạng của bảng: hai hàng, mỗi hàng ba số.

**Hiệu ứng:** GetLength(0) chỉ vào cạnh dọc (2 hàng), GetLength(1) chỉ vào cạnh ngang (3 cột). Khi duyệt, một ô sáng di chuyển từ trái sang phải trong hàng 0, rồi xuống hàng 1; kết quả vẽ dần.

### Cảnh 8 · Thử thay đổi: tổng một hàng (07:50 – 09:00)

**Màn hình:**

```csharp
int tongHang1 = 0;
for (int c = 0; c < cols; c++)
    tongHang1 += m[1, c];
Console.WriteLine(tongHang1);
```

**Lời thoại:**

> Thử tính tổng một hàng. Mình giữ cố định chỉ số hàng là 1, và cho chỉ số cột chạy từ 0 tới hết. Bạn đoán kết quả là bao nhiêu? [dừng 3 giây] Là 15, vì hàng thứ hai gồm 4, 5, 6. Chỉ cần một vòng lặp, vì chỉ có một chiều thay đổi. Nếu muốn tính tổng một cột, bạn làm ngược lại: giữ cố định chỉ số cột, cho chỉ số hàng chạy.

**Hiệu ứng:** Hàng 1 sáng lên, các số 4, 5, 6 lần lượt bay vào giỏ tongHang1; giỏ hiện 15.

### Cảnh 9 · Ba lỗi hay gặp (09:00 – 10:00)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| Lấy nhầm ô | Thứ tự là [hàng, cột] |
| Crash IndexOutOfRangeException khi duyệt | Dùng nhầm GetLength(0) cho cột hoặc ngược lại |
| Gạch đỏ khi viết m[1][2] | Mảng int[,] viết m[1, 2], có dấu phẩy |

**Lời thoại:**

> Ba lỗi hay gặp. Thứ nhất, lấy nhầm ô: bạn đảo thứ tự hàng và cột. Luôn là hàng trước, cột sau. Thứ hai, crash khi duyệt: bạn dùng GetLength của 0 cho vòng cột, hoặc ngược lại. Với bảng không vuông, sai điều này là vượt chỉ số ngay. Thứ ba, viết m ngoặc vuông 1, ngoặc vuông 2 và Rider gạch đỏ: với kiểu mảng có dấu phẩy, phải viết cả hai chỉ số trong một cặp ngoặc vuông, cách nhau dấu phẩy.

**Hiệu ứng:** Mỗi thẻ lật ra khi giọng đọc tới; thẻ đang nói có viền vàng.

### Cảnh 10 · Làm mẫu trong Rider (10:00 – 12:50)

**Màn hình:** Mô phỏng Rider, 6 bước "Bước N/6":

1. Mở Program.cs, Ctrl + A, Delete.
2. Gõ bảng `int[,] m = { { 1, 2, 3 }, { 4, 5, 6 } };`, xuống dòng mỗi hàng cho dễ đọc. In `m[1, 2]`: 6.
3. Gõ `int rows = m.GetLength(0);` và `int cols = m.GetLength(1);`, in hai biến: 2 và 3.
4. Viết hai vòng for lồng nhau in cả bảng. Chạy: 2 hàng.
5. Cố ý đổi vòng ngoài thành `r < cols`: chạy, in 2 hàng rồi crash IndexOutOfRangeException. Sửa lại `r < rows`.
6. Thêm cột tổng: trong vòng ngoài tạo `int tong = 0;`, cộng dồn trong vòng trong, in `$"| {tong}"` trước khi xuống dòng. Chạy: `1 2 3 | 6` và `4 5 6 | 15`.

**Lời thoại:**

> Bây giờ mình làm trong Rider.
>
> Bước một: mở Program chấm xi ét, Control cộng A rồi Delete.
>
> Bước hai: tạo bảng m với hai hàng. Mình viết mỗi hàng trên một dòng riêng để code trông giống cái bảng, dễ đọc hơn. In m ngoặc vuông 1 phẩy 2: được 6.
>
> Bước ba: lấy số hàng bằng GetLength của 0, số cột bằng GetLength của 1. In ra: 2 và 3.
>
> Bước bốn: viết hai vòng for lồng nhau. Vòng ngoài r từ 0 tới nhỏ hơn rows. Vòng trong c từ 0 tới nhỏ hơn cols, in m ngoặc vuông r phẩy c kèm dấu cách. Sau vòng trong, xuống dòng. Chạy: bảng hai hàng.
>
> Bước năm: mình cố ý đổi điều kiện vòng ngoài thành r nhỏ hơn cols. Chạy: hai hàng in ra bình thường, tới r bằng 2 thì crash, vì bảng không có hàng chỉ số 2. Mình sửa lại thành rows.
>
> Bước sáu: thêm tổng mỗi hàng. Ngay đầu vòng ngoài, tạo int tong bằng 0. Trong vòng trong, tong cộng bằng ô hiện tại. Trước khi xuống dòng, in dấu gạch đứng và tong. Chạy: mỗi hàng có tổng của nó ở cuối. Để ý tong được tạo bên trong vòng ngoài, nên mỗi hàng lại bắt đầu từ 0.

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào cách viết bảng nhiều dòng, GetLength(0)/(1), khung Run với lỗi đỏ ở bước 5, vị trí dòng `int tong = 0;` ở bước 6. Phím tắt hiện thành biểu tượng phím.

### Cảnh 11 · Bài tập 7.7 (12:50 – 13:40)

**Màn hình:** Đề bài tập 7.7 "Tổng từng hàng ma trận": cho ma trận 3 × 3, in từng hàng kèm tổng hàng đó, và tổng đường chéo chính.

```csharp
int[,] m = {
    { 1, 2, 3 },
    { 4, 5, 6 },
    { 7, 8, 9 }
};
```

```text
1 2 3 | 6
4 5 6 | 15
7 8 9 | 24
Duong cheo chinh: 15
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải của bài tập 7.7 trên dashboard".

**Lời thoại:**

> Giờ đến bài tập 7.7. Với ma trận ba nhân ba cho sẵn, bạn in từng hàng kèm tổng của hàng đó, giống phần mình vừa làm mẫu, và thêm một dòng cuối là tổng đường chéo chính. Đường chéo chính là các ô đi từ góc trên bên trái xuống góc dưới bên phải: 1, 5 và 9.
>
> Video không giải bài này. Bạn tạm dừng và tự làm. Cần xem lời giải thì bấm nút Bài giải bên cạnh bài tập trên dashboard.

**Hiệu ứng:** Ma trận 3 × 3 với đường chéo 1, 5, 9 tô vàng nhạt; không có code lời giải. Cuối cảnh hiện "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết Level 7 (13:40 – 14:20)

**Màn hình:** Thẻ tóm tắt:

- int[,] m = new int[hang, cot]; hoặc { { ... }, { ... } }
- m[hang, cot] — hàng trước, cột sau, đếm từ 0
- GetLength(0) số hàng · GetLength(1) số cột
- Duyệt: hai vòng for lồng nhau

Bên dưới: "Luyện thêm: 7.11 Ma trận chuyển vị".

**Lời thoại:**

> Tóm lại, mảng hai chiều có dấu phẩy trong ngoặc vuông, truy cập bằng hàng trước, cột sau, đếm từ 0. GetLength của 0 là số hàng, GetLength của 1 là số cột, và duyệt cả bảng bằng hai vòng for lồng nhau. Sau bài tập 7.7, nếu muốn luyện thêm, bạn thử bài 7.11 về ma trận chuyển vị. Hẹn gặp bạn ở Level 8: chuỗi và ký tự.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| GetLength | Ghét leng |
| IndexOutOfRangeException | In đéc ao ốp rên ích xép sần |
| Length | Leng |
| grid | grít |
| rows | râu |
| cols | côn |
| row | râu |
| col | côn |
| tongHang1 | tổng hàng một |
| tong | tổng |
| nums | nam |
| int | in |

## Thông tin dựng video

- The one message: "Mang hai chieu truy cap m[hang, cot]; duyet bang hai vong for long nhau."
- Thư mục: `kich-ban/Level 07 - Bai hoc 2 - Mang hai chieu`
