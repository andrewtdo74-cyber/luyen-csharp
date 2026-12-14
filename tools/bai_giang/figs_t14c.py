"""Hinh cho bai t14c (GroupBy, thuc thi tre)."""
from hinh_chung import *


def fig_group():
    m = "mk-t14c1"
    b = t(20, 24, "words.GroupBy(w => w[0])", 14, INK, "start", 700, True)
    for i, w in enumerate(["an", "anh", "binh", "bao", "chi"]):
        b += pill(60, 54 + i * 38, 80, 30, f'"{w}"', MUT, size=12.5)
    groups = [("'a'", ["an", "anh"], TEAL), ("'b'", ["binh", "bao"], AC), ("'c'", ["chi"], ORG)]
    for i, (k, ws, c) in enumerate(groups):
        y = 44 + i * 64
        b += rect(240, y, 300, 52, PLANE, c, rx=8, sw=1.5)
        b += t(256, y + 22, f"Key = {k}", 12.5, c, "start", 700, True)
        b += t(256, y + 42, ", ".join(ws) + f"   (Count = {len(ws)})", 12.5, INK, "start", 400, True)
    for wi, gi in enumerate([0, 0, 1, 1, 2]):
        b += path(f"M104 {69 + wi * 38} L236 {70 + gi * 64}", MUT, m, w=1.2, dash=True)
    return svg(560, 246, b, "GroupBy chia an, anh vào nhóm a; binh, bao vào nhóm b; chi vào nhóm c", m)


def fig_tre():
    m = "mk-t14c2"
    b = ""
    steps = [("var q = list.Where(...)", "chỉ ghi công thức", MUT),
             ("var snap = ....ToList()", "CHẠY ngay → [2, 3]", ORG),
             ("list.Add(10)", "list = 1, 2, 3, 10", INK),
             ("in q", "giờ mới CHẠY → 2 3 10", TEAL)]
    for i, (code, note, c) in enumerate(steps):
        y = 20 + i * 44
        b += num(30, y + 14, i + 1)
        b += t(56, y + 20, code, 13.5, INK, "start", 700, True)
        b += t(330, y + 20, note, 13, c, "start", 700)
    b += t(56, 206, "snap vẫn là 2 3 (đã chụp từ bước 2)", 13, ORG, "start", 700)
    return svg(600, 222, b, "q là công thức chạy lúc in nên thấy 10; snap đã chạy lúc ToList nên vẫn là 2 3", m)


FIGS = dict(group=fig_group, tre=fig_tre)
