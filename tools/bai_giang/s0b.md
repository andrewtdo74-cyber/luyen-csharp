--- LESSON s0b | Cài công cụ trên Windows
VIDEO: https://youtu.be/u-ZvTvPiI9A
## Bạn sẽ học được gì
Cài xong 2 thứ trên máy Windows của bạn, làm một lần duy nhất, mất khoảng 20–30 phút:
- **.NET SDK**: bộ công cụ dịch và chạy code C#.
- **JetBrains Rider**: chương trình để viết code và bấm chạy.

Và tự kiểm tra được là đã cài đúng.

## 1. Vì sao cần hai thứ?
:::fig Hình 1. Hai công cụ và việc của từng cái
{{tools}}
:::

Hãy hình dung: .NET là **động cơ** của chiếc xe, còn Rider là **buồng lái**. Bạn ngồi trong buồng lái (Rider), bấm nút (Run), và động cơ (.NET) làm phần việc nặng. Thiếu một trong hai thì xe không chạy.

**SDK** là viết tắt của "Software Development Kit", nghĩa là "bộ công cụ để làm phần mềm". Bạn cần đúng bản **SDK**, không phải bản "Runtime" (Runtime chỉ để chạy phần mềm người khác làm sẵn, không dịch được code của bạn).

## 2. Bước 1: cài .NET SDK
1. Mở trình duyệt, vào trang **dotnet.microsoft.com/download**.
2. Chọn bản **.NET 10 (Long Term Support)**, bấm nút tải **SDK** cho Windows x64. ("Long Term Support" nghĩa là bản được hỗ trợ lâu dài, ổn định nhất. "x64" là loại máy Windows phổ biến hiện nay.)
3. Mở file vừa tải (thường nằm trong thư mục **Downloads**), bấm **Install**, chờ xong rồi bấm **Close**.

:::note Máy hỏi "Do you want to allow this app to make changes?"
Đây là Windows hỏi bạn có cho phép cài phần mềm không. Bấm **Yes**.
:::

## 3. Bước 2: kiểm tra .NET đã cài đúng
Để kiểm tra, bạn dùng **Terminal**: một cửa sổ chữ, nơi bạn gõ lệnh cho máy thay vì bấm chuột.
1. Bấm phím **Windows** (phím có hình cửa sổ), gõ `terminal` (hoặc `cmd`), mở ứng dụng hiện ra.
2. Gõ lệnh sau rồi nhấn **Enter**:
```text
dotnet --version
```
3. Nếu thấy một con số bắt đầu bằng **10.** là đã thành công.

:::fig Hình 2. Terminal sau khi gõ lệnh kiểm tra
{{term}}
:::

Chú ý gõ đúng: `dotnet`, một dấu cách, rồi **hai** dấu gạch ngang `--` liền nhau, rồi `version`.

:::stuck Gõ lệnh xong báo "dotnet is not recognized"
Đóng cửa sổ terminal rồi mở lại (máy cần mở lại để nhận lệnh mới). Vẫn lỗi thì khởi động lại máy tính. Vẫn lỗi nữa thì cài lại .NET SDK ở Bước 1, chú ý tải đúng **SDK**, không phải "Runtime".
:::

## 4. Bước 3: cài Rider
1. Vào trang **jetbrains.com/rider/download**, tải bản cho Windows.
2. Mở file vừa tải, bấm **Next** liên tục rồi **Install**, giữ nguyên các lựa chọn mặc định.
3. Mở Rider lần đầu. Ở hộp thoại bản quyền, chọn **Non-Commercial Use** (miễn phí khi dùng để học), đăng nhập hoặc tạo tài khoản JetBrains, đồng ý điều khoản.

Lần đầu mở, Rider có thể hỏi bạn chọn giao diện sáng/tối, phím tắt, hoặc cài thêm plugin. Cứ giữ mặc định và bấm tiếp, sau này đổi được.

:::stuck Rider đòi mua bản quyền / chỉ có dùng thử 30 ngày
Vào menu **Help → Manage Licenses...**, chọn **Non-Commercial use**, đăng nhập tài khoản JetBrains. Bản miễn phí này dành cho học tập và dự án cá nhân, không dùng cho công việc kiếm tiền.
:::
:::stuck Máy công ty không cho cài phần mềm
Đây là chặn từ phía công ty, không phải lỗi của bạn. Hãy cài trên máy cá nhân. Dashboard vẫn mở được trên mọi máy, và tiến độ học tự đồng bộ giữa các máy.
:::

## Tóm tắt bài học
| Công cụ | Để làm gì | Kiểm tra |
|---|---|---|
| .NET SDK 10 | dịch và chạy code C# | gõ `dotnet --version` trong Terminal, thấy số `10.` |
| Rider | viết code, bấm Run | mở được Rider, đã chọn Non-Commercial Use |

## Tự kiểm tra
:::reveal Câu 1. Cài .NET SDK rồi, còn cần Rider không? Vì sao?
Cần. .NET chỉ là "động cơ" chạy ngầm, không có chỗ để gõ code. Rider là nơi bạn viết code và bấm Run.
:::

:::reveal Câu 2. Trang tải .NET có cả "SDK" và "Runtime". Chọn cái nào?
**SDK**. Runtime chỉ chạy được phần mềm làm sẵn, không dịch được code bạn viết.
:::
