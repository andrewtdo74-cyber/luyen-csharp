# Luyện C#

Dashboard tự học C# cho người mới 100%. Web tĩnh (HTML + JS thuần), không cần build, không cần server, không cần API key.

## Cấu trúc

```text
index.html                 giao diện + CSS
app.js                     toàn bộ logic (tab, bài học, làm bài, daily, ôn tập, kiểm tra tháng)
nhat-ky.js, game.html      nhật ký làm game và trang giới thiệu game
am-thanh.js                nghe thử và tải bộ âm thanh tạm cho game
sao-luu.js                 xem bản sao lưu tiến độ và quay lại ngày trước
data/lessons.json          ngân hàng bài — SINH TỰ ĐỘNG, không sửa tay
data/lich-unity.json       lịch lớp Unity CodeGym (36 buổi): trang Lịch Unity, trang Hôm nay của Unity; ngày có lớp kế hoạch C# chỉ 2 việc ôn tập
data/match3.json           lộ trình dự án lớp Match-3 RPG (trang #u-match3) — SINH TỰ ĐỘNG bằng tools/match3/build.mjs
data/game-unity.json        lộ trình, kịch bản, số liệu, asset của game zombie (trang #u-game) — SINH TỰ ĐỘNG bằng tools/build_game.py
data/unity-lessons.json    bài học Unity (trang #unity-N) — SINH TỰ ĐỘNG từ tools/bai_giang_unity/
data/nhan-xet.json         nhận xét của Claude cho phần giải thích lại bài (lịch 23:30 ghi bằng tools/giai_thich.mjs)
kiem-tra.js                bài kiểm tra cuối level (trang #test-N)
data/kiem-tra.json         câu trắc nghiệm của bài kiểm tra cuối level — SINH TỰ ĐỘNG từ tools/kiem_tra/
game-chu.js                game zombie bản console, viết dần theo level (trang #zombie, #zombie-N)
data/game-console.json     16 mảnh của game console — SINH TỰ ĐỘNG từ tools/game_console/
content/*.txt              nội dung gốc: bài giảng + bài tập (sửa ở đây)
                           them-*.txt: bộ bài luyện thêm thứ hai (206 bài, cờ x)
tools/build_lessons.py     content/*.txt -> data/lessons.json
tools/verify_solutions.py  biên dịch + chạy mọi lời giải bằng .NET, so với output mẫu
vercel.json                header cache
```

## Deploy lên Vercel

1. Đẩy thư mục này lên một repo GitHub (hoặc dùng `vercel` CLI trong thư mục này).
2. Vercel → Add New Project → chọn repo → Framework Preset: **Other**, Build Command: để trống, Output Directory: để trống (gốc repo).
3. Deploy. Mỗi lần push lên nhánh chính, Vercel tự deploy lại.

Tiến độ học lưu trong `localStorage` của trình duyệt và **tự đồng bộ** giữa mọi máy mở trang (không cần tài khoản hay mã). Vẫn có Xuất / Nhập file để sao lưu.

## Trang Hôm nay và menu

- Trang Hôm nay của mỗi khóa chỉ có **một nút đậm**: thẻ "Làm việc này trước" (`theTruoc` trong `app.js`, chọn việc ở `viecTruoc` cho C# và `uTruoc` cho Unity). Thứ tự của C#: bài kiểm tra đang chạy đồng hồ, việc chưa xong đầu tiên trong kế hoạch ngày, rồi mới tới học thêm. Của Unity: nút Vào lớp từ 19:15 tới hết giờ học, còn lại là việc đầu tiên của `uViec` (hôm nay hoặc ngày mai có lớp thì ôn C# và đọc bài trước, không thì làm nốt việc của buổi đã học).
- Phần mới muốn nhắc ở trang Hôm nay thì thêm một dòng vào danh sách "Khi còn thời gian" bằng hàm `hang(...)`, không thêm khung màu hay nút đậm. Số liệu nằm dưới cùng.
- Phong cách: "vở ô ly và màn hình console". Khung tối (`--con-*`) chỉ dành cho chữ máy in ra, vàng (`--hl`) là phần người học gõ, chữ dài luôn nằm trên mặt thẻ (`--bg`). Màn hình trong thẻ "Làm việc này trước" lấy từ chính bài đó (`manHinhViec`, Unity: `uCanh` trong `app.js`). Quy ước đầy đủ ở chú thích đầu CSS trong `index.html`.
- Trang C# không nhắc tới khóa Unity. Kế hoạch ngày có thể chứa chữ "lớp Unity" (tin nhắn buổi sáng cần), trang C# đổi thành "lớp" lúc hiện (`boUnity`).
- Menu có bốn mục chính và nhóm phụ dưới vạch. Trên điện thoại nhóm phụ nằm sau nút "Thêm".

## Đồng bộ tiến độ

- `api/sync.js` (Vercel Function) lưu tiến độ vào một file JSON riêng tư trên **Vercel Blob** (`sync/default.json`, dùng chung cho mọi máy — dashboard chỉ một người dùng, ai biết URL đều đọc/ghi được). Cần một Blob store **private** nối với project để có biến `BLOB_READ_WRITE_TOKEN`. Máy nào từng dùng "mã đồng bộ" ở bản trước sẽ tự gộp tiến độ của mã đó vào kho chung.
- Tab Thống kê → Đồng bộ giữa các máy: xem trạng thái, Đồng bộ ngay, hoặc tắt đồng bộ trên một máy.
- Trình duyệt tự tải bản mới nhất khi mở trang / quay lại tab, và tự lưu lên theo nhịp ở mục dưới. Mất mạng thì vẫn học bình thường, có mạng lại sẽ tự đồng bộ.
- Gộp khi hai máy cùng sửa: mỗi mục (bài tập, bài học, ngày, kiểm tra, cài đặt) mang thời điểm sửa trong `S._mt`; mục sửa sau thắng, nhật ký và level đã mở thì hợp lại, bài đã từng xong không bị bản "chưa làm" đè. "Xóa toàn bộ" và "Nhập file" đặt `S._resetAt` để áp dụng cho mọi máy.
- Bấm giờ học thật: `S.ex[id].timeSec` (bài tập) và `S.lt[lid].sec` (trang bài học), kèm `dsec` = số giây theo từng ngày. Chỉ đếm khi tab đang hiện và có thao tác trong 5 phút (15 phút nếu đang ở cửa sổ khác như Rider, 3 giờ nếu đang bấm vào video). Thời gian lưu trên máy mỗi 15 giây nhưng chỉ gửi lên kho chung theo nhịp thưa.
- **Nhịp ghi** (mục "Nhip ghi len kho chung" trong `app.js`): gói Blob miễn phí cho 2.000 lượt ghi mỗi tháng, quá thì kho bị khóa 30 ngày. Vừa xong một việc (`save(true)`) thì ghi sau khoảng 20 giây; đang gõ code, ghi chú thì 3 phút một lần (rời tab thì 1 phút); chỉ có đồng hồ học chạy thì 10 phút một lần. Một máy ghi quá 25 rồi 40 lượt trong ngày, hoặc cả tháng quá 1.500 lượt, thì tự thưa ra. Đóng tab thì việc vừa làm luôn được gửi. Đo bằng kho giả: một buổi tối 2 giờ học trên lớp cộng ôn và bài về nhà tốn khoảng 23 lượt.
- **Đếm lượt**: `sync/default.json` có thêm `luot: { t: tháng, tu: ngày bắt đầu đếm, n: số lượt }`, máy chủ tăng ngay trong lần ghi đó. Trang Cài đặt hiện con số này. Tới 1.850 lượt thì máy chủ ngừng nhận (`TRAN_THANG` trong `api/_kho.js`), tiến độ vẫn nằm trên máy và sang tháng tự lưu lại. Ảnh nhật ký và lượt mở danh sách bản sao lưu không được đếm. File nào sau này ghi vào `sync/default.json` thì phải giữ `luot` bằng `congLuot`.
- "Đang kẹt": bài tập chưa xong ≥ 30 phút, bài học chưa xong ≥ 3 giờ, hoặc đã quay lại ≥ 3 ngày khác nhau (ngày có ≥ 1 phút). Danh sách ở tab Thống kê.
- `package.json` chỉ khai báo `@vercel/blob` cho function; trang vẫn không cần build.

## Sao lưu tiến độ (nút "Quay lại ngày trước" ở trang Cài đặt)

- Không có lịch chạy riêng. `api/_sao_luu.js` chụp bản cũ **ngay trước khi** `api/sync.js` hoặc `api/unity.js` ghi đè kho chung, nên ghi từ đâu cũng được giữ. File nào sau này ghi vào `sync/default.json` thì phải gọi `saoLuu(cur, moi)` trước lệnh `put`.
  - Loại `ngay`: lần ghi đầu tiên của một ngày giữ lại bản cuối của ngày học trước đó.
  - Loại `truoc`: lần ghi làm mất dữ liệu (Xóa toàn bộ, Nhập file, khôi phục, hoặc bản ghi thiếu mục đã có) giữ lại bản ngay trước đó, tối đa 20 bản mỗi ngày. Không chụp được thì máy chủ từ chối ghi đè.
- File nằm ở `sao-luu/<ngày giờ VN>-<loại>-b<số bài tập xong>-h<số bài học xong>.json` trong kho Blob riêng tư, không nằm trong repo. Giữ đủ 60 ngày, xa hơn thì mỗi tháng giữ một bản. Mỗi ngày học tốn khoảng 2 trong 2.000 lượt ghi miễn phí mỗi tháng.
- `api/sao-luu.js` chỉ cho xem, không có đường xóa hay sửa bản sao lưu. Khôi phục đi qua đường đồng bộ sẵn có với `S._resetAt` mới (`thayTienDo` trong `app.js`), nên mọi máy theo cùng một bản.
- Bản sao lưu ở cùng kho Blob với tiến độ. Muốn có bản ngoài Vercel thì dùng "Xuất file tiến độ".
- Kiểm tra bằng kho giả: `npm install && node --test --experimental-test-module-mocks unity/test/sao-luu.test.mjs`.

## Thêm hoặc sửa bài

1. Mở file trong `content/`, viết theo định dạng:

```text
--- EX 2.10 | code | t2b | Tên bài | 2 | h
TASK:
Đề bài (markdown).
STARTER:
code khởi đầu (không bắt buộc)
EXPECT:
Nhap ten: [[An]]
Xin chao An
HINT:
Gợi ý 1
HINT:
Gợi ý 2
SOL:
code lời giải
```

- Loại bài: `code`, `fix` (tìm & sửa lỗi), `read` (đọc code), `quiz`, `task` (checklist), `project`.
- Cờ cuối dòng: `g` = bài có hướng dẫn (trong phần Học), `h` = bài về nhà, `key` = nhiệm vụ bắt buộc của level.
- Trong `EXPECT`, phần người dùng gõ khi chạy đặt trong `[[...]]` (script cũng tự nhận ra từ các lệnh `Console.Write("...")` ngay trước `ReadLine`).
- Video bài giảng (không bắt buộc): thêm dòng `VIDEO: <link YouTube>` ngay dưới `--- LESSON ...`. Video hiện ở đầu bài; nhận link YouTube (nên để Unlisted) hoặc file `.mp4`.
- Bài giảng: `--- LESSON id | Tiêu đề`, hỗ trợ `## tiêu đề`, danh sách, bảng, khối code, và khối gập `:::tip`, `:::stuck`, `:::reveal Tiêu đề ... :::`.
- Mã bài là khóa lưu tiến độ — đừng đổi mã bài đã có.

2. Build và kiểm tra:

```bash
python3 tools/build_lessons.py
python3 tools/verify_solutions.py        # cần .NET SDK 8+
```

## Bài giảng chi tiết (có hình)
- Bài giảng đã viết lại đầy đủ nằm ở `tools/bai_giang/<id>.md` (toàn bộ khối `--- LESSON ...`). Một dòng chỉ gồm `{{ten}}` là chỗ chèn hình SVG.
- Hình vẽ bằng Python trong `tools/bai_giang/figs_<id>.py` (`FIGS = dict(...)`), hàm dùng chung ở `hinh_chung.py`. Màu dùng biến CSS (`var(--ink)`, `var(--accent)`...) nên tự theo nền sáng/tối.
- Sửa xong chạy `python3 tools/build_bai_giang.py [id]` (ghép vào `content/*.txt`) rồi `python3 tools/build_lessons.py`. Với bài đã có file trong `tools/bai_giang/`, đừng sửa tay phần bài giảng trong `content/`.
- Cú pháp thêm trong bài giảng: `:::fig Chú thích` (hình), `:::note` / `:::warn` / `:::key Tiêu đề` (khối luôn mở).

### Khung "Chạy từng dòng" (`:::chay`)
- Trong `tools/bai_giang/<id>.md` viết `:::chay Chú thích`, code C#, rồi `:::`. Người học bấm "Bước tiếp" để xem dòng đang chạy, giá trị các hộp (biến) và chữ in ra.
- `⟦75|90|40⟧` trong code hoặc trong `@@IN:` tạo nhiều lần chạy để chọn (`@@CHON: nhãn`); `@@IN: An` là dòng người dùng gõ; cuối dòng code thêm `//? câu` để giải thích thêm, `//! câu` để thay lời giải thích tự động.
- Thứ tự chạy: `python3 tools/build_chay.py` (cần .NET SDK 8+, chạy code thật rồi ghi `tools/bai_giang/chay.json`) → `build_bai_giang.py` → `build_lessons.py`. Chỉ cần bước đầu khi thêm hoặc sửa khung `:::chay`. Xem các bước: `python3 tools/build_chay.py --xem t5a`.
- Hỗ trợ: khai báo, gán, `++/--`, `if`, `switch`, `for`, `while`, `do-while`, `foreach`, `break`, `continue`. Chưa hỗ trợ hàm và class. Tối đa 400 bước.

## Bài học Unity (trang `#unity-1` đến `#unity-36`)
- Nguồn: `tools/bai_giang_unity/uNN.md` + `figs_uNN.py` (hàm vẽ khối 3D và cửa sổ Unity ở `hinh_unity.py`). Cách viết từng phần ghi ở đầu `tools/build_unity.py`. Buổi chưa có file vẫn có trang khung.
- Sửa xong chạy `python3 tools/build_unity.py`, rồi `python3 tools/verify_unity.py` (biên dịch mọi đoạn code với thư viện UnityEngine, cần .NET SDK 8).
- Khung kéo so sánh cảnh game trước/sau: `:::canh Chú thích`, `NHAN: Trước | Sau`, hình trước, `---`, hình sau (SVG hoặc link ảnh https).
- Tab "Ôn C#" (10–15 phút trước buổi học): viết ở `tools/bai_giang_unity/on_uNN.md`, cú pháp ghi ở đầu `tools/build_unity.py`, có được cả khi buổi đó chưa có `uNN.md`. Chạy `python3 tools/build_unity.py` rồi `python3 tools/verify_on.py` (chạy thử mọi đoạn code và đáp án trắc nghiệm). Đánh dấu đã ôn lưu ở `S.lt.uNN.done.on`.
- Khi có video buổi học: thêm dòng `VIDEO: <link>` ở đầu file, video hiện ở tab Video buổi học.
- Khóa Unity có giao diện riêng (`<html data-khoa="unity">`: cùng bố cục với C#, menu riêng, màu tím), chuyển qua lại với C# bằng nút C# / Unity. Các trang: `#u-homnay`, `#u-buoi`, `#u-baitap`, `#u-ghichu`, `#u-loi`, `#u-thongke`, `#unity` (lịch lớp). Máy nhớ khóa mở gần nhất trong localStorage `khoa`.
- Bài "Tự làm" và "Bài về nhà" của mọi buổi làm thẳng trong project game ZombieTown, dùng số liệu trong GDD. Bài nào trùng một việc của lộ trình game thì ghi `GAME: <mã việc>` ngay dưới dòng `--- BAI`, đánh dấu một bên thì bên kia đổi theo.
- Trang `#u-game` (Game của tôi, dự án cá nhân, tách với dự án Match-3 của lớp) đọc `data/game-unity.json`. Sinh lại bằng `python3 tools/build_game.py`; có bản GDD mới thì thêm đường dẫn file .docx (cần pandoc), không thêm thì phần GDD đang có được giữ nguyên. Việc và buổi học tương ứng viết tay ở `tools/game_unity/viec.txt`; đổi tên việc được nhưng không đổi mã, vì tiến độ lưu theo mã ở `S.lt.ugame.done`.
- Kịch bản game (tab Kịch bản ở `#u-game`, mở thẳng bằng `#u-game-kich-ban`) viết ở `tools/game_unity/kich-ban.md`, mỗi `## ` là một mục. Chỗ nào đã chốt khác với GDD thì ghi một dòng ở `tools/game_unity/sua_gdd.txt`, câu đó hiện ở đầu đúng phần GDD trong tab Thiết kế và số liệu. Sửa xong chạy `python3 tools/build_game.py`.
- Bản chơi thử game zombie: `choi-thu/` (mở từ `#u-game`), trang riêng, không dùng `app.js` hay kho đồng bộ. `du-lieu.js` là số liệu (mỗi dòng ghi `gdd`, `gd` = tạm đặt, hoặc `chot` = Andrew đã chọn), `mo-phong.js` là luật chơi không đụng trình duyệt, `ve.js` vẽ, `game.js` là giao diện. Từ đêm 10, đủ đồ quest thì người chơi được nổ máy (`noMay`, `buocKeo`): giữ base 150 giây rồi lên xe là thắng; chưa đủ thì đêm nào cũng dùng bảng wave đêm 10. GDD đổi số thì sửa `du-lieu.js`, rồi chạy `node tools/game_unity/can_bang.mjs 20` để máy tự chơi và so với bảng mục tiêu trong GDD.
- Spitter, Boss, survivor (GDD v6 để trống): Andrew đã chọn một phương án cho mỗi phần, mã ghi ở `CHON` trong `choi-thu/de-xuat.js`, số nằm ở `du-lieu.js` với nguồn `chot`. Luật chơi của ba phần này là lớp `GameDX` (thừa kế `Game`) trong `de-xuat.js`, trang so sánh các phương án là `choi-thu/de-xuat.html`, máy chơi là `choi-thu/may.js`. Ở menu có ô để tắt cả ba, khi đó 10 đêm đúng bảng wave GDD. Đổi số thì chạy lại `node tools/game_unity/de_xuat.mjs 200 200` (khoảng 3 phút) để cập nhật `choi-thu/ket-qua.json`; thêm `--chi=b` để chỉ in thử một nhóm. Mở thẳng một phương án: `choi-thu/index.html?dx=s-a`, thêm `&may=1` để máy chơi.
- Giờ học Unity lưu ở `S.lt.uNN.tg` (số giây theo ngày), sổ lỗi ở `S.lt.uloi.list`.
- Đánh dấu bước, ghi chú, chỗ chưa hiểu lưu ở `S.lt.uNN` nên đồng bộ giữa các máy như tiến độ C#. Không tính vào kế hoạch hay thống kê C#.

## Dự án lớp Match-3 RPG (trang `#u-match3`)
- Dự án cuối khóa của lớp, tách với game zombie. **Chưa có đề của thầy**: lộ trình, thiết kế và số liệu đều là đề xuất, phần phỏng đoán được gắn nhãn "Tùy đề".
- Nội dung ở `tools/match3/`: `viec.txt` (việc theo buổi, gợi ý), `thiet-ke.md`, `de-bai.md`, `vong-lap.svg`. Sửa xong chạy `node tools/match3/build.mjs` để sinh `data/match3.json`. Có đề thì sửa `de-bai.md`, đổi loại hoặc thêm bớt việc trong `viec.txt`, đặt `co_de: true` trong `build.mjs`. Đổi tên việc được nhưng không đổi mã.
- Đây là bài nộp của lớp nên gợi ý chỉ chỉ hướng, không đưa code giải.
- Trang vẽ bằng `du-an-lop.js`. Tiến độ và ghi chú đề bài ở `S.lt.um3` (`done`, `de`).
- Bản chơi thử: `choi-match3/`. `du-lieu.js` là số liệu (bảng số ở tab Thiết kế lấy từ đây), `luat.js` là luật chơi không đụng trình duyệt, `hinh.js` là hình SVG, `game.js` là giao diện. Sửa luật hoặc số thì chạy `node tools/match3/thu.mjs 300` (kiểm tra luật và cho máy tự chơi; thử số khác bằng `khoa=gia_tri`), rồi chạy lại `build.mjs`.

## Nhật ký làm game (tab Nhật ký ở `#u-game`, và `game.html`)
- `nhat-ky.js` vẽ tab và form. Mỗi mục là một khóa `S.lt['nk-<id>'] = {moc, ten, ghi, d, truoc, sau, an}` nên hai máy cùng thêm mục không đè nhau; xóa thì để lại `{xoa: 1}` để máy khác xóa theo.
- Ảnh được trình duyệt thu về tối đa 1600px, nén còn khoảng 350 KB trở xuống rồi gửi `api/anh.js`, lưu ở `nhat-ky/<mã>` trong kho Blob. Mã là SHA-256 của nội dung nên ảnh trùng không tốn thêm lượt ghi. Mỗi máy gửi tối đa 40 ảnh một ngày. Xóa mục không xóa file ảnh trong kho.
- `game.html` là trang giới thiệu game, chỉ đọc, lấy dữ liệu từ `api/nhat-ky.js` (chỉ các mục được chọn hiện). Đừng gửi link dashboard cho người khác, vì ai có link đó cũng ghi được vào tiến độ học.
- Kiểm tra: `npm install && node --test unity/test/nhat-ky-api.test.mjs`.

## Công cụ trong Unity Editor
- Mã nguồn ở `unity/LuyenCSharp/Editor`: `SoMay.cs` (sổ trên máy, gom lỗi, đóng gói), `MayChu.cs` (gọi mạng), `TheoDoi.cs` (chạy ngầm trong Editor), `CuaSoDashboard.cs` (cửa sổ). Người dùng tải `unity/LuyenCSharp.unitypackage` ở trang `#u-game`, tab Công cụ Unity.
- Sửa xong chạy `python3 tools/verify_unity_tool.py` (biên dịch với UnityEditor.dll, chạy thử ngoài Unity), rồi `python3 tools/build_unity_tool.py` để đóng gói lại. GUID cố định, nên nhập bản mới sẽ đè lên bản cũ.
- Công cụ gọi `api/unity.js`: GET trả việc kế tiếp, POST gộp giờ, lỗi và việc đã xong vào kho chung. Kiểm tra: `npm install && node --test unity/test/unity-api.test.mjs`.
- Dữ liệu: `S.lt.uedit` (`tg` giây theo ngày, `loi`, `may`, `ghi`) **chỉ máy chủ ghi**, trang web chỉ đọc. Cách sửa và lỗi đã xóa do người dùng ghi nằm ở `S.lt.uloi.sua` và `S.lt.uloi.an`.
- Kho Blob miễn phí cho 2.000 lần ghi mỗi tháng, quá thì bị khóa 30 ngày. Công cụ tự gửi 20 phút một lần, tối đa 15 lần mỗi ngày (kể cả tick và bấm tay là 30); máy chủ chặn ở 60. Đừng nới các số này nếu chưa tính lại.

## Học 10 phút (trang `#nhanh`)

- Mỗi lượt 12 câu, tối đa 10 phút, trả lời bằng một chạm: đoán kết quả, tìm dòng lỗi, điền chỗ trống. `nhanh.js` chọn câu: câu từng sai, lỗi trong nhật ký, bài đã xong đến hạn ôn, rồi kiến thức của bài học **đã học xong**.
- Kho câu viết ở `tools/cau_nhanh/*.txt` (hiện có Level 0 đến Level 4; định dạng ở đầu `tools/build_nhanh.py`). Sửa xong chạy `python3 tools/build_nhanh.py` rồi `python3 tools/verify_nhanh.py` (chạy thử từng câu bằng .NET 8).
- Tiến độ ở `S.lt.nhanh` (`q` theo câu, `ngay` theo ngày). Trong lúc làm chỉ lưu trên máy, hết lượt hoặc rời trang mới ghi lên kho chung. Xong một lượt thì giữ chuỗi ngày học, không tính vào mục tiêu ngày; câu trắc nghiệm đến hạn được tính là một lượt ôn.

## Bài kiểm tra cuối level (trang `#test-1` đến `#test-16`)

- Mở khi đã học xong mọi bài học của level, không bắt buộc. Trượt không khóa gì; bài học bị đánh dấu "Cần ôn" được kế hoạch ngày ưu tiên trong 3 ngày.
- 6 câu trắc nghiệm (40đ) và 3 bài code (60đ), Level 13 là 8 câu và 4 bài. Thời gian từ 25 đến 60 phút tùy level (`KiemTra.phut`), hết giờ tự nộp. Đạt khi ≥ 70 và có ít nhất 1 bài code đúng hoàn toàn. Làm lại sau 3 ngày với bộ câu khác.
- Bài code lấy từ kho luyện ngẫu nhiên, ưu tiên bối cảnh chưa gặp. Trang so kết quả chạy dán vào: đúng 20đ, chỉ lệch chữ hoa, dấu câu, khoảng trắng hoặc dấu tiếng Việt 10đ. Trang không tự chạy code.
- Bài đang làm chỉ nằm ở `localStorage` (`luyen-csharp:kiem-tra`), nên phải làm xong trên cùng một máy và mỗi lần nộp chỉ tốn một lần ghi kho Blob. Kết quả lưu ở `S.tests`.
- Thêm câu: viết vào `tools/kiem_tra/cau-hoi-*.txt` (định dạng ở đầu `tools/build_kiem_tra.py`), rồi chạy `python3 tools/build_kiem_tra.py`, `python3 tools/verify_kiem_tra.py` (chạy thử từng câu bằng .NET 8) và `node --test tools/test/kiem-tra.test.mjs`.

## Game zombie console (trang `#zombie`)

- 16 mảnh, học xong Level N thì viết mảnh N vào cùng một project Rider `ZombieConsole`. Mỗi mảnh có 4 hoặc 5 bước: yêu cầu, màn hình mẫu, gợi ý mở từng cái, ô so kết quả, lời giải nằm sau một nút. Mỗi mảnh chỉ dùng kiến thức tới level đó; thứ nào chưa dạy thì gợi ý phải giải thích. Không đưa nội dung Unity vào đây.
- Nguồn ở `tools/game_console/`: `code/NN-K.cs` là **cả chương trình** sau mảnh NN bước K (không ghi chú, chữ trong code không dấu), `huong_dan/NN.md` là bài hướng dẫn, `man_hinh/NN-K.txt` là màn hình mẫu do máy chạy ra, không sửa tay.
- `huong_dan/NN.md`: đầu file `TEN:`, `PHUT:`, `DUNG:`, `MOTA:` rồi lời mở đầu. Mỗi bước mở bằng `=== BUOC <tên>`, thân là markdown, rồi các dòng `GOIY:` và `IN:` (chữ gõ vào, ngăn bằng ` | `; nhiều dòng `IN:` là thoát ra mở lại; `IN: khong` là bước không có màn hình mẫu; `SUA: {json}` giữa hai dòng `IN:` là sửa `save.json` trước khi mở lại, dùng để xem đoạn kết mà không phải chơi hết). Cuối file `=== THEM` là phần tự chế.
- Sửa code hoặc `IN:` thì chạy `python3 tools/verify_game_console.py 07` (chạy thật mảnh 7 bằng .NET, `07-2` là một bước, `--het` là chạy lại hết), rồi `python3 tools/build_game_console.py`. Sửa code một bước thì phải sửa cả các bước sau nó, vì file nào cũng là cả chương trình. Game dùng `new Random(7)` nên lần nào chạy cũng ra cùng màn hình.
- Đoạn kết theo kịch bản đã duyệt (tab Kịch bản ở `#u-game`): đủ pin, xăng, radio thì nổ máy kéo rào 150 giây, chưa đủ thì đêm cuối lặp lại. Vy nói với người nghe đài chung, vì người chơi tự đặt tên.
- Số liệu lấy theo GDD nếu có; phần chỉ có ở bản chữ (tầm bắn, giá đồ, bảng 10 đêm) là số tự đặt.
- Tiến độ lưu ở `S.lt.zc<N>.done`, code cất hộ ở `S.lt.zcode` (chỉ giữ bản mới nhất).

## Bộ hình tạm cho game (tab Asset ở `#u-game`)
- Hình được vẽ bằng code: `tools/hinh_tam/nhan_vat.py` (người và zombie, một bộ xương chung), `do_vat.py` (mọi thứ còn lại), `ve.py` (lõi vẽ). Không sửa tay file PNG.
- **Đổi phong cách cả bộ:** sửa `tools/hinh_tam/phong_cach.json` (bảng màu, độ bão hòa, độ sáng, bóng, màu viền; `dung` là phong cách đang dùng, có sẵn `mac_dinh`, `u_am`, `hoat_hinh`), rồi chạy `python3 tools/build_hinh_tam.py`, `python3 tools/verify_hinh_tam.py`, `python3 tools/hinh_tam/xem_truoc.py`. Cần Pillow, numpy, PyYAML.
- GUID và mã sprite tính từ tên file, nên nhập gói mới sẽ đè lên gói cũ và hình trong scene tự đổi. Đừng đổi tên file hay số khung nếu không cần.
- Chuẩn: PPU 64, khung người 64x64 (Tank 128x128), quay mặt sang phải, điểm neo ở bàn chân, tên file theo mẫu trong GDD. Xuất PNG rời: thêm `--png THU_MUC`.

## Bộ âm thanh tạm cho game (tab Asset ở `#u-game`, mở thẳng bằng `#u-game-am-thanh-tam`)
- Âm thanh được tổng hợp bằng code trong `tools/am_thanh/`: `tieng.py` (tiếng động, bảng `BANG` ghi tên file, độ to, nhãn), `nhac.py` (nhạc ngày và đêm viết bằng nốt), `nghe_thu.py` (hai cảnh nghe thử), `tong_hop.py` (lõi). Không dùng mẫu thu âm của ai nên không vướng bản quyền. Không sửa tay file âm thanh.
- Sửa xong chạy `python3 tools/build_am_thanh.py` rồi `python3 tools/verify_am_thanh.py`. Cần numpy, PyYAML và ffmpeg. Lệnh build sinh ra gói `.unitypackage` (file `.ogg`), bản nghe thử `unity/am-thanh/*.mp3` và `data/am-thanh.json`. Xuất WAV gốc: thêm `--wav THU_MUC`.
- GUID tính từ đường dẫn file, nên nhập gói mới sẽ đè lên gói cũ và tiếng đã gắn trong game tự đổi. Đừng đổi tên file nếu không cần.
- `am-thanh.js` vẽ khung nghe thử và tải.

## Quy tắc chấm

- Phần **Học**: gợi ý, bài giảng, lời giải mở tự do.
- **Bài về nhà**: Gợi ý 1 −20%, mỗi gợi ý sau −10%, xem lại bài giảng −20%, lời giải → 0 điểm. Dùng trợ giúp thì bài ghi là "làm có trợ giúp" và vào hàng ôn.
- Bài code chỉ tính xong khi đã tự chạy trong Rider (tick xác nhận) hoặc dán output khớp. "Gửi Claude chấm" chỉ sao chép đề + code để dán sang chat Claude.
- Mở level kế tiếp: tự làm (không trợ giúp) nhiệm vụ bắt buộc của level trước, hoặc bấm "Mở sớm". Kế hoạch ngày chỉ xếp bài của level mới khi tỉ lệ bài có vấn đề ở level cũ không quá 30%, hoặc đã đạt bài kiểm tra cuối level.
- Ôn tập: 1 → 3 → 7 → 14 → 30 ngày; sai hoặc dùng trợ giúp thì quay về 1 ngày.
- Kiểm tra tháng: mở khi đã hoàn thành ≥ 2 level; 60 phút, 10 trắc nghiệm (40đ) + 3 code (60đ); đạt khi ≥ 70 và có ít nhất 1 bài code đúng hoàn toàn; thi lại 1 lần sau 3 ngày.

## Luyện ngẫu nhiên mỗi ngày
- Kho bài nằm ở `content/drills-LNN.txt`, **sinh tự động** từ `tools/drills/lNN.py` (đừng sửa tay file .txt).
- Mỗi *mẫu* (`--- DRILL`) luyện một kỹ năng; mỗi dòng `VAL:` là một bối cảnh khác → một bài cụ thể `<mẫu>.<k>`.
- Dashboard mỗi ngày bốc 1 bài (vào "Việc của hôm nay") từ các mẫu có `needs` đều đã học; ưu tiên bài vừa học và bài tổng hợp, tránh lặp dạng bài trong 3 ngày.
- Thêm bài: sửa/viết `tools/drills/lNN.py` → `python3 tools/drills/gen.py` → `python3 tools/build_lessons.py` → `python3 tools/verify_drills.py` (chạy mọi lời giải bằng .NET).
