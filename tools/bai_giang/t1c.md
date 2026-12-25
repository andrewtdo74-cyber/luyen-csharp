--- LESSON t1c | Ký tự đặc biệt trong chuỗi
VIDEO: https://youtu.be/Oapcil9wY5E
## Bạn sẽ học được gì
- In được những ký tự không gõ thẳng vào chuỗi được: xuống dòng, tab, dấu nháy kép, dấu `\`.
- In nhiều dòng chỉ bằng **một** lệnh.
- Tránh bẫy khi in đường dẫn thư mục Windows như `D:\HocCSharp`.

:::note Từ mới: chuỗi
Phần chữ nằm giữa hai dấu nháy kép, như `"Xin chao"`, gọi là **chuỗi** (tiếng Anh: string). Từ bài này trở đi chúng ta dùng từ "chuỗi" cho gọn.
:::

## 1. Vấn đề: có những thứ không gõ thẳng vào chuỗi được
Thử nghĩ xem, làm sao in ra câu: `Anh ay noi "Hello"`? Nếu viết:
```csharp
Console.WriteLine("Anh ay noi "Hello"");
```
máy sẽ hiểu dấu nháy trước chữ `Hello` là **dấu nháy đóng chuỗi**, nên chuỗi chỉ còn `"Anh ay noi "`, phần sau thành lộn xộn và Rider báo lỗi đỏ.

Tương tự, bạn không thể nhấn Enter ở giữa chuỗi để xuống dòng. Vì vậy C# có một cách viết riêng cho những ký tự "khó" này.

## 2. Dấu `\`: "ký tự ngay sau tôi là ký tự đặc biệt"
Trong chuỗi, dấu gạch ngược `\` (phím ngay trên phím Enter) là một **tín hiệu**: nó báo cho máy biết ký tự đứng ngay sau nó có nghĩa đặc biệt. Cặp hai ký tự này gọi là **escape sequence** (tạm dịch: ký tự thoát).

| Viết trong chuỗi | In ra | Nhớ bằng |
|---|---|---|
| `\n` | xuống dòng | **n**ew line (dòng mới) |
| `\t` | một khoảng tab (nhảy cột) | **t**ab |
| `\"` | dấu nháy kép `"` | nháy này là chữ, không phải đóng chuỗi |
| `\\` | một dấu `\` | gạch ngược của gạch ngược |

:::fig Hình 1. Hai ký tự \ và n gộp lại thành MỘT lệnh xuống dòng
{{escape}}
:::

Ví dụ đầy đủ:
```csharp
Console.WriteLine("Dong 1\nDong 2");
Console.WriteLine("Ten:\tAndrew");
Console.WriteLine("Anh ay noi \"Hello\"");
Console.WriteLine("C:\\Users\\Andrew");
```
:::reveal Xem kết quả
```text
Dong 1
Dong 2
Ten:    Andrew
Anh ay noi "Hello"
C:\Users\Andrew
```
:::

Bấm từng bước để thấy **một** lệnh có thể in ra hai dòng, hoặc nhảy cột:

:::chay Mỗi lệnh có một ký tự đặc biệt
Console.WriteLine("Dong 1\nDong 2");   //? Ở giữa chuỗi có `\n` nên chữ `Dong 2` rơi xuống dòng mới.
Console.WriteLine("Ten:\tAndrew");   //? `\t` đẩy chữ `Andrew` tới mốc cột kế tiếp.
Console.WriteLine("Anh ay noi \"Hello\"");   //? Mỗi `\"` in ra một dấu nháy.
Console.WriteLine("C:\\Users\\Andrew");   //? Mỗi `\\` in ra một dấu gạch ngược.
:::

## 3. `\n`: nhiều dòng trong một lệnh
`\n` có tác dụng giống hệt nhấn Enter. Đặt nó ở đâu trong chuỗi, máy xuống dòng ở đó:
```csharp
Console.WriteLine("A\nB\nC");
```
in ra 3 dòng `A`, `B`, `C`. Muốn có dòng trống ở giữa thì đặt hai `\n` liền nhau: `"Mot\n\nHai"`.

Không có dấu cách nào quanh `\n`. Viết `"A \n B"` thì dòng `A ` có thừa một dấu cách ở cuối, và dòng ` B` bị thụt vào một ô.

## 4. `\t`: nhảy tới cột kế tiếp
`\t` không phải "một số dấu cách cố định". Nó đưa vị trí viết nhảy tới **mốc cột kế tiếp**. Trong cửa sổ kết quả, các mốc thường cách nhau 8 ô. Nhờ vậy những dòng có nhãn ngắn dài khác nhau vẫn thẳng cột:

:::fig Hình 2. Tab nhảy tới mốc kế tiếp (0, 8, 16...), nên các cột thẳng hàng
{{tab}}
:::

Nhãn dài hơn 8 ký tự (như `Nghe nghiep:`) sẽ nhảy tới mốc 16, làm cột bị lệch. Khi đó bạn có thể dùng hai `\t` cho các dòng ngắn, hoặc rút ngắn nhãn.

## 5. In dấu `\` và đường dẫn thư mục
Vì `\` là tín hiệu đặc biệt, muốn in chính nó bạn phải viết **hai lần**: `\\`. Đây là bẫy rất hay gặp khi in đường dẫn Windows:

:::fig Hình 3. Bẫy đường dẫn: \n và \t bị hiểu nhầm
{{trap}}
:::

Có hai cách sửa:
- Gấp đôi mọi dấu `\`: `"D:\\new\\tai lieu"`.
- Đặt `@` ngay trước dấu nháy mở: `@"D:\new\tai lieu"`. Với chuỗi có `@`, máy **tắt** tín hiệu `\`, in mọi thứ y nguyên. Cách này gọn hơn cho đường dẫn.

:::warn Chuỗi @ không dùng được \n, \t
Trong chuỗi có `@`, `\n` chỉ là hai ký tự `\` và `n` bình thường. Muốn in dấu nháy kép trong chuỗi `@`, viết hai dấu nháy liền nhau: `@"Anh ay noi ""Hello"""`.
:::

## Lỗi hay gặp
Kéo thanh ở giữa mỗi khung để so bản sai (bên trái) với bản đã sửa (bên phải).

### 1. Dấu nháy bên trong chuỗi không có `\`
:::doi Nháy kép bên trong chuỗi
Console.WriteLine("Anh ay noi [["]]Hello[["]]");
LOI: Syntax error, ',' expected
---
Console.WriteLine("Anh ay noi [[\"]]Hello[[\"]]");
KQ: Anh ay noi "Hello"
:::
`Console.WriteLine("Anh ay noi "Hello"");` → Rider gạch đỏ (thường báo `Syntax error, ',' expected`). Sửa: `\"Hello\"`.

### 2. Một dấu `\` đứng trước chữ không đặc biệt
:::doi Dấu \ trong đường dẫn
Console.WriteLine("C:[[\U]]sers\Andrew");
LOI: Unrecognized escape sequence
---
Console.WriteLine([[@]]"C:\Users\Andrew");
KQ: C:\Users\Andrew
:::
`Console.WriteLine("C:\Users\Andrew");` → Rider báo `Unrecognized escape sequence` ("ký tự thoát không hợp lệ"), vì `\U` không phải ký tự đặc biệt nào. Sửa: `\\` hoặc dùng `@`.

### 3. Chạy được nhưng kết quả lạ
:::doi \n và \t tình cờ là ký tự đặc biệt
Console.WriteLine("D:[[\n]]ew[[\t]]ai lieu");
KQ: D:
KQ: ew	ai lieu
---
Console.WriteLine([[@]]"D:\new\tai lieu");
KQ: D:\new\tai lieu
:::
`"D:\new\tai lieu"` không báo lỗi, nhưng in ra hai dòng lộn xộn (Hình 3), vì `\n` và `\t` tình cờ là ký tự đặc biệt thật. Thấy đường dẫn in ra bị mất chữ hoặc xuống dòng bất thường, hãy kiểm tra dấu `\`.

### 4. Gõ nhầm dấu `/` thay vì `\`
:::doi Gạch xuôi / và gạch ngược \
Console.Write("Dong 1[[/n]]Dong 2");
KQ: Dong 1/nDong 2
---
Console.Write("Dong 1[[\n]]Dong 2");
KQ: Dong 1
KQ: Dong 2
:::
`/n` không phải xuống dòng. Máy in đúng hai ký tự `/n`. Ký tự đặc biệt luôn dùng gạch **ngược** `\` (phím trên Enter).

## Tóm tắt bài học
| Viết | In ra |
|---|---|
| `\n` | xuống dòng |
| `\t` | tab, nhảy tới mốc cột kế tiếp |
| `\"` | `"` |
| `\\` | `\` |
| `@"C:\thu muc"` | in y nguyên, `\` không còn đặc biệt |

## Tự kiểm tra
:::reveal Câu 1. Console.WriteLine("1\n2\n3"); in ra mấy dòng?
**3 dòng**: `1`, `2`, `3`.
:::

:::reveal Câu 2. Viết lệnh in ra đúng dòng: Cau "Xin chao" co 8 ky tu
`Console.WriteLine("Cau \"Xin chao\" co 8 ky tu");`
:::

:::reveal Câu 3. Hai cách in đường dẫn E:\Hoc CSharp\bai1 là gì?
`Console.WriteLine("E:\\Hoc CSharp\\bai1");` hoặc `Console.WriteLine(@"E:\Hoc CSharp\bai1");`
:::

## Thử thay đổi trong Rider
1. Bỏ một dấu `\` trong `"C:\\Users"` rồi chạy: đọc lỗi Rider báo, sau đó sửa lại.
2. Dùng một lệnh `WriteLine` duy nhất để in 3 dòng `A`, `B`, `C`.
3. In bảng 3 dòng `Ten`, `Tuoi`, `Que` cùng giá trị, dùng `\t` cho thẳng cột.
