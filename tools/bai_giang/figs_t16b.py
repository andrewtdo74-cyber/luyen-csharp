"""Hinh cho bai t16b (event)."""
from hinh_chung import *


def fig_phat():
    m = "mk-t16b1"
    b = rect(20, 60, 160, 70, "var(--accent-soft)", AC, rx=10, sw=2)
    b += t(100, 86, "Door", 14, AC, weight=700, mono=True)
    b += t(100, 110, "Opened?.Invoke()", 11.5, INK, mono=True)
    lis = [("Den bat", TEAL), ("Chuong reo", ORG), ("Camera ghi", MUT)]
    for i, (s, c) in enumerate(lis):
        y = 20 + i * 54
        b += arrow(184, 95, 336, y + 20, m, c)
        b += rect(340, y, 170, 40, PLANE, c, rx=8, sw=1.5, extra='stroke-dasharray="5 4"' if c == MUT else "")
        b += t(425, y + 25, s, 13, c, weight=700)
    b += t(520, 130, "← thêm sau", 11.5, MUT, "start")
    b += t(520, 146, "chỉ cần +=", 11.5, MUT, "start")
    b += t(250, 190, "Door không cần biết ai đang nghe", 12, MUT, weight=700)
    return svg(620, 204, b, "Door phát Opened; đèn, chuông và camera đã đăng ký đều được gọi", m)


def fig_data():
    m = "mk-t16b2"
    b = rect(20, 30, 200, 70, "var(--accent-soft)", AC, rx=10, sw=2)
    b += t(120, 54, "NhietKe", 14, AC, weight=700, mono=True)
    b += t(120, 80, "Invoke(this, t)", 11.5, INK, mono=True)
    b += arrow(224, 65, 334, 65, m, ORG)
    b += t(279, 52, "sender + 37", 11.5, ORG, weight=700, mono=True)
    b += rect(338, 30, 260, 70, PLANE, TEAL, rx=10, sw=1.5)
    b += t(468, 54, "(sender, t) =>", 12.5, TEAL, weight=700, mono=True)
    b += t(468, 80, '"Canh bao: 37 do!"', 12, INK, mono=True)
    return svg(620, 120, b, "NhietKe phát QuaNong kèm chính nó và nhiệt độ 37; người nghe in cảnh báo", m)


FIGS = dict(phat=fig_phat, data=fig_data)
