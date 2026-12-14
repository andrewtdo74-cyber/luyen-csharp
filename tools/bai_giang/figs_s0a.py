"""Hinh cho bai s0a (Chuong trinh la gi?)."""
from hinh_chung import *


def fig_recipe():
    m = "mk-s0a1"
    b = ""
    b += rect(10, 10, 330, 210, PLANE)
    b += t(175, 40, "Công thức pha trà (cho người)", 15, INK, weight=700)
    b += lines(34, 76, ["1. Đun sôi nước", "2. Cho trà vào ấm", "3. Rót nước sôi vào ấm", "4. Chờ 3 phút rồi rót ra ly"], 14.5, gap=32)
    b += rect(420, 10, 330, 210, PLANE)
    b += t(585, 40, "Chương trình (cho máy tính)", 15, INK, weight=700)
    b += code_line(440, 80, 'Console.WriteLine("Mot");', 14)
    b += code_line(440, 112, 'Console.WriteLine("Hai");', 14)
    b += code_line(440, 144, 'Console.WriteLine("Ba");', 14)
    b += t(585, 196, "mỗi dòng là một việc máy phải làm", 12.5, MUT)
    b += arrow(350, 115, 410, 115, m)
    b += t(380, 104, "giống", 12, MUT)
    b += t(380, 248, "Cả hai đều là danh sách việc, làm lần lượt TỪ TRÊN XUỐNG. Khác nhau ở chỗ: máy làm ĐÚNG Y CHỮ, không tự đoán ý bạn.", 13, MUT)
    return svg(760, 262, b, "So sánh công thức pha trà với chương trình: cả hai là danh sách việc làm lần lượt từ trên xuống", m)


def fig_flow():
    m = "mk-s0a2"
    b = ""
    steps = [("Bạn viết code", "trong Rider, bằng C#", AC), ("Máy dịch code", ".NET đọc và dịch sang\nngôn ngữ máy hiểu", ORG),
             ("Máy chạy", "làm lần lượt từng việc", TEAL), ("Kết quả", "chữ hiện ra ở\nkhung Run", INK)]
    for i, (h, sub, c) in enumerate(steps):
        x = 10 + i * 190
        b += rect(x, 30, 170, 110, BG, c, sw=2)
        b += num(x + 24, 56, i + 1, c)
        b += t(x + 44, 61, h, 15, c, "start", 700)
        b += lines(x + 85, 94, sub.split("\n"), 12.5, MUT, "middle", gap=18)
        if i < 3:
            b += arrow(x + 172, 85, x + 188, 85, m)
    b += t(380, 172, "Bấm nút Run là Rider tự làm bước 2, 3, 4 cho bạn, chỉ trong vài giây.", 13, MUT)
    return svg(760, 186, b, "Bốn bước: bạn viết code, .NET dịch code, máy chạy, kết quả hiện ra", m)


FIGS = dict(recipe=fig_recipe, flow=fig_flow)
