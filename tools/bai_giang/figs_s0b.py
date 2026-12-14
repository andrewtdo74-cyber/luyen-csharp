"""Hinh cho bai s0b (Cai cong cu tren Windows)."""
from hinh_chung import *


def fig_tools():
    m = "mk-s0b1"
    b = ""
    b += rect(10, 10, 350, 190, PLANE, AC, sw=2)
    b += t(185, 44, "① .NET SDK", 18, AC, weight=700)
    b += t(185, 70, "\"động cơ\" — dịch và chạy code C#", 13.5, INK)
    b += lines(30, 104, ["• Không có giao diện, chạy ngầm", "• Cài một lần, xong để đó", "• Kiểm tra bằng lệnh dotnet --version"], 13.5, gap=26)
    b += rect(400, 10, 350, 190, PLANE, TEAL, sw=2)
    b += t(575, 44, "② JetBrains Rider", 18, TEAL, weight=700)
    b += t(575, 70, "\"bàn làm việc\" — nơi gõ code và bấm Run", 13.5, INK)
    b += lines(420, 104, ["• Cửa sổ bạn mở mỗi ngày để học", "• Gạch đỏ chỗ code sai, gợi ý khi gõ", "• Gọi .NET giúp bạn khi bấm Run"], 13.5, gap=26)
    b += arrow(398, 150, 362, 150, m)
    b += t(380, 140, "gọi", 12, MUT)
    b += t(380, 226, "Cần cài CẢ HAI. Thiếu .NET thì Rider không chạy được code; thiếu Rider thì không có chỗ viết code.", 13, MUT)
    return svg(760, 240, b, ".NET SDK là động cơ dịch và chạy code, Rider là bàn làm việc để viết code; cần cài cả hai", m)


def fig_term():
    m = "mk-s0b2"
    b = terminal(10, 10, 500, 120, ["> dotnet --version", "10.0.100"], "Terminal")
    b += t(530, 66, "← bạn gõ dòng này rồi Enter", 13, TEAL, "start", 700)
    b += t(530, 90, "← máy trả lời: số bắt đầu bằng 10.", 13, AC, "start", 700)
    b += t(530, 110, "   (số phía sau có thể khác, không sao)", 12, MUT, "start")
    return svg(780, 140, b, "Cửa sổ Terminal: gõ dotnet --version, máy trả lời một con số bắt đầu bằng 10", m)


FIGS = dict(tools=fig_tools, term=fig_term)
