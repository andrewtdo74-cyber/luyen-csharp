#!/usr/bin/env python3
"""Hinh SVG cho buoi 4 (class va object, GetComponent, dong goi, ke thua, base, da hinh)."""
from hinh_unity import *

XU, NAM, GO = "#e6b030", "#d0524a", "#b98a55"


def nguoi(x, y, k=1.0, col="#5c96eb"):
    """Capsule nhin ngang, (x, y) la giua ban chan."""
    w, h = 34 * k, 78 * k
    return (f'<rect x="{x - w / 2:.1f}" y="{y - h:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{w / 2:.1f}" fill="{col}" stroke="rgb(0 0 0/.3)"/>'
            f'<rect x="{x - w * .28:.1f}" y="{y - h * .9:.1f}" width="{w * .2:.1f}" height="{h * .6:.1f}" rx="{w * .1:.1f}" fill="rgb(255 255 255/.35)"/>')


def xu(x, y, r=20):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{XU}" stroke="#8a6210" stroke-width="2"/><circle cx="{x}" cy="{y}" r="{r * .66:.1f}" fill="none" stroke="#8a6210" stroke-width="1.5"/>'


def nam(x, y, k=1.0):
    return (f'<rect x="{x - 8 * k}" y="{y - 20 * k}" width="{16 * k}" height="{20 * k}" rx="{4 * k}" fill="#f0e6d2" stroke="rgb(0 0 0/.3)"/>'
            f'<path d="M{x - 24 * k} {y - 18 * k}A{24 * k:.1f} {22 * k:.1f} 0 0 1 {x + 24 * k} {y - 18 * k}z" fill="{NAM}" stroke="rgb(0 0 0/.3)"/>'
            f'<circle cx="{x - 9 * k}" cy="{y - 27 * k}" r="{4 * k}" fill="#fff"/><circle cx="{x + 9 * k}" cy="{y - 26 * k}" r="{3.4 * k}" fill="#fff"/>')


def hop(x, y, s=38):
    return f'<rect x="{x - s / 2}" y="{y - s}" width="{s}" height="{s}" fill="{GO}" stroke="rgb(0 0 0/.35)" stroke-width="1.5"/><path d="M{x - s / 2} {y - s}L{x + s / 2} {y}M{x + s / 2} {y - s}L{x - s / 2} {y}" stroke="rgb(0 0 0/.25)" stroke-width="2"/>'


def fig_banthietke():
    m = "mk-u4bt"
    b = t(132, 24, "Class: bản thiết kế", 15, INK, weight=700) + rect(10, 36, 244, 176, BG, AC, sw=2) + f'<rect x="10" y="36" width="244" height="32" rx="10" fill="var(--accent-soft)"/>' + t(132, 58, "Zombie.cs", 15, AC, weight=700, mono=True)
    b += t(26, 92, "Có gì", 12.5, MUT, "start", 700) + t(26, 112, "int mau", 14, INK, "start", 600, True) + t(26, 132, "float tocDo", 14, INK, "start", 600, True)
    b += t(26, 160, "Làm được gì", 12.5, MUT, "start", 700) + t(26, 180, "Di()", 14, INK, "start", 600, True) + t(26, 200, "NhanSatThuong()", 14, INK, "start", 600, True)
    b += t(540, 24, "Object: bản thật trong màn chơi", 15, INK, weight=700)
    for i, (n, mau, td, c, s) in enumerate((("Walker_1", "60", "1", "#6f9a55", 34), ("Walker_2", "20", "1", "#6f9a55", 34), ("Runner", "35", "3.5", "#dd8a2c", 30))):
        y = 36 + i * 62
        b += path(f"M258 {124}C300 124 296 {y + 26} 336 {y + 26}", AC, m, 1.8)
        b += rect(342, y, 408, 52, PLANE, LINE, rx=8) + f'<rect x="{372 - s / 2}" y="{y + 44 - s}" width="{s}" height="{s}" rx="3" fill="{c}" stroke="rgb(0 0 0/.3)"/>'
        b += t(408, y + 32, n, 14.5, INK, "start", 700) + t(530, y + 32, "mau&#160;=", 13, MUT, "start", 500, True) + t(584, y + 32, mau, 16, RED if i == 1 else INK, "start", 700, True) + t(630, y + 32, "tocDo&#160;=", 13, MUT, "start", 500, True) + t(700, y + 32, td, 16, INK, "start", 700, True)
    return svg(760, 226, b, "Một class Zombie, ba object Walker_1, Walker_2 và Runner, mỗi object có số máu và tốc độ riêng", m)


def fig_getcomponent():
    m = "mk-u4gc"
    b = t(150, 24, "Trong script Health", 14, MUT, weight=700) + rect(10, 38, 290, 62, BG, AC, sw=2) + t(24, 64, "nhay&#160;=", 14, INK, "start", 600, True) + t(24, 86, "GetComponent&lt;HitFlash&gt;();", 14, AC, "start", 700, True)
    b += t(585, 24, "Vật Walker", 14, MUT, weight=700)
    for i, (n, k) in enumerate((("Transform", 0), ("Sprite Renderer", 0), ("Health (Script)", 0), ("Hit Flash (Script)", 1), ("Walker Move (Script)", 0))):
        y = 38 + i * 36
        b += rect(440, y, 290, 30, "var(--accent-soft)" if k else BG, AC if k else LINE, rx=7, sw=2 if k else 1.2) + t(456, y + 20, n, 13.5, INK, "start", 700 if k else 500)
        if i < 3:
            b += t(424, y + 21, "✗", 14, MUT, "end")
    b += t(424, 167, "✓", 16, AC, "end", 700) + path("M304 70L396 70L396 162L402 162", AC, None, 2) + path("M438 172C360 200 200 190 150 106", TEAL, m, 2.2) + t(250, 196, "trả về đúng component này", 13, TEAL, weight=700)
    return svg(760, 226, b, "GetComponent HitFlash xét từng component trên vật Walker, bỏ qua Transform, Sprite Renderer, Health, và trả về Hit Flash", m)


def fig_donggoi():
    m = "mk-u4dg"
    b = rect(380, 14, 370, 196, BG, INK, sw=2) + t(565, 40, "Health", 16, INK, weight=700)
    b += rect(590, 72, 140, 76, PLANE, MUT, sw=1.6, extra='stroke-dasharray="6 4"') + t(660, 98, "private", 12.5, MUT, weight=600, mono=True) + t(660, 126, "mau = 40", 17, INK, weight=700, mono=True)
    b += rect(372, 92, 176, 40, "var(--accent-soft)", AC, sw=2) + t(460, 117, "NhanSatThuong()", 13.5, AC, weight=700, mono=True) + path("M550 112L586 112", AC, m, 2.2)
    b += t(394, 172, "Trừ máu, in thông báo, hết máu thì xóa vật.", 13, INK, "start") + t(394, 192, "Cả ba việc luôn đi cùng nhau.", 13, INK, "start", 600)
    b += rect(10, 26, 220, 40, BG, RED, sw=1.8) + t(120, 51, "walker.mau = -500", 13.5, RED, weight=600, mono=True) + path("M232 46L356 46", RED, m, 2.2) + f'<path d="M358 34L378 58M378 34L358 58" stroke="{RED}" stroke-width="3.5"/>'
    b += rect(10, 92, 262, 40, BG, "var(--ok)", sw=1.8) + t(141, 117, "walker.NhanSatThuong(20)", 13.5, "var(--ok)", weight=600, mono=True) + path("M274 112L366 112", "var(--ok)", m, 2.2)
    b += t(10, 172, "Bị khóa thì Rider báo đỏ ngay lúc viết,", 13, MUT, "start") + t(10, 192, "không phải đợi tới lúc chơi mới lộ ra.", 13, MUT, "start")
    return svg(760, 222, b, "Gán thẳng walker.mau bị chặn vì mau là private; gọi NhanSatThuong thì được và mọi việc đi kèm luôn chạy đủ", m)


def fig_kethua():
    m = "mk-u4kt"
    b = rect(250, 10, 260, 104, BG, AC, sw=2.2) + t(380, 36, "VatPham", 16, AC, weight=700, mono=True) + t(270, 64, "ten", 14, INK, "start", 600, True) + t(270, 90, "Nhat()", 14, INK, "start", 600, True) + t(496, 64, "biến", 12, MUT, "end") + t(496, 90, "in tên, rồi biến mất", 12, MUT, "end")
    b += path("M180 168L180 142L580 142L580 168M380 142L380 122", AC, None, 2) + f'<path d="M380 114L371 128L389 128z" fill="{BG}" stroke="{AC}" stroke-width="2"/>' + t(394, 134, "là một loại", 12, AC, "start", 600)
    for x, n, c, rows in ((20, "DongXu", ORG, (("ten", "có sẵn từ cha", 0), ("giaTri", "thêm mới", 1), ("Nhat()", "viết lại: cộng điểm", 2))), (420, "NamLon", RED, (("ten", "có sẵn từ cha", 0), ("lanTo", "thêm mới", 1), ("Nhat()", "viết lại: to lên", 2)))):
        b += rect(x, 168, 320, 132, BG, c, sw=2) + t(x + 160, 194, n, 16, c, weight=700, mono=True)
        for i, (a, d, k) in enumerate(rows):
            y = 222 + i * 26
            b += t(x + 18, y, a, 14, MUT if k == 0 else INK, "start", 500 if k == 0 else 700, True) + t(x + 302, y, d, 12.5, MUT if k == 0 else c, "end", 500 if k == 0 else 700)
    return svg(760, 312, b, "VatPham có ten và Nhat. DongXu và NamLon là hai loại VatPham: có sẵn ten, thêm giaTri hoặc lanTo, viết lại Nhat", m)


def fig_base():
    m = "mk-u4bs"
    b = t(200, 24, "DongXu.Nhat (bản của con)", 14, ORG, weight=700) + rect(20, 36, 360, 122, BG, ORG, sw=2)
    for i, (s, n) in enumerate((("nguoi.diem += giaTri;", 1), ('Debug.Log("+10 diem...");', 2), ("base.Nhat(nguoi);", 3))):
        b += num(48, 62 + i * 36, n, ORG) + t(74, 67 + i * 36, s, 14.5, INK, "start", 700 if n == 3 else 500, True)
    b += t(600, 24, "VatPham.Nhat (bản của cha)", 14, AC, weight=700) + rect(460, 60, 280, 98, BG, AC, sw=2)
    for i, (s, n) in enumerate((('Debug.Log("Nhat duoc...");', 4), ("Destroy(gameObject);", 5))):
        b += num(486, 90 + i * 38, n, AC) + t(508, 95 + i * 38, s, 13.5, INK, "start", 500, True)
    b += path("M286 134C360 134 390 90 452 90", AC, m, 2.4) + t(420, 150, "gọi cha", 12.5, AC, weight=700)
    return svg(760, 172, b, "Nhặt đồng xu: con cộng điểm, in điểm, rồi base.Nhat gọi bản của cha để in tên và xóa vật", m)


def fig_dahinh():
    m = "mk-u4dh"
    b = t(110, 26, "Người nhặt viết", 14, MUT, weight=700) + rect(10, 92, 206, 52, BG, AC, sw=2.2) + t(113, 124, "cacVat[i].Nhat(this)", 13.5, AC, weight=700, mono=True)
    b += t(330, 26, "Ô đang giữ", 14, MUT, weight=700) + t(600, 26, "Bản được chạy", 14, MUT, weight=700)
    for i, (n, c, d) in enumerate((("Hop go", INK, "in tên, biến mất"), ("Xu vang", ORG, "cộng 10 điểm, in tên, biến mất"), ("Nam", RED, "người to lên, in tên, biến mất"))):
        y = 40 + i * 58
        b += path(f"M218 118C246 118 246 {y + 24} 268 {y + 24}", AC, m, 1.8) + rect(274, y, 144, 48, PLANE, LINE, rx=8) + t(290, y + 29, f"[{i}]", 13, MUT, "start", 600, True) + t(326, y + 29, n, 13.5, INK, "start", 700)
        b += [hop(396, y + 38, 26), xu(396, y + 24, 14), nam(396, y + 40, .7)][i]
        b += path(f"M422 {y + 24}L456 {y + 24}", c if i else MUT, m, 2) + rect(462, y, 288, 48, BG, c if i else MUT, rx=8, sw=1.8) + t(478, y + 20, ["VatPham.Nhat", "DongXu.Nhat", "NamLon.Nhat"][i], 13, c if i else INK, "start", 700, True) + t(478, y + 38, d, 12.5, INK, "start")
    return svg(760, 214, b, "Cùng dòng cacVat[i].Nhat(this): hộp gỗ chạy bản của VatPham, xu vàng chạy bản của DongXu, nấm chạy bản của NamLon", m)


def _canh(cid, xong, mid):
    g = 300
    b = f'<rect x="0" y="{g}" width="760" height="100" fill="{GROUND}"/>'
    b += f'<ellipse cx="130" cy="{g + 26}" rx="34" ry="8" fill="rgb(0 0 0/.2)"/>' + nguoi(130, g + 24, 1.7)
    for x, on in ((330, not xong), (500, not xong), (660, True)):
        if on:
            b += f'<ellipse cx="{x}" cy="{g + 24}" rx="34" ry="7" fill="rgb(0 0 0/.2)"/>'
    if not xong:
        b += hop(330, g + 22, 64) + xu(500, g - 24, 36)
    else:
        for x, s in ((330, "Hop go"), (500, "Xu vang")):
            b += f'<circle cx="{x}" cy="{g - 12}" r="34" fill="none" stroke="#fff" stroke-width="2.5" stroke-dasharray="6 6"/>' + t(x, g - 7, "đã nhặt", 13, "#1d2733", weight=700)
        b += t(130, g - 122, "10 điểm", 17, "#1d2733", weight=700)
    b += nam(660, g + 22, 1.7)
    if xong:
        b += rect(300, 24, 300, 88, "rgb(20 22 27/.82)", "none", rx=8) + "".join(t(316, 50 + i * 24, s, 14, "#e8eaed", "start", 500, True) for i, s in enumerate(("Nhat duoc Hop go", "+10 diem, tong 10", "Nhat duoc Xu vang")))
    return svg(760, 400, scene_view(cid, 0, 0, 760, 400, b), "Sau khi bấm phím cách hai lần: hộp gỗ và đồng xu đã được nhặt, có 10 điểm, còn lại cây nấm" if xong else "Lúc đầu: người nhặt đứng bên trái, trước mặt là hộp gỗ, đồng xu và cây nấm", mid)


def fig_canh_dau():
    return _canh("cl-u4c1", False, "mk-u4c1")


def fig_canh_xong():
    return _canh("cl-u4c2", True, "mk-u4c2")


FIGS = dict(banthietke=fig_banthietke, getcomponent=fig_getcomponent, donggoi=fig_donggoi, kethua=fig_kethua, base=fig_base, dahinh=fig_dahinh,
            canh_dau=fig_canh_dau, canh_xong=fig_canh_xong)
