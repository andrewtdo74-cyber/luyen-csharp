# Kịch bản video – Level 4 · Bài học 2: TryParse và định dạng số

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 4 · TryParse và định dạng số (mã `t4b`) |
| Người xem | Đã biết ReadLine, int.Parse, double.Parse |
| Mục tiêu sau video | Dùng int.TryParse để đổi chữ sang số mà không crash; đọc kết quả true/false và giá trị out; định dạng số khi in: F2, N0, P1, căn lề {x,5} và {x,-5} |
| Thời lượng ước tính | khoảng 15 phút |
| Bài tập cuối video | Bài tập 4.4 "Quan sát TryParse" (bài về nhà); bài về nhà 4.3 (nhiệm vụ bắt buộc), 4.6 |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 4 · Bài 2", tiêu đề "TryParse và định dạng số". Mục tiêu:

- Đổi chữ sang số mà không crash
- In số có phân cách hàng nghìn, số lẻ
- In bảng căn lề thẳng cột

**Lời thoại:**

> Chào bạn. Ở bài trước, bạn đã thấy chương trình crash khi người dùng gõ chữ thay vì số. Hôm nay mình học cách đổi an toàn bằng TryParse. Sau đó mình học cách in số cho đẹp: có dấu phân cách hàng nghìn, giới hạn số chữ số lẻ, và căn lề thẳng cột như một hóa đơn.

**Hiệu ứng:** Logo mờ vào; ba mục tiêu hiện lần lượt.

### Cảnh 2 · Nhắc lại bài trước (00:35 – 01:20)

**Màn hình:** Khung Run:

```text
Nhap tuoi: hai muoi
Unhandled exception. System.FormatException: ...
```

**Lời thoại:**

> Nhắc lại: int chấm Parse đổi chuỗi "25" thành số 25 rất tốt. Nhưng khi người dùng gõ "hai mươi", Parse không biết đổi, và chương trình dừng hẳn với lỗi FormatException. Người dùng thật thì có thể gõ bất cứ thứ gì, nên mình cần một cách an toàn hơn.

**Hiệu ứng:** Khung Run rung nhẹ; dòng lỗi đỏ được khoanh.

### Cảnh 3 · Đặt vấn đề (01:20 – 02:00)

**Màn hình:** Hai con đường: "Parse: được thì đi tiếp, không được thì ngã (crash)" và "TryParse: thử trước, báo được hay không".

**Lời thoại:**

> Hãy hình dung int chấm Parse như một người đi qua cầu mà không nhìn: cầu tốt thì qua, cầu gãy thì ngã. Mình cần một người cẩn thận hơn: thử bước trước, rồi báo lại "qua được" hay "không qua được", và trong mọi trường hợp đều không ngã. Đó chính là TryParse.

**Hiệu ứng:** Hai nhân vật minh họa; nhân vật Parse rơi khỏi cầu gãy, nhân vật TryParse thử chân rồi giơ biển "không được".

### Cảnh 4 · TryParse hoạt động thế nào (02:00 – 04:00)

**Màn hình:**

```csharp
bool ok1 = int.TryParse("12", out int a);
Console.WriteLine($"{ok1} {a}");   // True 12

bool ok2 = int.TryParse("abc", out int b);
Console.WriteLine($"{ok2} {b}");   // False 0
```

**Lời thoại:**

> int chấm TryParse nhận vào hai thứ. Thứ nhất là chuỗi cần đổi. Thứ hai là chữ out, theo sau là một biến mới, ở đây là out int a. Chữ out nghĩa là "đầu ra": TryParse sẽ cất con số đổi được vào biến này.
>
> Và bản thân TryParse trả về một giá trị bool: true nếu đổi được, false nếu không đổi được. Mình cất giá trị đó vào biến ok1.
>
> Ở ví dụ đầu, chuỗi "12" đổi được, nên ok1 là True và a là 12. Ở ví dụ thứ hai, chuỗi "abc" không đổi được, nên ok2 là False, và b nhận giá trị 0. Quan trọng nhất: cả hai trường hợp, chương trình đều chạy tiếp, không crash.

**Hiệu ứng:** TryParse hiện như một cái máy có hai cửa ra: cửa "true/false" và cửa "out". Với "12": đèn xanh True, số 12 rơi vào hộp a. Với "abc": đèn đỏ False, số 0 rơi vào hộp b.

### Cảnh 5 · Đoán trước (04:00 – 04:45)

**Màn hình:**

```csharp
bool ok = int.TryParse("7.5", out int n);
Console.WriteLine($"{ok} {n}");
```

Đếm ngược 5 giây.

**Lời thoại:**

> Bạn thử đoán: chuỗi "7 chấm 5" là một con số, nhưng có phần lẻ. int chấm TryParse sẽ trả về True hay False, và n bằng bao nhiêu? [dừng 5 giây]

**Hiệu ứng:** Dấu chấm trong "7.5" nhấp nháy.

### Cảnh 6 · Giải thích (04:45 – 06:00)

**Màn hình:** Kết quả: `False 0`. Bên cạnh: `double.TryParse(chuoi, out double x)` với ghi chú "số có phần lẻ — máy đặt vùng Việt Nam thì gõ 7,5".

**Lời thoại:**

> Kết quả là False và 0. Vì int chấm TryParse chỉ chấp nhận số nguyên. "7 chấm 5" có phần lẻ, nên không phải số nguyên, và TryParse báo không đổi được.
>
> Nếu bạn muốn nhận số có phần lẻ, hãy dùng double chấm TryParse với out double. Có một chi tiết cần nhớ: máy đặt vùng Việt Nam hiểu dấu phẩy là dấu thập phân, nên khi chạy chương trình, người dùng nên gõ 7 phẩy 5. Trong code thì bạn vẫn luôn viết dấu chấm.
>
> Ở Level 5 về rẽ nhánh, bạn sẽ dùng kết quả True hoặc False này để chương trình tự quyết định: đổi được thì tính tiếp, không được thì báo người dùng nhập lại.

**Hiệu ứng:** Máy int.TryParse bật đèn đỏ với "7.5"; máy double.TryParse bật đèn xanh. Mũi tên nhỏ chỉ tới "Level 5: if/else".

### Cảnh 7 · Định dạng số khi in (06:00 – 08:00)

**Màn hình:**

```csharp
double p = 1234567.891;
Console.WriteLine($"{p:F2}");      // 1234567.89
Console.WriteLine($"{p:N0}");      // 1,234,568
Console.WriteLine($"{0.256:P1}");  // 25.6%
Console.WriteLine($"[{42,5}]");    // [   42]
Console.WriteLine($"[{42,-5}]");   // [42   ]
```

**Lời thoại:**

> Phần thứ hai: in số cho đẹp. Trong ngoặc nhọn của chuỗi có dấu đô la, sau tên biến bạn có thể thêm dấu hai chấm và một mã định dạng.
>
> F2 nghĩa là in đúng 2 chữ số sau dấu thập phân, có làm tròn: 1 triệu 234 nghìn 567 chấm 891 thành chấm 89. N0 nghĩa là có dấu phân cách hàng nghìn và không có chữ số lẻ, nên thành 1 triệu 234 nghìn 568, đã làm tròn. P1 là phần trăm với 1 chữ số lẻ: 0 chấm 256 thành 25 chấm 6 phần trăm.
>
> Căn lề thì dùng dấu phẩy thay cho dấu hai chấm. Số 42, phẩy 5 nghĩa là in trong một ô rộng 5 ký tự, căn phải, nên có 3 khoảng trắng phía trước. Phẩy âm 5 nghĩa là căn trái, khoảng trắng nằm phía sau. Mình đặt cặp ngoặc vuông chỉ để bạn thấy rõ các khoảng trắng.
>
> Lưu ý: máy đặt vùng Việt Nam sẽ dùng dấu chấm phân cách hàng nghìn và dấu phẩy cho phần lẻ. Cả hai cách đều đúng, và dashboard bỏ qua khác biệt này khi chấm.

**Hiệu ứng:** Mỗi dòng sáng lên; mã định dạng (:F2, :N0, :P1, ,5, ,-5) tô vàng. Ở dòng căn lề, các ô ký tự hiện dạng lưới, khoảng trắng tô màu nhạt.

### Cảnh 8 · Thử thay đổi (08:00 – 09:00)

**Màn hình:**

```csharp
double tong = 105000;
Console.WriteLine($"Tong tien: {tong:N0} VND");
```

Kết quả hiện sau 3 giây: `Tong tien: 105,000 VND`. Sau đó đổi `:N0` thành `:F2`.

**Lời thoại:**

> Thử in tổng tiền một hóa đơn là 105 nghìn với định dạng N0. Bạn đoán kết quả trông thế nào? [dừng 3 giây] "Tổng tiền: 105 nghìn VND", có dấu phân cách sau số 105. Giờ đổi N0 thành F2: kết quả có thêm chấm 00 ở cuối. Với tiền Việt Nam, N0 thường là lựa chọn phù hợp nhất.

**Hiệu ứng:** Mã định dạng đổi từ N0 sang F2; kết quả cập nhật.

### Cảnh 9 · Ba lỗi hay gặp (09:00 – 10:00)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| Gạch đỏ ở TryParse | Thiếu chữ out trước biến |
| TryParse luôn False với số lẻ | int.TryParse chỉ nhận số nguyên → dùng double.TryParse |
| Định dạng không có tác dụng | Thiếu dấu $ hoặc thiếu dấu : trước mã |

**Lời thoại:**

> Ba lỗi hay gặp. Thứ nhất, Rider gạch đỏ ở TryParse: thường là quên chữ out trước biến thứ hai. Thứ hai, TryParse luôn ra False dù người dùng gõ số: có thể họ gõ số có phần lẻ, mà bạn lại dùng int chấm TryParse. Thứ ba, định dạng không có tác dụng: kiểm tra có dấu đô la trước chuỗi, và có dấu hai chấm trước mã định dạng.

**Hiệu ứng:** Mỗi thẻ lật ra khi giọng đọc tới; thẻ đang nói có viền vàng.

### Cảnh 10 · Làm mẫu trong Rider (10:00 – 13:00)

**Màn hình:** Mô phỏng Rider, 6 bước "Bước N/6":

1. Mở Program.cs, Ctrl + A, Delete.
2. Gõ `Console.Write("Nhap: ");` và `string input = Console.ReadLine();`.
3. Cố ý gõ `bool ok = int.TryParse(input, int n);` (thiếu out): Rider gạch đỏ. Thêm `out`: hết lỗi.
4. Gõ `Console.WriteLine($"Chuyen duoc? {ok}");` và `Console.WriteLine($"Gia tri: {n}");`. Chạy, gõ `12`: True, 12. Chạy lại, gõ `abc`: False, 0 — không crash.
5. Gõ `double gia = 35000; int soLy = 3; double tong = gia * soLy;` và `Console.WriteLine($"Tong: {tong:N0} VND");`.
6. Chạy: `Tong: 105,000 VND` (hoặc 105.000 nếu máy đặt vùng Việt Nam).

**Lời thoại:**

> Bây giờ mình làm trong Rider.
>
> Bước một: mở Program chấm xi ét, Control cộng A rồi Delete.
>
> Bước hai: hỏi "Nhập" và cất những gì người dùng gõ vào biến input kiểu string.
>
> Bước ba: viết bool ok bằng int chấm TryParse, trong ngoặc là input, phẩy, int n. Mình cố ý quên chữ out. Rider gạch đỏ ngay. Thêm chữ out trước int n, lỗi biến mất.
>
> Bước bốn: in hai dòng: "Chuyển được không" kèm giá trị ok, và "Giá trị" kèm n. Chạy, gõ 12: thấy True và 12. Chạy lại, lần này gõ abc: thấy False và 0. Chương trình không crash như khi dùng Parse.
>
> Bước năm: thử định dạng. Tạo giá bằng 35 nghìn, số ly bằng 3, tổng bằng giá nhân số ly. In tổng với định dạng N0 và chữ VND.
>
> Bước sáu: chạy, thấy 105 nghìn có dấu phân cách. Máy của bạn có thể hiện dấu chấm thay vì dấu phẩy, tùy cài đặt vùng; cả hai đều đúng.

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào chỗ thiếu chữ out (gạch đỏ), khung Run ở hai lần chạy (đặt cạnh nhau), mã định dạng N0. Phím tắt hiện thành biểu tượng phím.

### Cảnh 11 · Bài tập 4.4 (13:00 – 13:50)

**Màn hình:** Đề bài tập 4.4 "Quan sát TryParse" (bài về nhà): nhập một chuỗi bất kỳ, dùng int.TryParse thử chuyển sang số, in kết quả theo mẫu. Chạy 2 lần: nhập `12`, rồi nhập `abc`.

```text
Nhap: abc
Chuyen duoc? False
Gia tri: 0
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải trên dashboard (bài về nhà: xem lời giải sẽ tính 0 điểm)".

**Lời thoại:**

> Bài học này không có bài tập hướng dẫn riêng, nên mình giới thiệu luôn bài 4.4 trong phần Bài về nhà. Bạn nhập một chuỗi bất kỳ, dùng int chấm TryParse thử đổi sang số, rồi in ra "Chuyển được không" và "Giá trị" theo đúng mẫu. Chạy hai lần: một lần gõ 12, một lần gõ abc, và so sánh.
>
> Video không giải bài này. Bạn tạm dừng và tự làm. Vì đây là bài về nhà, nếu mở nút Bài giải thì bài sẽ tính 0 điểm, nên hãy cố tự làm trước.

**Hiệu ứng:** Đề bài giữ yên, chữ abc có màu khác (người dùng gõ). Cuối cảnh hiện "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết Level 4 (13:50 – 14:30)

**Màn hình:** Thẻ tóm tắt:

- int.TryParse(chuoi, out int n): true/false, không crash
- {x:F2} 2 số lẻ · {x:N0} phân cách nghìn · {x:P1} phần trăm
- {x,5} căn phải · {x,-5} căn trái

Bên dưới: "Bài về nhà: 4.3 Hóa đơn cà phê (nhiệm vụ bắt buộc) · 4.4 · 4.6 Bảng điểm căn lề".

**Lời thoại:**

> Tóm lại, int chấm TryParse thử đổi chữ sang số, trả về true hoặc false, cất số vào biến out, và không bao giờ crash. Khi in, F2 giữ hai số lẻ, N0 có phân cách hàng nghìn, P1 in phần trăm, còn phẩy 5 và phẩy âm 5 để căn lề. Bạn mở tab Bài về nhà làm bài 4.3, 4.4 và 4.6. Bài 4.3 là nhiệm vụ bắt buộc để mở Level 5. Hẹn gặp bạn ở Level 5: rẽ nhánh với if và else.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| int.TryParse | in chấm Trai pác |
| double.TryParse | đấp bồ chấm Trai pác |
| TryParse | Trai pác |
| int.Parse | in chấm Pác |
| Parse | Pác |
| FormatException | Pho mát ích xép sần |
| out | ao |
| bool | bun |
| True | Tru |
| False | Phôn |
| true | tru |
| false | phôn |
| abc | a bê xê |
| input | in pút |
| F2 | ép hai |
| N0 | en không |
| P1 | pê một |
| VND | việt nam đồng |
| crash | cra sờ |
| string | x trinh |
| int | in |
| double | đấp bồ |

## Thông tin dựng video

- The one message: "TryParse thu doi chu sang so, tra ve true/false va khong bao gio crash."
- Thư mục: `kich-ban/Level 04 - Bai hoc 2 - TryParse va dinh dang so`
