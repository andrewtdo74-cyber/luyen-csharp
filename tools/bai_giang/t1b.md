--- LESSON t1b | Write và WriteLine — cùng dòng hay xuống dòng
VIDEO: https://youtu.be/QU64H9HovLs
## Bạn sẽ học được gì
- Biết lệnh `Console.Write` khác `Console.WriteLine` ở đâu.
- Chủ động in hai đoạn chữ trên **cùng một dòng** hoặc trên **hai dòng**.
- Tự tìm ra lỗi khi chữ bị dính nhau hoặc rơi xuống sai dòng.

:::note Bạn cần biết trước
Lệnh `Console.WriteLine("...")` ở bài trước: in chữ trong nháy kép rồi xuống dòng.
:::

## 1. "Vị trí viết": chỗ chữ tiếp theo sẽ hiện ra
Hãy hình dung màn hình kết quả là một trang giấy, và có một cây bút đang chờ ở một chỗ trên trang. Mỗi lần in, chữ được viết **tại chỗ cây bút đang đứng**. Chỗ đó gọi là **vị trí viết** (trong Word, nó là cái vạch nhấp nháy khi bạn gõ chữ).

Hai lệnh in chỉ khác nhau ở chỗ: in xong, cây bút **đứng ở đâu**.

:::fig Hình 1. Write giữ cây bút ở cùng dòng, WriteLine đưa cây bút xuống dòng mới
{{compare}}
:::

| Lệnh | In chữ | Sau khi in, vị trí viết ở đâu? |
|---|---|---|
| `Console.Write("...")` | có | **ngay sau chữ vừa in**, cùng dòng |
| `Console.WriteLine("...")` | có | **đầu dòng mới** (giống nhấn Enter) |

Mẹo nhớ tên: `WriteLine` có thêm chữ **Line** (dòng), nghĩa là "viết xong thì sang dòng". `Write` không có chữ Line, nên không sang dòng.

## 2. Ví dụ từng bước
```csharp
Console.Write("Xin ");
Console.WriteLine("chao");
Console.WriteLine("An");
```
**Đoán trước:** ba từ sẽ nằm trên mấy dòng? Viết ra giấy, chạy trong Rider, rồi so với kết quả.

:::reveal Xem kết quả
```text
Xin chao
An
```
:::

:::fig Hình 2. Theo dõi vị trí viết (vạch vàng) sau từng dòng code
{{steps}}
:::

Tự bấm từng bước và nhìn vạch vàng: nó đứng lại cùng dòng, hay nhảy xuống dòng mới?

:::chay Vị trí viết sau Write và WriteLine
Console.Write("Xin ");
Console.WriteLine("chao");
Console.WriteLine("An");
:::

1. `Write("Xin ")` in `Xin ` và **giữ** vị trí viết ngay sau đó, trên dòng 1.
2. `WriteLine("chao")` in `chao` **nối tiếp** vào dòng 1, thành `Xin chao`, rồi đưa vị trí viết xuống dòng 2.
3. `WriteLine("An")` in `An` ở dòng 2, rồi xuống dòng 3.

Quy tắc ngắn gọn: muốn biết một chữ nằm ở dòng nào, hãy nhìn **lệnh ngay trước nó**. Lệnh trước là `Write` thì chữ nối vào cùng dòng. Lệnh trước là `WriteLine` thì chữ bắt đầu ở dòng mới.

## 3. Dấu cách nằm trong nháy kép
`Write` không tự thêm dấu cách. Muốn hai từ cách nhau, **bạn** phải đặt dấu cách **bên trong** dấu nháy:

:::fig Hình 3. Một dấu cách nhỏ quyết định hai từ có dính nhau hay không
{{space}}
:::

Dấu cách đặt ở cuối `"Xin "` hay ở đầu `" chao"` đều được. Dấu cách nằm **ngoài** dấu nháy (ví dụ `Console.Write("Xin") ;`) không có tác dụng gì, vì máy chỉ in phần trong nháy.

## 4. Khi nào dùng Write?
`Write` có ích khi bạn muốn ghép nhiều mẩu chữ thành **một dòng**, ví dụ in nhãn trước rồi in nội dung sau:
```csharp
Console.Write("Ho ten: ");
Console.WriteLine("Andrew");
Console.Write("Nghe nghiep: ");
Console.WriteLine("Bien tap vien");
```
:::reveal Xem kết quả
```text
Ho ten: Andrew
Nghe nghiep: Bien tap vien
```
:::

Ở Level 4, bạn sẽ dùng đúng kiểu này để hỏi người dùng: `Console.Write("Nhap ten: ");` rồi người dùng gõ tên ngay trên cùng dòng đó.

:::warn Dòng cuối cùng nên dùng WriteLine
Nếu lệnh in cuối cùng của chương trình là `Write`, dòng chữ cuối sẽ không có "Enter". Thứ gì in ra sau đó (ví dụ dòng nhắc lệnh khi chạy trong Terminal) sẽ dính ngay sau chữ của bạn. Thói quen tốt: dòng cuối dùng `WriteLine`.
:::

## Lỗi hay gặp
Ba lỗi đầu **không** làm Rider báo đỏ: chương trình vẫn chạy, chỉ có kết quả không như ý. Kéo thanh ở giữa mỗi khung để so kết quả của bản sai và bản đã sửa.

### 1. Hai từ dính nhau
:::doi Thiếu dấu cách bên trong nháy kép
Console.Write("Xin[[]]");
Console.WriteLine("chao");
KQ: Xinchao
---
Console.Write("Xin[[ ]]");
Console.WriteLine("chao");
KQ: Xin chao
:::
`Xinchao` thay vì `Xin chao` → thiếu dấu cách **bên trong** nháy kép. Thêm dấu cách vào cuối `"Xin "`.

### 2. Một chữ rơi xuống dòng sau
:::doi WriteLine ngay trước chữ chao
Console.[[WriteLine]]("Xin ");
Console.WriteLine("chao");
KQ: Xin
KQ: chao
---
Console.[[Write]]("Xin ");
Console.WriteLine("chao");
KQ: Xin chao
:::
Muốn `Xin chao` cùng dòng mà lại ra hai dòng → lệnh **ngay trước** chữ `chao` đang là `WriteLine`. Đổi nó thành `Write`.

### 3. Hai dòng bị dính thành một
:::doi Write ở dòng đầu
Console.[[Write]]("Dong 1");
Console.WriteLine("Dong 2");
KQ: Dong 1Dong 2
---
Console.[[WriteLine]]("Dong 1");
Console.WriteLine("Dong 2");
KQ: Dong 1
KQ: Dong 2
:::
Muốn hai dòng mà lại thành một dòng → lệnh trước đang là `Write`. Đổi thành `WriteLine`.

### 4. Viết sai tên lệnh
:::doi Writeline viết sai chữ hoa
Console.[[Writeline]]("Xin chao");
LOI: 'Console' does not contain a definition for 'Writeline'
---
Console.[[WriteLine]]("Xin chao");
KQ: Xin chao
:::
`Console.write(...)` hoặc `Console.Writeline(...)` → Rider gạch đỏ, báo `'Console' does not contain a definition for ...` ("Console không có lệnh nào tên như vậy"). Viết đúng chữ hoa: `Write`, `WriteLine`.

:::key Mẹo kiểm tra
Đọc code từ trên xuống, và sau mỗi dòng tự hỏi: "vạch vàng đang ở đâu?". Kẻ ra giấy giống Hình 2 nếu cần. Đây là cách người lập trình đọc code.
:::

## Tóm tắt bài học
| Viết | Kết quả |
|---|---|
| `Console.Write("abc");` | in `abc`, vị trí viết ở ngay sau, **cùng dòng** |
| `Console.WriteLine("abc");` | in `abc`, rồi **xuống dòng** |
| `Console.WriteLine();` | chỉ xuống dòng (in dòng trống nếu đang ở đầu dòng) |

- Dấu cách giữa các từ phải nằm **trong** nháy kép.
- Chữ nằm ở dòng nào: nhìn lệnh **ngay trước** nó.

## Tự kiểm tra
:::reveal Câu 1. Đoạn code Console.Write("A"); Console.Write("B"); Console.WriteLine("C"); in ra gì?
```text
ABC
```
Cả ba chữ cùng một dòng, dính nhau vì không có dấu cách.
:::

:::reveal Câu 2. Đoạn code Console.WriteLine("A"); Console.Write("B"); Console.WriteLine("C"); in ra gì?
```text
A
BC
```
Sau `WriteLine("A")` vị trí viết xuống dòng 2. `B` và `C` nối nhau trên dòng 2.
:::

:::reveal Câu 3. Muốn in "Diem: 9" bằng hai lệnh, lệnh đầu in "Diem:", lệnh sau in "9". Viết thế nào?
```csharp
Console.Write("Diem: ");
Console.WriteLine("9");
```
Nhớ dấu cách sau dấu hai chấm, nằm trong nháy kép.
:::

## Thử thay đổi trong Rider
1. Gõ ví dụ ở phần 2. Đổi riêng lệnh đầu từ `Write` thành `WriteLine`. Đoán vị trí của chữ `chao` rồi chạy lại.
2. Khôi phục lệnh cũ, xóa dấu cách sau `Xin`, xem hai từ ghép lại thế nào.
3. Viết 3 lệnh `Write` liên tiếp in `1`, `2`, `3` có dấu cách xen giữa, sao cho kết quả là `1 2 3` trên một dòng.
