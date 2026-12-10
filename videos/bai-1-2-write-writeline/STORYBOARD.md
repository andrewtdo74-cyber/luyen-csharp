---
format: 1920x1080
duration: ~9.5min (theo độ dài giọng thật; kịch bản ước 14 phút)
message: "Write in xong thì ở lại cùng dòng, WriteLine in xong thì xuống dòng"
arc: Mở đầu → Nhắc bài cũ → Vấn đề → Giảng → Đoán → Giải thích → Khoảng trắng → Thử sửa → Lỗi hay gặp → Làm mẫu → Bài tập → Tổng kết
audience: Người chưa từng lập trình, đã xem video "Console.WriteLine — in một dòng"
mode: collaborative
---

Nền trang sổ kẻ dòng, chrome (logo Luyện C#, nhãn bài, thanh tiến độ 12 đoạn) và 12 file giọng nằm ở
`index.html`, liên tục qua các cảnh. Mỗi cảnh là một sub-composition trong suốt; nội dung vào khi cảnh bắt
đầu và ra trong 0,4 s cuối. Mọi điểm "sáng lên đúng lúc giọng đọc tới" lấy mốc từ
`assets/voice/canh-NN.words.json`. Độ dài cảnh = độ dài giọng + 1 s nghỉ (cảnh 11 +3 s, cảnh 12 +5 s).

## Frame 1: Mở đầu (0–27.3s)

- act: Mở đầu
- status: animated
- src: compositions/s01-mo-dau.html
- duration: 27.3s
- scene: Logo "Luyện C#" giữa màn hình → "Level 1 · Bài 2", tiêu đề "Write và WriteLine"; tiêu đề lên góc trái, 2 mục tiêu hiện lần lượt
- motion: blueprint titlecard-reveal + rules css-marker-patterns (highlighter dưới "WriteLine"), waterfall-entry (2 mục tiêu)
- voiceover: "Chào bạn, mừng bạn quay lại với Luyện C#…"

Logo mờ vào giữa khung, thu nhỏ trượt lên góc trái thành logo chrome. Tiêu đề lớn bên trái, hai mục tiêu
đánh số 1–2 ở nửa phải, mỗi mục hiện đúng lúc giọng nói "cùng một dòng" / "tách ra hai dòng".

## Frame 2: Nhắc lại bài trước (27.3–86.5s)

- act: Nhắc bài cũ
- status: animated
- src: compositions/s02-nhac-lai.html
- duration: ~55s
- scene: Lệnh Console.WriteLine("Mot"); tách 5 mảnh có nhãn; sau đó khung code trái, trang console phải, mũi tên nối dòng code → dòng kết quả
- motion: rules discrete-text-sequence (5 mảnh sáng lần lượt), css-marker-patterns, svg-path-draw (mũi tên), typewriter-reveal (output)

Pha A: dòng lệnh phóng lớn giữa khung, 5 mảnh tách ra kèm nhãn (cửa sổ · của · viết một dòng · thứ cần in ·
hết lệnh), mảnh đang nói có dải vàng. Pha B: dòng lệnh thu lên thành dải giải phẫu nhỏ ở trên; khung code
2 dòng bên trái, trang console bên phải; mỗi dòng code sáng lên, dòng output tương ứng hiện ra, nối bằng mũi
tên mảnh. Chốt: "Bao nhiêu lệnh WriteLine = bấy nhiêu dòng".

## Frame 3: Đặt vấn đề (86.5–114.5s)

- act: Vấn đề
- status: animated
- src: compositions/s03-van-de.html
- duration: 28.0s
- scene: Thẻ nhãn quầy hàng "Ma A01" + câu hỏi; thử 2 lệnh WriteLine → kết quả 2 dòng "Ma" / "A01" với dấu gạch đỏ
- motion: rules spring-pop-entrance (thẻ nhãn), css-marker-patterns, typewriter-reveal

Bên trái: thẻ nhãn có lỗ xỏ dây, "Ma" và "A01" trong hai ô có chú thích "nhãn" / "mã số (hay thay đổi)",
câu hỏi bên dưới. Bên phải: khung code thử 2 lệnh WriteLine, trang console hiện "Ma" rồi "A01" rơi xuống
dòng 2, gạch chéo đỏ nhỏ. Chốt: "Cần một lệnh in mà không xuống dòng".

## Frame 4: Write và hình ảnh cây bút (114.5–170.6s)

- act: Giảng
- status: animated
- src: compositions/s04-cay-but.html
- duration: ~55s
- scene: Hai trang giấy kẻ dòng song song: Write (bút đứng sau "Xin ") và WriteLine (bút nhảy xuống đầu dòng 2); phím Enter bị gạch / phím Enter
- motion: blueprint comparison-split + rules typewriter-reveal (bút viết), css-marker-patterns ("Line" tô vàng)

Hai cột so sánh, mỗi cột: nhãn lệnh lớn (`Console.Write("...")` / `Console.WriteLine("...")`), một trang
giấy có cây bút vàng, dòng chú thích "Sau đó cây bút ở: ngay sau chữ vừa in, cùng dòng" / "đầu dòng kế
tiếp". Cuối cảnh: phím Enter gạch mờ dưới Write, phím Enter sáng dưới WriteLine.

## Frame 5: Đoán trước (170.6–194.4s)

- act: Đoán
- status: animated
- src: compositions/s05-doan.html
- duration: ~20s
- scene: Khung code 3 dòng; trang console trống với dấu hỏi lớn và cây bút nhấp nháy; đồng hồ đếm ngược 5 giây ở góc
- motion: rules typewriter-reveal (code), counting-dynamic-scale (đếm 5→0), sine-wave-loop (bút nhấp nháy)

Câu hỏi bên trên: "Ba từ Xin, chào, An nằm trên mấy dòng? Từ nào đi cùng từ nào?". Nhãn "Tạm dừng video,
viết ra giấy" kèm biểu tượng tạm dừng. Đếm ngược chạy đúng 5 giây lặng trong file giọng.

## Frame 6: Giải thích từng dòng (194.4–256.1s)

- act: Giải thích
- status: animated
- src: compositions/s06-giai-thich.html
- duration: ~55s
- scene: Cùng code cảnh 5; dòng đang giảng sáng, dòng khác mờ; console hiện dần "Xin chao" / "An", cây bút di chuyển; ô vàng đánh dấu dấu cách; nhãn "Bút đang ở: dòng N"
- motion: rules discrete-text-sequence (dòng sáng lần lượt), typewriter-reveal, css-marker-patterns

Ba nhịp, mỗi nhịp một dòng code, đúng lúc giọng nói "Dòng một / Dòng hai / Dòng ba". Chip "Bút đang ở:
dòng 1 → 2 → 3" cập nhật. Chốt: hai dòng "Xin chao", "An" và câu hỏi then chốt "Viết xong, cây bút đi đâu?".

## Frame 7: Khoảng trắng quan trọng thế nào (256.1–300.3s)

- act: Khoảng trắng
- status: animated
- src: compositions/s07-khoang-trang.html
- duration: ~42s
- scene: Ba bản A, B, C cạnh nhau, mỗi bản code + kết quả; dấu cách thành ô vàng "dấu cách"; "Xinchao" rung nhẹ; dải dưới: Console.Write( "Xin" ); với khoảng trắng ngoài nháy gạch mờ "không in"
- motion: blueprint comparison-split + rules coordinate-target-zoom (phóng vào chuỗi), css-marker-patterns, nudge-curve (rung)

Ba thẻ đánh nhãn A / B / C, hiện lần lượt theo giọng. Mỗi thẻ: 2 dòng code nhỏ, kết quả lớn bên dưới.
Bản B có viền đỏ ở kết quả. Dải cuối cảnh minh họa khoảng trắng ngoài nháy kép.

## Frame 8: Thử thay đổi (300.3–338.1s)

- act: Thử sửa
- status: animated
- src: compositions/s08-thu-sua.html
- duration: ~34s
- scene: Code cảnh 5, chữ "Line" gõ thêm vào lệnh đầu (tô vàng); 3 giây chờ; console hiện 3 dòng "Xin" / "chao" / "An"
- motion: rules typewriter-reveal (gõ "Line"), css-marker-patterns, discrete-text-sequence

Bên cạnh kết quả mới là bóng mờ kết quả cũ (2 dòng) để so sánh; nhãn "Đổi 4 ký tự: 2 dòng → 3 dòng". Cuối
cảnh: thói quen "Sửa một chỗ → đoán trước → chạy kiểm tra" thành 3 bước nhỏ.

## Frame 9: Ba lỗi hay gặp (338.1–367.4s)

- act: Lỗi hay gặp
- status: animated
- src: compositions/s09-loi.html
- duration: ~29s
- scene: Ba thẻ ngang: triệu chứng + minh họa nhỏ + "Kiểm tra:"; thẻ đang nói có viền vàng
- motion: blueprint grid-card-assemble + rules hacker-flip-3d (lật thẻ), css-marker-patterns

Thẻ 1 "Hai từ dính nhau" (minh họa Xinchao) · Thẻ 2 "Một chữ rơi xuống dòng sau" (chao rơi xuống) ·
Thẻ 3 "Rider gạch đỏ, không chạy" (gạch đỏ dưới code). Mỗi thẻ lật ra đúng lúc giọng nói "Thứ nhất / hai / ba".

## Frame 10: Làm mẫu trong Rider (367.4–493.2s)

- act: Làm mẫu
- status: animated
- src: compositions/s10-rider.html
- duration: ~2 phút
- scene: Cửa sổ Rider dark mô phỏng: cây file, editor, gợi ý code, nút Run, khung Run, gạch đỏ lỗi; nhãn "Bước N/6"; phím tắt hiện trên màn hình; con trỏ chuột có vòng vàng khi nhấp
- motion: blueprint cursor-ui-demo + rules coordinate-target-zoom (phóng vào vùng thao tác), cursor-click-ripple, typewriter-reveal

6 bước theo kịch bản: mở Program.cs → Ctrl+A, Delete → gõ Console. + gợi ý Write/WriteLine + tự đóng
ngoặc/nháy + End + ; → hai lệnh WriteLine → Run (Shift+F10) và khung Run với "Process finished with exit code
0." → xóa dấu chấm phẩy, gạch đỏ, tooltip "; expected", gõ lại.

## Frame 11: Bài tập: Nhãn gian hàng (493.2–531s)

- act: Bài tập
- status: animated
- src: compositions/s11-bai-tap.html
- duration: ~34s
- scene: Đề bài 1.3, kết quả cần đạt "Ma A01" / "Da nhan", yêu cầu dùng hai lệnh riêng; cuối cảnh dải "Tạm dừng và tự làm" + "Lời giải: nút Bài giải của bài 1.3 trên dashboard"
- motion: rules waterfall-entry, css-marker-patterns, spring-pop-entrance (dải tạm dừng)

Không có gợi ý hay code lời giải. Dải tạm dừng giữ 3 s cuối.

## Frame 12: Tổng kết và bài về nhà (531–574.1s)

- act: Tổng kết
- status: animated
- src: compositions/s12-tong-ket.html
- duration: ~40s
- scene: Thẻ tóm tắt 2 dòng Write / WriteLine; "Bài về nhà: 1.7 Đọc code · 1.8 Danh thiếp · 1.9 Sửa lỗi chữ bị dính"; "Bài sau: ký tự đặc biệt trong chuỗi"; logo mờ dần
- motion: blueprint titlecard-reveal + rules waterfall-entry, css-marker-patterns

Thẻ tóm tắt giữ yên 5 s cuối để người xem chụp lại; logo "Luyện C#" mờ dần ở cuối.
