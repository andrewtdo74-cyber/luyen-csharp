# Kịch bản video – Level 16 · Bài học 1: async / await và Task

## Thông tin chung

| Mục | Nội dung |
|---|---|
| Bài học | Level 16 · async / await và Task (mã `t16a`) |
| Người xem | Đã biết phương thức, kiểu trả về, Func/lambda |
| Mục tiêu sau video | Hiểu Task là việc sẽ xong trong tương lai; viết hàm async Task / async Task<T>; dùng await và Task.Delay; hiểu thứ tự chạy khi có await; chạy nhiều việc cùng lúc bằng Task.WhenAll |
| Thời lượng ước tính | khoảng 16 phút |
| Bài tập cuối video | Bài tập 16.1 "Pha cà phê bất đồng bộ"; bài về nhà 16.2, 16.3 |

## Kịch bản từng cảnh

### Cảnh 1 · Mở đầu (00:00 – 00:35)

**Màn hình:** Logo, "Level 16 · Bài 1", tiêu đề "async / await và Task". Mục tiêu:

- Chờ việc chậm mà không "đứng hình"
- Hiểu thứ tự chạy khi có await
- Làm nhiều việc chờ cùng lúc

**Lời thoại:**

> Chào bạn, chào mừng đến Level 16, level cuối cùng của khóa học. Trong thực tế, chương trình hay phải chờ những việc chậm: đọc file lớn, tải dữ liệu từ mạng. Hôm nay bạn học async và await, cách để chương trình chờ những việc đó một cách thông minh, và làm nhiều việc chờ cùng một lúc.

**Hiệu ứng:** Logo mờ vào; một chiếc đồng hồ cát và nhiều mũi tên chạy song song.

### Cảnh 2 · Nhắc lại (00:35 – 01:15)

**Màn hình:**

```csharp
static string Boil()
{
    // gia su mat 3 phut
    return "Nuoc da soi";
}
```

**Lời thoại:**

> Đến giờ, mọi hàm của bạn đều chạy xong ngay lập tức. Gọi hàm, hàm trả kết quả, chương trình đi tiếp. Nhưng hãy tưởng tượng một hàm mất ba phút, ví dụ đun nước. Trong ba phút đó, chương trình của bạn sẽ làm gì?

**Hiệu ứng:** Hàm Boil có đồng hồ đếm 3 phút; chương trình phía ngoài đứng im.

### Cảnh 3 · Đặt vấn đề: ví dụ pha cà phê (01:15 – 02:10)

**Màn hình:** Hai cách pha cà phê:

- Cách 1: đứng nhìn ấm nước 3 phút, rồi mới xay cà phê 2 phút → 5 phút.
- Cách 2: bật ấm, trong lúc chờ thì xay cà phê → 3 phút.

**Lời thoại:**

> Hãy nghĩ tới việc pha cà phê. Cách thứ nhất: bật ấm rồi đứng nhìn chằm chằm ba phút cho nước sôi, xong mới đi xay cà phê thêm hai phút. Tổng năm phút. Cách thứ hai: bật ấm, và trong lúc chờ nước sôi thì đi xay cà phê. Tổng chỉ ba phút. Người bình thường ai cũng làm cách hai. Chương trình cũng nên như vậy: trong lúc chờ một việc chậm, đừng đứng yên.

**Hiệu ứng:** Hai dòng thời gian: dòng 1 hai đoạn nối tiếp (5 phút), dòng 2 hai đoạn chồng lên nhau (3 phút).

### Cảnh 4 · Task, async, await (02:10 – 04:20)

**Màn hình:**

```csharp
static async Task<string> BoilAsync()
{
    await Task.Delay(300);   // gia lap viec cham 300 ms
    return "Nuoc da soi";
}

string kq = await BoilAsync();
Console.WriteLine(kq);
```

**Lời thoại:**

> Có ba khái niệm. Task là một việc sẽ xong trong tương lai, giống như tờ phiếu hẹn: chưa có kết quả ngay, nhưng hứa sẽ có. Task string là việc sẽ trả về một chuỗi. Task không có gì kèm theo là việc không trả về gì, giống void.
>
> Từ khóa async đặt trước kiểu trả về, cho biết hàm này có bên trong những chỗ phải chờ. Chỉ hàm async mới dùng được await. Theo quy ước, tên hàm async kết thúc bằng chữ Async.
>
> Từ khóa await nghĩa là "chờ việc này xong rồi làm tiếp". Điểm đặc biệt: trong lúc chờ, máy không bị khóa cứng, nó có thể làm việc khác.
>
> Task chấm Delay giả lập một việc chậm, chờ số mili giây cho trước. Trong Program chấm xi ét, bạn dùng được await trực tiếp ở phần code chính.

**Hiệu ứng:** Task hiện như tờ phiếu hẹn có đồng hồ; khi xong, phiếu đổi thành kết quả "Nuoc da soi". Từ khóa async và await tô vàng.

### Cảnh 5 · Đoán trước: thứ tự chạy (04:20 – 05:10)

**Màn hình:**

```csharp
Console.WriteLine("1");
var t = WorkAsync();
Console.WriteLine("3");
await t;
Console.WriteLine("5");

static async Task WorkAsync()
{
    Console.WriteLine("2");
    await Task.Delay(100);
    Console.WriteLine("4");
}
```

Đếm ngược 5 giây.

**Lời thoại:**

> Đây là câu hỏi quan trọng nhất của bài. Để ý dòng thứ hai: gọi WorkAsync nhưng chưa await ngay, mà cất Task vào biến t. Bạn thử đoán: năm con số được in theo thứ tự nào? [dừng 5 giây]

**Hiệu ứng:** Hai khung code (chính và WorkAsync) đặt cạnh nhau; các lệnh in nhấp nháy.

### Cảnh 6 · Giải thích thứ tự (05:10 – 07:00)

**Màn hình:** Kết quả: `1 2 3 4 5` (mỗi số một dòng). Sơ đồ hai làn: làn "code chính" và làn "WorkAsync", mũi tên nhảy qua lại.

**Lời thoại:**

> Thứ tự là 1, 2, 3, 4, 5. Mình đi từng bước.
>
> Code chính in 1. Rồi gọi WorkAsync. Hàm này chạy ngay lập tức cho tới chỗ await đầu tiên: in 2, rồi gặp await Task chấm Delay. Tại đây, WorkAsync nói: "tôi phải chờ, trả quyền điều khiển về cho người gọi trước". Nó trả về một Task chưa xong, cất vào t.
>
> Code chính chạy tiếp, in 3. Rồi tới await t: code chính chờ cho t xong. Sau 100 mili giây, WorkAsync chạy tiếp phần còn lại, in 4, và kết thúc. Lúc đó t xong, code chính đi tiếp, in 5.
>
> Ý quan trọng: gọi một hàm async là bắt đầu công việc; await là chỗ bạn chờ kết quả. Giữa hai thời điểm đó, bạn có thể làm việc khác, như bật ấm rồi đi xay cà phê.

**Hiệu ứng:** Mũi tên chạy trên làn chính (1), nhảy sang làn WorkAsync (2), gặp đồng hồ cát và nhảy về làn chính (3), dừng ở "await t", đồng hồ cát chạy hết, mũi tên trên làn WorkAsync chạy tiếp (4), rồi về làn chính (5).

### Cảnh 7 · Task.WhenAll: chạy cùng lúc (07:00 – 08:40)

**Màn hình:**

```csharp
// Lan luot: 300 + 200 + 100 = 600 ms
string a = await Download("A", 300);
string b = await Download("B", 200);
string c = await Download("C", 100);

// Cung luc: khoang 300 ms
string[] kq = await Task.WhenAll(Download("A", 300), Download("B", 200), Download("C", 100));

static async Task<string> Download(string name, int ms)
{
    await Task.Delay(ms);
    return $"Tai xong {name}";
}
```

**Lời thoại:**

> Giờ mình áp dụng cách pha cà phê thông minh. Ở cách viết đầu, mỗi dòng await Download xong mới tới dòng sau. Ba việc chạy lần lượt: 300 cộng 200 cộng 100, mất 600 mili giây.
>
> Ở cách viết thứ hai, mình gọi cả ba Download trước, để cả ba cùng bắt đầu, rồi dùng Task chấm WhenAll để chờ tất cả cùng xong. Vì ba việc chờ chồng lên nhau, tổng thời gian chỉ bằng việc lâu nhất, khoảng 300 mili giây.
>
> WhenAll trả về một mảng kết quả, và thứ tự trong mảng giữ đúng thứ tự bạn truyền vào, dù việc nào xong trước.

**Hiệu ứng:** Hai dòng thời gian: cách 1 ba thanh nối tiếp (600 ms); cách 2 ba thanh chồng lên nhau cùng bắt đầu (300 ms). Mảng kết quả A, B, C xếp đúng thứ tự.

### Cảnh 8 · Thử thay đổi: quên await (08:40 – 09:40)

**Màn hình:**

```csharp
Console.WriteLine("Bat dau");
WorkAsync();          // quen await
Console.WriteLine("Ket thuc");
```

**Lời thoại:**

> Thử quên await khi gọi WorkAsync, và đây là dòng cuối của chương trình. Bạn đoán số 4 bên trong WorkAsync có được in không? [dừng 3 giây] Rất có thể là không. WorkAsync in 2, gặp chỗ chờ thì trả quyền về, code chính in "Kết thúc" và chương trình kết thúc luôn, không đợi WorkAsync làm nốt. Hãy luôn await những Task mà bạn cần kết quả hoặc cần chúng chạy xong.

**Hiệu ứng:** Làn chính chạy tới cuối và tắt đèn trong khi làn WorkAsync vẫn đang ở đồng hồ cát; số 4 không bao giờ xuất hiện.

### Cảnh 9 · Ba lỗi hay gặp (09:40 – 10:50)

**Màn hình:** Ba thẻ:

| Triệu chứng | Kiểm tra |
|---|---|
| Gạch đỏ ở await | Hàm chứa await phải có async |
| Phần sau của hàm async không chạy | Quên await khi gọi |
| Chạy song song mà vẫn chậm | await từng cái ngay khi gọi → gọi hết trước, rồi Task.WhenAll |

**Lời thoại:**

> Ba lỗi hay gặp. Thứ nhất, Rider gạch đỏ ở chữ await: hàm chứa nó chưa có async. Thứ hai, phần sau của hàm async không chạy hoặc kết quả chưa có: bạn quên await khi gọi. Thứ ba, muốn chạy song song mà vẫn chậm: bạn await từng việc ngay khi gọi, nên chúng vẫn chạy lần lượt. Hãy gọi tất cả trước rồi mới chờ bằng Task chấm WhenAll.

**Hiệu ứng:** Mỗi thẻ lật ra khi giọng đọc tới; thẻ đang nói có viền vàng.

### Cảnh 10 · Làm mẫu trong Rider (10:50 – 14:00)

**Màn hình:** Mô phỏng Rider, 6 bước "Bước N/6":

1. Mở Program.cs, Ctrl + A, Delete.
2. Viết hàm `static Task<string> BoilAsync()` (cố ý thiếu async) có `await Task.Delay(300);`: gạch đỏ dưới await. Alt + Enter → "Make method async": Rider thêm async.
3. Code chính: `Console.WriteLine("Bat dau pha ca phe"); Console.WriteLine(await BoilAsync());`. Chạy: chữ "Nuoc da soi" hiện sau một chút.
4. Viết hàm `Download(name, ms)`; gọi lần lượt 3 lần, đo thời gian bằng `Stopwatch.StartNew()` và in `sw.ElapsedMilliseconds`: khoảng 600.
5. Đổi thành `await Task.WhenAll(Download("A", 300), Download("B", 200), Download("C", 100))`. Chạy: khoảng 300.
6. In mảng kết quả: Tai xong A, B, C đúng thứ tự.

**Lời thoại:**

> Bây giờ mình làm trong Rider.
>
> Bước một: mở Program chấm xi ét, Control cộng A rồi Delete.
>
> Bước hai: viết hàm static Task string BoilAsync, bên trong await Task chấm Delay 300 rồi return "Nước đã sôi". Mình cố ý quên chữ async. Rider gạch đỏ dưới await. Bấm Alt cộng Enter, chọn biến hàm thành async: Rider tự thêm chữ async.
>
> Bước ba: ở code chính, in "Bắt đầu pha cà phê", rồi in kết quả của await BoilAsync. Chạy: dòng đầu hiện ngay, dòng "Nước đã sôi" hiện sau một chút.
>
> Bước bốn: viết hàm Download nhận tên và số mili giây. Ở code chính, tạo đồng hồ bấm giờ bằng Stopwatch chấm StartNew, gọi Download ba lần lần lượt với 300, 200, 100, rồi in thời gian đã chạy: khoảng 600 mili giây.
>
> Bước năm: đổi ba dòng đó thành một dòng await Task chấm WhenAll với cả ba lời gọi. Chạy lại: chỉ khoảng 300 mili giây.
>
> Bước sáu: in mảng kết quả: Tải xong A, B, C, đúng thứ tự truyền vào, dù C xong sớm nhất.

**Hiệu ứng:** Nhãn "Bước N/6". Phóng to vào gạch đỏ dưới await, menu Alt + Enter "Make method async", khung Run với độ trễ, hai con số thời gian 600 và 300 đặt cạnh nhau. Phím tắt hiện thành biểu tượng phím.

### Cảnh 11 · Bài tập 16.1 (14:00 – 14:55)

**Màn hình:** Đề bài tập 16.1 "Pha cà phê bất đồng bộ": viết hai hàm async: `BoilWaterAsync()` chờ 300 ms rồi trả `Nuoc da soi`, `BrewAsync()` chờ 200 ms rồi trả `Da pha xong`. Code chính lần lượt await từng hàm và in kết quả.

```text
Bat dau pha ca phe
Nuoc da soi
Da pha xong
Ca phe da xong!
```

Cuối cảnh: "Tạm dừng và tự làm" · "Lời giải: nút Bài giải của bài tập 16.1 trên dashboard".

**Lời thoại:**

> Giờ đến bài tập 16.1. Bạn viết hai hàm async: BoilWaterAsync chờ 300 mili giây rồi trả về "Nước đã sôi", và BrewAsync chờ 200 mili giây rồi trả về "Đã pha xong". Code chính in dòng bắt đầu, lần lượt await từng hàm và in kết quả, rồi in "Cà phê đã xong".
>
> Video không giải bài này. Bạn tạm dừng và tự làm. Cần xem lời giải thì bấm nút Bài giải bên cạnh bài tập trên dashboard.

**Hiệu ứng:** Đề bài giữ yên. Cuối cảnh hiện "Tạm dừng và tự làm".

### Cảnh 12 · Tổng kết (14:55 – 15:40)

**Màn hình:** Thẻ tóm tắt:

- Task / Task<T>: việc sẽ xong trong tương lai
- async trước kiểu trả về · await chờ mà không khóa
- Gọi hàm async = bắt đầu việc · await = chờ kết quả
- Task.WhenAll: chạy nhiều việc cùng lúc, kết quả giữ thứ tự

Bên dưới: "Bài về nhà: 16.2 Chạy song song · 16.3 Đọc code: thứ tự khi có await".

**Lời thoại:**

> Tóm lại, Task là việc sẽ xong trong tương lai. Hàm async dùng await để chờ mà không khóa chương trình. Gọi hàm async là bắt đầu công việc, await là chỗ chờ kết quả. Và Task chấm WhenAll cho nhiều việc chạy cùng lúc. Sau bài tập 16.1, bạn làm bài về nhà 16.2 và 16.3. Hẹn gặp bạn ở bài sau: event.

**Hiệu ứng:** Thẻ tóm tắt giữ 5 giây; logo mờ dần.

## Phát âm thêm

| Chữ | Đọc là |
|---|---|
| Stopwatch.StartNew | Xtốp guých chấm Xtát Niu |
| ElapsedMilliseconds | I láp xịt Mi li xe cần |
| Make method async | Mếch mé thợt ây xinh |
| BoilWaterAsync | Boi Guo tơ Ây xinh |
| Task.WhenAll | Tát chấm Quen On |
| Task.Delay | Tát chấm Đi lây |
| Task<string> | Tát x trinh |
| BoilAsync | Boi Ây xinh |
| WorkAsync | Guốc Ây xinh |
| BrewAsync | Bru Ây xinh |
| Download | Đao lốt |
| Stopwatch | Xtốp guých |
| WhenAll | Quen On |
| Delay | Đi lây |
| Async | Ây xinh |
| async | ây xinh |
| await | ơ guết |
| Task | Tát |
| Boil | Boi |
| ms | mi li giây |
| sw | ét đắp liu |
| kq | kết quả |
| name | nêm |
| void | voi |
| return | ri tơn |
| static | xta tích |
| Alt + Enter | An cộng En tơ |
| string | x trinh |
| int | in |
| var | va |

## Thông tin dựng video

- The one message: "Goi ham async la bat dau viec, await la cho ket qua; Task.WhenAll de lam nhieu viec cung luc."
- Thư mục: `kich-ban/Level 16 - Bai hoc 1 - async await va Task`
