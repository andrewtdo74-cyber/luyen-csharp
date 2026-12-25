#!/usr/bin/env python3
"""Hinh SVG cho buoi 8 (chuan hoa, dich tru dau, magnitude, MoveTowards va Lerp, Sin, Atan2, chuot, trong so)."""
from hinh_unity import *

NEN = "#eef3f8"


def _tia(cid, deu, mid):
    cx, cy, k = 380, 206, 26
    b = f'<rect width="760" height="400" fill="#7f9a78"/>'
    for i in range(-15, 16):
        b += f'<path d="M{cx + i * k} 0V400M0 {cy + i * k}H760" stroke="rgb(255 255 255/.16)"/>'
    b += f'<circle cx="{cx}" cy="{cy}" r="{5 * k}" fill="rgb(255 255 255/.14)" stroke="#fff" stroke-width="2.4" stroke-dasharray="7 6"/>'
    for i in range(8):
        dx, dy = round(cos(radians(45 * i)), 3), -round(sin(radians(45 * i)), 3)
        L = 5 * (1 if deu or i % 2 == 0 else 2 ** .5)
        x, y = cx + dx * L * k, cy + dy * L * k
        c = "#ffd45e" if deu or i % 2 == 0 else "#e2513f"
        b += f'<path d="M{cx} {cy}L{x:.1f} {y:.1f}" stroke="{c}" stroke-width="5"/><circle cx="{x:.1f}" cy="{y:.1f}" r="12" fill="{c}" stroke="#1d2733" stroke-width="1.6"/>'
        if i in (0, 1, 3, 4):
            b += t(round(x + (24 if dx > 0 else -24), 1), round(y + 6, 1), "5" if deu or i % 2 == 0 else "7.1", 19, "#fff", "start" if dx > 0 else "end", 700, True)
    b += f'<circle cx="{cx}" cy="{cy}" r="15" fill="#5c96eb" stroke="#1d2733" stroke-width="1.6"/>'
    return svg(760, 400, scene_view(cid, 0, 0, 760, 400, b), "Có normalized: tám hướng đều đi được 5 unit, nằm trên cùng một vòng tròn" if deu else "Quên normalized: đi thẳng được 5 unit nhưng đi chéo được 7.1 unit, vượt ra ngoài vòng tròn", mid)


def fig_canh_cheo():
    return _tia("cl-u8a", False, "mk-u8a")


def fig_canh_deu():
    return _tia("cl-u8b", True, "mk-u8b")


def _luoi(x0, y0, k, nx, ny, so=True):
    """Luoi toa do, goc (0, 0) o (x0, y0)."""
    o = "".join(f'<path d="M{x0 + i * k} {y0}V{y0 - ny * k}" stroke="{LINE}"/>' + (t(x0 + i * k, y0 + 17, i, 12, MUT, mono=True) if so else "") for i in range(nx + 1))
    o += "".join(f'<path d="M{x0} {y0 - i * k}H{x0 + nx * k}" stroke="{LINE}"/>' + (t(x0 - 10, y0 - i * k + 4, i, 12, MUT, "end", mono=True) if so and i else "") for i in range(ny + 1))
    return o + f'<path d="M{x0} {y0 - ny * k}V{y0}H{x0 + nx * k}" stroke="{MUT}" stroke-width="1.8" fill="none"/>'


def _mt(x1, y1, x2, y2, c, m, w=4):
    return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{c}" stroke-width="{w}" marker-end="url(#{m})"/>'


def _dau(m, c):
    return f'<defs><marker id="{m}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker></defs>'


def fig_tru():
    m = "mk-u8tr"
    x0, y0, k = 50, 236, 38
    X, Y = lambda a: x0 + a * k, lambda a: y0 - a * k
    b = _dau(m + "A", AC) + _luoi(x0, y0, k, 7, 5)
    b += f'<path d="M{X(1)} {Y(1)}H{X(4)}" stroke="{ORG}" stroke-width="2.6" stroke-dasharray="6 5"/><path d="M{X(4)} {Y(1)}V{Y(5)}" stroke="{TEAL}" stroke-width="2.6" stroke-dasharray="6 5"/>' + t(X(2.5), Y(1) + 20, "3", 17, ORG, weight=700, mono=True) + t(X(4) + 12, Y(3) + 5, "4", 17, TEAL, "start", 700, True)
    b += _mt(X(1), Y(1), X(4) - 5, Y(5) + 7, AC, m + "A") + f'<circle cx="{X(1)}" cy="{Y(1)}" r="8" fill="#5c96eb"/><circle cx="{X(4)}" cy="{Y(5)}" r="8" fill="#c9473c"/>'
    b += t(X(1), Y(1) + 24, "A (1, 1)", 14, INK, weight=700) + t(X(4) + 16, Y(5) + 4, "B (4, 5)", 14, INK, "start", 700)
    b += rect(400, 60, 340, 134, PLANE, LINE) + t(420, 92, "B - A", 17, INK, "start", 700, True) + t(420, 122, "= (4 - 1, 5 - 1)", 17, INK, "start", 500, True) + t(420, 152, "= (3, 4)", 17, AC, "start", 700, True) + t(420, 180, "đi sang phải 3, đi lên 4", 13.5, MUT, "start")
    return svg(760, 264, b, "A ở (1, 1), B ở (4, 5): mũi tên từ A tới B là (3, 4), sang phải 3 và lên 4", m)


def fig_chuan():
    m = "mk-u8ch"
    k = 36
    b = _dau(m + "A", AC) + _dau(m + "B", ORG)
    for x0, v, c, n, mk in ((60, (3, 4), AC, "magnitude = 5", "A"), (460, (.6, .8), ORG, "magnitude = 1", "B")):
        y0 = 206
        b += _luoi(x0, y0, k, 4, 5, False) + f'<circle cx="{x0}" cy="{y0}" r="5" fill="{INK}"/>' + _mt(x0, y0, round(x0 + v[0] * k, 1), round(y0 - v[1] * k, 1), c, m + mk)
        b += t(x0 + 158, 96, f"({v[0]:g}, {v[1]:g})", 18, c, "start", 700, True) + t(x0 + 158, 122, n, 13.5, INK, "start", 500, True)
    b += path("M330 160L446 160", MUT, m, 2.4) + t(388, 148, ".normalized", 13.5, INK, weight=700, mono=True) + t(388, 180, "chia cho 5", 12.5, MUT)
    b += f'<path d="M460 {206 - k}A{k} {k} 0 0 1 {460 + k} 206" stroke="{ORG}" stroke-width="1.6" stroke-dasharray="4 4" fill="none"/>'
    return svg(760, 222, b, "Mũi tên (3, 4) dài 5, chia cho 5 thành (0.6, 0.8) dài đúng 1 mà vẫn cùng hướng", m)


def fig_toidich():
    m = "mk-u8td"
    x0, w = 220, 480
    b = t(x0, 20, "0", 13, MUT, mono=True) + t(x0 + w, 20, "đích 10", 13, MUT, weight=600)
    b += f'<path d="M{x0} 28V206M{x0 + w} 28V206" stroke="{LINE}" stroke-width="1.6" stroke-dasharray="4 4"/>'
    lerp, x = [0], 0
    for _ in range(9):
        x += (10 - x) * .3
        lerp.append(x)
    for y, h, d, c, ds in ((62, "MoveTowards", "bước bằng nhau, tới nơi thì dừng", AC, [min(10, i * 1.5) for i in range(8)]), (150, "Lerp từ chỗ đang đứng", "mỗi lần đi 30% quãng còn lại", ORG, lerp)):
        b += t(200, y, h, 14, c, "end", 700) + "".join(t(200, y + 19 + i * 15, s, 12, MUT, "end") for i, s in enumerate(_chia(d, 22)))
        b += f'<path d="M{x0} {y + 8}H{x0 + w}" stroke="{LINE}" stroke-width="2"/>' + "".join(f'<circle cx="{x0 + v / 10 * w:.1f}" cy="{y + 8}" r="8" fill="{c}" opacity="{.35 + .65 * i / (len(ds) - 1):.2f}"/>' for i, v in enumerate(ds))
        b += t(x0 + w / 2, y + 40, "đều nhau" if c == AC else "nhanh lúc đầu, chậm dần, sát đích thì nhích từng chút", 12.5, INK, weight=600)
    return svg(760, 214, b, "MoveTowards đi các bước bằng nhau rồi dừng đúng đích; Lerp gọi lại mỗi khung thì nhanh lúc đầu và chậm dần khi gần đích", m)


def _chia(s, n):
    a, b = "", ""
    for w in s.split():
        if not b and len(a) + len(w) < n:
            a += (" " if a else "") + w
        else:
            b += (" " if b else "") + w
    return [x for x in (a, b) if x]


def fig_sin():
    m = "mk-u8sn"
    x0, y0, w, A = 90, 110, 560, 62
    d = "M" + "L".join(f"{x0 + i * 5} {y0 - A * sin(radians(i * 5 / 187 * 360)):.1f}" for i in range(int(w / 5) + 1))
    b = path(f"M{x0} {y0}L{x0 + w + 40} {y0}", MUT, m, 1.6) + t(x0 + w + 6, y0 - 10, "Time.time", 13, MUT, "start", 500, True) + path(d, AC, None, 3.2)
    b += "".join(f'<path d="M{x0} {y0 + s * A}H{x0 + w}" stroke="{LINE}" stroke-dasharray="4 4" stroke-width="1.4"/>' for s in (-1, 1)) + t(x0 - 10, y0 - A + 5, "1", 13, INK, "end", 600, True) + t(x0 - 10, y0 + 5, "0", 13, INK, "end", 600, True) + t(x0 - 10, y0 + A + 5, "-1", 13, INK, "end", 600, True)
    b += path(f"M{x0 + 47} {y0 - 3}L{x0 + 47} {y0 - A + 3}", ORG, m, 2.4) + t(x0 + 47, y0 - A - 16, "bienDo: cao bao nhiêu", 13.5, ORG, "start", 700)
    b += path(f"M{x0 + 190} {y0 + A + 20}L{x0 + 374} {y0 + A + 20}", TEAL, m, 2.4) + t(x0 + 281, y0 + A + 40, "nhip lớn thì một lượt ngắn lại, tức là nhanh hơn", 13.5, TEAL, weight=700)
    return svg(760, 222, b, "Đồ thị Sin chạy êm giữa 1 và -1: bienDo quyết định độ cao, nhip quyết định lên xuống nhanh hay chậm", m)


def fig_goc():
    m = "mk-u8gc"
    b = _dau(m + "A", AC)
    for cx, g in ((130, 30), (380, 135), (630, -60)):
        cy, L = 116, 84
        a = radians(g)
        x, y = cx + L * cos(a), cy - L * sin(a)
        b += f'<path d="M{cx - 96} {cy}H{cx + 100}M{cx} {cy - 96}V{cy + 90}" stroke="{LINE}" stroke-width="1.6"/>' + t(cx + 100, cy + 17, "0°", 12.5, MUT, "end", 600)
        b += f'<path d="M{cx + 34} {cy}A34 34 0 0 {0 if g > 0 else 1} {cx + 34 * cos(a):.1f} {cy - 34 * sin(a):.1f}" stroke="{ORG}" stroke-width="2.6" fill="none"/>' + _mt(cx, cy, round(x, 1), round(y, 1), AC, m + "A") + f'<circle cx="{cx}" cy="{cy}" r="6" fill="{INK}"/>'
        h = radians(g / 2)
        b += t(round(cx + 58 * cos(h), 1), round(cy - 54 * sin(h) + 5, 1), f"{g}°", 14.5, ORG, weight=700)
        b += t(cx, 228, f"hướng ({cos(a):.2f}, {sin(a):.2f})", 13, INK, weight=600, mono=True)
    return svg(760, 240, b, "Ba hướng và góc của chúng: 30 độ chỉ lên bên phải, 135 độ chỉ lên bên trái, -60 độ chỉ xuống bên phải", m)


def fig_chuot():
    m = "mk-u8cu"
    b = ""
    for x0, h, c, a, z, giua, dm in ((20, "Màn hình, tính bằng điểm ảnh", ORG, "(0, 0)", "(1920, 1080)", "", "(1440, 810)"), (430, "Màn chơi, tính bằng unit", AC, "(-8.9, -5)", "(8.9, 5)", "(0, 0)", "(4.4, 2.5)")):
        w, hh, y = 310, 174, 34
        b += t(x0 + w / 2, 22, h, 14, c, weight=700) + rect(x0, y, w, hh, PLANE, c, rx=6, sw=2) + t(x0 + 6, y + hh + 18, a, 13, INK, "start", 600, True) + t(x0 + w - 8, y + 18, z, 13, INK, "end", 600, True)
        px, py = x0 + w * .75, y + hh * .25
        b += f'<path d="M{px} {py}l0 20l5 -4l4 9l5 -2l-4 -9l7 -1z" fill="{INK}" stroke="{BG}" stroke-width="1.4"/>' + t(px - 8, py - 6, dm, 14, INK, "end", 700, True)
        if giua:
            b += f'<circle cx="{x0 + w / 2}" cy="{y + hh / 2}" r="4" fill="{AC}"/>' + t(x0 + w / 2 - 8, y + hh / 2 + 18, giua, 13, AC, "end", 600, True)
        else:
            b += f'<circle cx="{x0}" cy="{y + hh}" r="4.5" fill="{ORG}"/>'
    b += path("M336 122L422 122", MUT, m, 2.4) + t(379, 246, "ScreenToWorldPoint, camera ở (0, 0), Size 5", 13.5, INK, weight=600)
    return svg(760, 256, b, "Chuột ở điểm ảnh (1440, 810) trên màn hình 1920 x 1080 tương ứng với vị trí (4.4, 2.5) trong màn chơi khi camera ở gốc và Size 5", m)


def fig_trongso():
    m = "mk-u8ts"
    x0, k = 55, 65
    b, x = "", x0
    for n, w, c in (("Thức ăn", 5, "#6f9a55"), ("Băng gạc", 3, "#5c96eb"), ("Đạn 9mm", 2, "#c98d13")):
        b += f'<rect x="{x}" y="56" width="{w * k}" height="50" fill="{c}" stroke="{BG}" stroke-width="2"/>' + t(x + w * k / 2, 78, n, 14.5, "#fff", weight=700) + t(x + w * k / 2, 97, f"{w * 10}%", 13, "#fff", weight=600)
        x += w * k
    for i in range(10):
        b += t(x0 + i * k + k / 2, 126, i, 13.5, INK if i != 6 else ORG, weight=700 if i == 6 else 500, mono=True)
    b += path(f"M{x0 + 6.5 * k} 18L{x0 + 6.5 * k} 52", ORG, m, 2.6) + t(x0 + 6.5 * k + 12, 32, "roi = 6", 14.5, ORG, "start", 700, True)
    b += t(380, 156, "6 không nhỏ hơn 5, trừ đi 5 còn 1. Rồi 1 nhỏ hơn 3, vậy là Băng gạc.", 13.5, INK, weight=600)
    return svg(760, 168, b, "Thanh 10 ô: ô 0 tới 4 là thức ăn, 5 tới 7 là băng gạc, 8 và 9 là đạn; bốc ra số 6 thì được băng gạc", m)


FIGS = dict(canh_cheo=fig_canh_cheo, canh_deu=fig_canh_deu, tru=fig_tru, chuan=fig_chuan, toidich=fig_toidich, sin=fig_sin, goc=fig_goc, chuot=fig_chuot, trongso=fig_trongso)
