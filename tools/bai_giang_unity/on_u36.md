PHUT: 15
TOINAY: Hôm nay bảo vệ dự án. Phần ôn này không có kiến thức mới, chỉ giúp bạn nói về code của mình cho gọn và trả lời được những câu hay bị hỏi.

=== Y Giải thích một đoạn code trong ba câu
Theo thứ tự: nó **để làm gì**, nó **nhận gì và đưa ra gì**, và **chỗ nào đáng chú ý**. Thử với đoạn này:

```csharp
Console.WriteLine(TinhDiem(3));
Console.WriteLine(TinhDiem(5));

int TinhDiem(int soO)
{
    int coBan = soO * 10;
    int thuong = soO > 3 ? (soO - 3) * 20 : 0;
    return coBan + thuong;
}
```
```text
30
90
```

:::reveal Một cách trả lời mẫu
"Phương thức này tính điểm cho một lần khớp trong Match-3. Nó nhận số ô khớp và trả về số điểm. Chỗ đáng chú ý là từ ô thứ tư trở đi, mỗi ô được thưởng thêm 20 điểm để khuyến khích người chơi tạo chuỗi dài."

Không cần đọc từng dòng. Người nghe nhìn thấy code rồi, họ cần biết **vì sao** bạn viết như vậy.
:::

=== Y Những câu hay bị hỏi
Che cột bên phải lại, tự trả lời trước:

| Câu hỏi | Ý cần có |
|---|---|
| Vì sao dùng `enum` cho trạng thái? | Mỗi lúc chỉ ở một trạng thái, gõ sai tên thì báo lỗi ngay |
| Vì sao dùng event ở đây? | Nơi báo không cần biết ai nghe, thêm người nghe không phải sửa code cũ |
| Vì sao để số liệu trong ScriptableObject? | Sửa số không đụng tới code, nhiều vật dùng chung một file |
| Interface khác kế thừa chỗ nào? | "Làm được việc" khác với "là một loại" |
| `Time.deltaTime` để làm gì? | Tốc độ như nhau trên máy mạnh và máy yếu |
| Nếu làm lại, bạn đổi điều gì? | Chọn **một** điều thật, kèm lý do |

:::key Khi không biết câu trả lời
Nói thẳng phần bạn biết, phần bạn chưa chắc, và cách bạn sẽ kiểm tra: "Em nghĩ là do thứ tự chạy, em sẽ đặt Debug.Log ở hai nơi để xem cái nào chạy trước." Cách tìm ra câu trả lời cũng là điều người chấm muốn thấy.
:::

=== Y Trước giờ trình bày
1. Mở project, bấm Play và chơi trọn một ván trên đúng máy sẽ dùng để trình bày.
2. Console không còn lỗi màu đỏ.
3. Mở sẵn hai hoặc ba script bạn tự hào nhất.
4. Quay sẵn một video chơi thử ngắn, phòng khi máy trục trặc.
5. Chuẩn bị câu mở đầu: game tên gì, người chơi làm gì, điểm riêng của nó là gì.

=== HOI
--- Giám khảo hỏi "đoạn này làm gì?". Cách mở đầu nào tốt nhất?
- "Dòng 1 khai báo biến i, dòng 2 là vòng for..."
+ "Đoạn này tìm mọi bộ ba giống nhau trên bàn cờ"
- "Em lấy đoạn này trên mạng"
VISAO: Nói mục đích trước, chi tiết sau. Có dùng code tham khảo thì cứ nói thật, miễn là bạn giải thích được nó.
--- Đoạn code này in ra gì?
```csharp
int combo = 1;
int diem = 0;
for (int luot = 1; luot <= 3; luot++)
{
    diem += 10 * combo;
    combo++;
}
Console.WriteLine(diem);
```
- `30`
+ `60`
- `40`
VISAO: Ba lượt cộng 10, 20, rồi 30. Tập đọc ra kết quả bằng miệng như thế này, vì giám khảo có thể hỏi "nếu đổi số này thì sao?".
--- Đang trình bày thì game gặp lỗi. Làm gì trước?
- Tắt đi và xin lỗi
+ Đọc thông báo trong Console, nói lỗi nằm ở đâu, rồi chuyển sang video dự phòng
- Bấm Play lại nhiều lần
VISAO: Bình tĩnh đọc được lỗi chứng tỏ bạn hiểu code của mình. Video dự phòng giúp phần còn lại không bị dừng.

=== LAM Tập nói về code của bạn
Viết một chương trình nhỏ chứa ba câu mở đầu cho phần trình bày, mỗi câu là một phần tử trong mảng, in ra kèm số thứ tự. Ví dụ:
```text
1. Game cua em la Match-3 ket hop danh quai.
2. Khop cang dai thi don danh cang manh.
3. Phan em tu hao nhat la he thong combo.
```
In xong, đọc to ba câu của **chính bạn** và bấm giờ. Mục tiêu là dưới 30 giây.
GOIY: Dùng vòng `for` với `i + 1` để có số thứ tự.
GIAI:
```csharp
string[] cau =
{
    "Game cua em la Match-3 ket hop danh quai.",
    "Khop cang dai thi don danh cang manh.",
    "Phan em tu hao nhat la he thong combo.",
};

for (int i = 0; i < cau.Length; i++)
{
    Console.WriteLine($"{i + 1}. {cau[i]}");
}
```
```text
1. Game cua em la Match-3 ket hop danh quai.
2. Khop cang dai thi don danh cang manh.
3. Phan em tu hao nhat la he thong combo.
```
Nội dung ba câu trên chỉ là ví dụ. Hãy thay bằng câu nói về đúng game của bạn. Chúc bạn bảo vệ tốt.
