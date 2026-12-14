"""Hinh cho bai t5a (if / else, so sanh, logic)."""
from hinh_chung import *


def fig_flow():
    m = "mk-t5a1"
    b = t(20, 24, "score = 75", 15, AC, "start", 700, True)
    b += t(20, 44, "đường đi tô màu xanh", 12, MUT, "start")
    b += diamond(200, 90, 200, 70, "score >= 80 ?", INK)
    b += pill(450, 90, 120, 38, "\"Gioi\"", MUT)
    b += path("M300 90L388 90", MUT, m)
    b += t(344, 82, "đúng", 12, MUT, weight=700)
    b += path("M200 125L200 168", AC, m, 3)
    b += t(214, 152, "sai", 12, AC, "start", 700)
    b += diamond(200, 210, 200, 70, "score >= 65 ?", AC, "var(--accent-soft)")
    b += pill(450, 210, 120, 38, "\"Kha\"", AC, "var(--accent-soft)")
    b += path("M300 210L388 210", AC, m, 3)
    b += t(344, 202, "đúng", 12, AC, weight=700)
    b += path("M200 245L200 288", MUT, m)
    b += t(214, 272, "sai", 12, MUT, "start", 700)
    b += pill(200, 310, 170, 38, "\"Trung binh\"", MUT)
    b += lines(540, 80, ["Máy xét từ trên xuống.", "Gặp điều kiện ĐÚNG đầu tiên", "thì làm nhánh đó, rồi BỎ QUA", "mọi nhánh còn lại."], 13, INK)
    b += lines(540, 200, ["75 >= 80? sai → xét tiếp", "75 >= 65? đúng → in Kha", "→ không xét else nữa"], 13, AC, mono=False)
    return svg(760, 340, b, "Sơ đồ if else if else với score bằng 75: 75 >= 80 sai, 75 >= 65 đúng nên in Kha", m)


def fig_parts():
    m = "mk-t5a2"
    b = ""
    code = [("if (score >= 80)", AC), ("{", INK), ('    Console.WriteLine("Gioi");', INK), ("}", INK),
            ("else", ORG), ("{", INK), ('    Console.WriteLine("Chua gioi");', INK), ("}", INK)]
    for i, (c, col) in enumerate(code):
        b += code_line(30, 34 + i * 26, c, 15) if col == INK else t(30, 34 + i * 26, c, 15, col, "start", 700, True)
    b += rect(18, 43, 380, 78, "none", TEAL, rx=8, sw=1.6, extra='stroke-dasharray="5 4"')
    b += rect(18, 147, 380, 78, "none", TEAL, rx=8, sw=1.6, extra='stroke-dasharray="5 4"')
    b += lines(420, 34, ["if (điều kiện): \"nếu điều kiện đúng\"", "điều kiện luôn nằm trong ( )"], 13, AC)
    b += lines(420, 84, ["{ ... }: khối lệnh, làm khi đúng", "có thể có nhiều dòng bên trong"], 13, TEAL)
    b += lines(420, 138, ["else: \"ngược lại\" (điều kiện sai)", "không có điều kiện riêng"], 13, ORG)
    b += lines(420, 188, ["Không có dấu ; sau if (...)", "và sau dấu }"], 13, RED)
    return svg(760, 236, b, "Các phần của if else: if với điều kiện trong ngoặc tròn, khối lệnh trong ngoặc nhọn, else là ngược lại", m)


def fig_logic():
    m = "mk-t5a3"
    b = ""
    def sw(x, y, label, on):
        c = TEAL if on else RED
        s = f'<circle cx="{x}" cy="{y}" r="4" fill="{INK}"/><circle cx="{x + 50}" cy="{y}" r="4" fill="{INK}"/>'
        s += path(f"M{x} {y}L{x + 46} {y - (0 if on else 18)}", c, None, 3)
        s += t(x + 25, y + 22, label, 11.5, c, weight=700)
        return s
    b += rect(10, 10, 360, 190, PLANE)
    b += t(190, 36, "&& (VÀ): hai công tắc nối tiếp", 14, AC, weight=700)
    b += path("M40 100L90 100", INK) + sw(90, 100, "đủ 18 tuổi ✓", True) + path("M140 100L180 100", INK) + sw(180, 100, "có CMND ✗", False) + path("M230 100L280 100", INK)
    b += f'<circle cx="300" cy="100" r="16" fill="var(--plane2)" stroke="{INK}"/>' + t(300, 140, "đèn TẮT", 12, RED, weight=700)
    b += t(190, 182, "phải CẢ HAI đúng thì mới đúng", 12.5, MUT)
    b += rect(390, 10, 360, 190, PLANE)
    b += t(570, 36, "|| (HOẶC): hai công tắc song song", 14, ORG, weight=700)
    b += path("M420 100L450 100L450 74L480 74", INK) + path("M450 100L450 126L480 126", INK)
    b += sw(480, 74, "", True) + t(505, 60, "Thu 7 ✓", 11.5, TEAL, weight=700)
    b += sw(480, 126, "Chu nhat ✗", False)
    b += path("M530 74L560 74L560 100L600 100", INK) + path("M530 126L560 126L560 100", INK)
    b += f'<circle cx="620" cy="100" r="16" fill="#ffd43b" stroke="{INK}"/>' + t(620, 140, "đèn SÁNG", 12, TEAL, weight=700)
    b += t(570, 182, "chỉ cần MỘT cái đúng là đúng", 12.5, MUT)
    return svg(760, 210, b, "Toán tử VÀ giống hai công tắc nối tiếp, phải cả hai đóng; toán tử HOẶC giống hai công tắc song song, một cái đóng là đủ", m)


def fig_eq():
    m = "mk-t5a4"
    b = rect(10, 10, 360, 110, PLANE, ORG, sw=1.6)
    b += t(190, 40, "x = 5", 20, ORG, weight=700, mono=True)
    b += t(190, 68, "GÁN: cất 5 vào hộp x", 13.5, ORG, weight=700)
    b += t(190, 94, "là một lệnh, kết thúc bằng ;", 12, MUT)
    b += rect(390, 10, 360, 110, PLANE, AC, sw=1.6)
    b += t(570, 40, "x == 5", 20, AC, weight=700, mono=True)
    b += t(570, 68, "SO SÁNH: x có bằng 5 không?", 13.5, AC, weight=700)
    b += t(570, 94, "là một câu hỏi, cho ra true / false", 12, MUT)
    return svg(760, 130, b, "Một dấu bằng là gán; hai dấu bằng là so sánh, cho ra true hoặc false", m)


FIGS = dict(flow=fig_flow, parts=fig_parts, logic=fig_logic, eq=fig_eq)
