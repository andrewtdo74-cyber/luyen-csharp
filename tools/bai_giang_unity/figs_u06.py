#!/usr/bin/env python3
"""Hinh SVG cho buoi 6 (Filter Mode, Projection, Size, PPU, sprite sheet, pivot, Sorting Layer, Town_01)."""
from hinh_unity import *
from anh_u06 import hinh_mau

MAU = hinh_mau()
TROI = "#a9c7e8"


def pixel(o, x, y, k):
    """Ve o thu o (0-7) cua hinh mau bang cac o vuong canh k. Gop cac diem cung mau lien nhau tren mot hang."""
    ox, oy, s = o % 4 * 16, o // 4 * 16, ""
    for j in range(16):
        i = 0
        while i < 16:
            c = MAU.getpixel((ox + i, oy + j))
            n = 1
            while i + n < 16 and MAU.getpixel((ox + i + n, oy + j)) == c:
                n += 1
            if c[3]:
                s += f'<rect x="{x + i * k:.6g}" y="{y + j * k:.6g}" width="{n * k:.6g}" height="{k:.6g}" fill="#{c[0]:02x}{c[1]:02x}{c[2]:02x}"/>'
            i += n
    return f'<g shape-rendering="crispEdges">{s}</g>'


def _net(cid, nhoe, mid):
    b = pixel(0, 100, 72, 16) + pixel(4, 420, 72, 16)
    if nhoe:
        b = f'<filter id="{cid}f" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="8"/></filter><g filter="url(#{cid}f)">{b}</g>'
    return svg(760, 400, scene_view(cid, 0, 0, 760, 400, b), "Đồng xu và cái cây phóng to: viền mờ, màu lem vào nhau" if nhoe else "Đồng xu và cái cây phóng to: từng điểm ảnh vuông vức, viền sắc nét", mid)


def fig_canh_nhoe():
    return _net("cl-u6a", True, "mk-u6a")


def fig_canh_net():
    return _net("cl-u6b", False, "mk-u6b")


def _cay(x, y, h):
    k = h / 16
    return pixel(4, x - h / 2, y - h, k)


def _chieu(cid, phoi, mid):
    b = f'<rect x="0" y="{190 if phoi else 300}" width="760" height="230" fill="{GROUND}"/>'
    for x, y, h, n in (((560, 222, 70, 3), (400, 262, 120, 2), (190, 350, 220, 1)) if phoi else ((590, 330, 170, 3), (400, 330, 170, 2), (210, 330, 170, 1))):
        b += _cay(x, y, h) + t(x, y + 24, n, 17, "#1d2733", weight=700)
    return svg(760, 400, scene_view(cid, 0, 0, 760, 400, b), "Camera Perspective: cây số 1 ở gần to nhất, cây số 3 ở xa nhỏ nhất" if phoi else "Camera Orthographic: ba cây vẽ to bằng nhau dù đứng xa gần khác nhau", mid)


def fig_canh_phoi():
    return _chieu("cl-u6c", True, "mk-u6c")


def fig_canh_truc():
    return _chieu("cl-u6d", False, "mk-u6d")


def fig_size():
    m = "mk-u6sz"
    x, y, w, h = 120, 24, 356, 200
    b = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{TROI}" stroke="{INK}" stroke-width="2.4"/>'
    for i in range(1, 18):
        b += f'<path d="M{x + i * 20} {y}L{x + i * 20} {y + h}" stroke="rgb(255 255 255/.45)"/>'
    for i in range(1, 10):
        b += f'<path d="M{x} {y + i * 20}L{x + w} {y + i * 20}" stroke="rgb(255 255 255/.45)"/>'
    b += f'<circle cx="{x + w / 2}" cy="{y + h / 2}" r="5" fill="{INK}"/>' + t(x + w / 2 + 12, y + h / 2 + 5, "vị trí camera", 13, "#1d2733", "start", 700)
    b += path(f"M{x - 18} {y + 100}L{x - 18} {y + 2}", AC, m, 2.4) + path(f"M{x - 18} {y + 100}L{x - 18} {y + 198}", MUT, m, 1.8) + t(x - 30, y + 55, "Size", 14, AC, "end", 700) + t(x - 30, y + 73, "5 unit", 13, AC, "end", 600) + t(x - 30, y + 156, "5 unit", 13, MUT, "end")
    b += path(f"M{x + 2} {y + h + 18}L{x + w - 2} {y + h + 18}", MUT, m, 1.8) + t(x + w / 2, y + h + 38, "17.8 unit", 14, INK, weight=700)
    b += rect(520, 60, 230, 128, PLANE, LINE) + t(536, 88, "Chiều cao", 13, MUT, "start", 600) + t(536, 108, "Size × 2 = 10", 14.5, INK, "start", 700, True) + t(536, 144, "Chiều rộng", 13, MUT, "start", 600) + t(536, 164, "10 × 16/9 = 17.8", 14.5, INK, "start", 700, True)
    return svg(760, 272, b, "Vùng nhìn của camera Size 5 ở màn hình 16:9 cao 10 unit và rộng 17.8 unit, mỗi ô lưới là 1 unit", m)


def fig_ppu():
    b = ""
    u, y = 84, 216
    b += f'<path d="M10 {y}L750 {y}" stroke="{MUT}" stroke-width="2"/>'
    for cx, s, n, d, c in ((130, 2, "PPU 32", "2 unit", MUT), (390, 1, "PPU 64", "1 unit", AC), (620, .64, "PPU 100", "0.64 unit", MUT)):
        for i in range(-1 if s < 2 else -1, 1):
            for j in range(2):
                b += f'<rect x="{cx + i * u}" y="{y - (j + 1) * u}" width="{u}" height="{u}" fill="none" stroke="{LINE}" stroke-dasharray="4 4"/>'
        b += pixel(6, cx - s * u / 2, y - s * u, s * u / 16) + t(cx, y + 26, n, 15, c if c == AC else INK, weight=700) + t(cx, y + 46, "rộng " + d, 13, MUT)
    b += t(cx + 98, y - u / 2 + 4, "ô 1 unit", 12.5, MUT, "start")
    return svg(760, 272, b, "Cùng hình 64 điểm ảnh: PPU 32 thì rộng 2 unit, PPU 64 rộng 1 unit, PPU 100 chỉ rộng 0.64 unit", "mk-u6pp")


def fig_sheet():
    k, x0, y0 = 7.5, 20, 16
    b = f'<rect x="{x0}" y="{y0}" width="{64 * k}" height="{32 * k}" fill="{TROI}"/>'
    for o in range(8):
        x, y = x0 + o % 4 * 16 * k, y0 + o // 4 * 16 * k
        b += pixel(o, x, y, k) + f'<rect x="{x}" y="{y}" width="{16 * k}" height="{16 * k}" fill="none" stroke="#e0322a" stroke-width="2"/>'
        b += f'<rect x="{x + 4}" y="{y + 4}" width="28" height="20" rx="4" fill="rgb(20 22 27/.78)"/>' + t(x + 18, y + 19, f"_{o}", 13, "#fff", weight=700, mono=True)
    b += t(530, 50, "Hàng trên", 14.5, INK, "start", 700) + lines(530, 72, ["bốn khung của", "đồng xu đang quay"], 13.5, MUT)
    b += t(530, 154, "Hàng dưới", 14.5, INK, "start", 700) + lines(530, 176, ["bốn món riêng: cây,", "đá, rương, đất cỏ"], 13.5, MUT)
    return svg(760, 270, b, "Tấm hình mẫu được cắt thành tám ô: bốn khung đồng xu đánh số 0 tới 3, cây số 4, đá số 5, rương số 6, đất cỏ số 7", "mk-u6sh")


def fig_pivot():
    m = "mk-u6pv"
    b = ""
    for x0, n, sau, c in ((10, "Pivot ở giữa hình", 1, RED), (395, "Pivot ở bàn chân", 0, "var(--ok)")):
        g = 150
        v = "".join(_cay(x, g + (h / 2 if sau else 0), h) for x, h in ((x0 + 110, 64), (x0 + 240, 124)))
        d = f'<rect x="{x0}" y="{g}" width="355" height="70" fill="#8a5a34"/>'
        b += scene_view(f"cl-u6pv{sau}", x0, 10, 355, 210, (d + v) if sau else (v + d)) + f'<path d="M{x0} {g}L{x0 + 355} {g}" stroke="#fff" stroke-width="2" stroke-dasharray="7 5"/>' + t(x0 + 345, g - 8, "y = 0", 13, "#1d2733", "end", 700, True)
        b += "".join(f'<circle cx="{x}" cy="{g}" r="6" fill="{AC}" stroke="#fff" stroke-width="2"/>' for x in (x0 + 110, x0 + 240)) + t(x0 + 177, 244, n, 14.5, c, weight=700)
    return svg(760, 256, b, "Pivot ở giữa thì nửa dưới của cây chìm vào đất; pivot ở chân thì cây thấp và cây cao đều đứng đúng mặt đất", m)


LOP = (("Troi", "trời, phố xa", "#6fa4b8"), ("Nha", "base, 7 tòa nhà", "#a5683f"), ("Duong", "vỉa hè, mặt đường", "#6a6d78"), ("Vat", "wall, đồ vật", "#b98a55"), ("NhanVat", "Player, zombie", "#5c96eb"), ("HieuUng", "tia lửa, thanh máu", "#e6b030"))


def fig_lop():
    m = "mk-u6lp"
    b = win(10, 10, 250, 244, "Sorting Layers")
    for i, (n, d, c) in enumerate((("Default", "", "none"),) + LOP):
        y = 42 + i * 29
        b += rect(22, y, 226, 25, PLANE, LINE, rx=5) + t(34, y + 17, "=", 13, MUT, "start") + (f'<rect x="52" y="{y + 7}" width="11" height="11" rx="2" fill="{c}"/>' if c != "none" else "") + t(74, y + 17, n, 13, INK if c != "none" else MUT, "start", 600, True)
    b += path("M276 50L276 240", MUT, m, 2) + t(288, 54, "vẽ trước,", 12.5, MUT, "start") + t(288, 70, "nằm sau", 12.5, MUT, "start") + t(288, 226, "vẽ sau,", 12.5, INK, "start", 700) + t(288, 242, "nằm trước", 12.5, INK, "start", 700)
    for i, (n, d, c) in enumerate(LOP):
        x, y = 372 + i * 38, 26 + i * 27
        b += f'<rect x="{x}" y="{y}" width="184" height="92" rx="6" fill="{c}" stroke="{BG}" stroke-width="2.5"/>' + t(x + 10, y + 19, n, 13, "#fff" if n != "HieuUng" else "#1d2733", "start", 700, True)
    b += t(372 + 5 * 38 + 10, 26 + 5 * 27 + 42, "Order in Layer", 12.5, "#1d2733", "start", 600) + t(372 + 5 * 38 + 10, 26 + 5 * 27 + 60, "xếp thứ tự trong lớp", 12.5, "#1d2733", "start")
    return svg(760, 264, b, "Danh sách Sorting Layers từ trên xuống: Troi, Nha, Duong, Vat, NhanVat, HieuUng; lớp ở dưới danh sách được vẽ đè lên lớp ở trên", m)


def _anh(ten, mo_ta, mid):
    return svg(760, 427, f'<image href="unity/hinh-bai/{ten}.png" width="760" height="427" preserveAspectRatio="none"/>', mo_ta, mid)


def fig_canh_townkhoi():
    return _anh("u06-khoi", "Town_01 bằng hình khối: base nâu, wall nhạt màu, Player xanh, ba zombie đỏ đi tới từ bên phải", "mk-u6t1")


def fig_canh_town():
    return _anh("u06-hinh", "Town_01 bằng bộ hình tạm: căn nhà HOME, wall gỗ, Player cầm súng, ba Walker đi tới, phía sau là thành phố", "mk-u6t2")


def fig_slot():
    b = f'<path d="M10 112L750 112" stroke="{MUT}" stroke-width="2"/>'
    X = lambda x: 440 + (x + 3) * 17.2
    for x, n, c in ((-23, "Police", 0), (-18, "Gun Store", 0), (-13, "Church", 0), (-8, "Super- market", 0), (-3, "BASE", 1), (2, "Hardware", 0), (7, "Gas", 0), (12, "Hospital", 0)):
        w, h = 4 * 17.2, 58 if not c else 70
        b += rect(X(x) - w / 2, 112 - h, w, h, "var(--accent-soft)" if c else PLANE, AC if c else LINE, rx=4, sw=2 if c else 1.4)
        ws = n.split(" ") if n in ("Gun Store", "Super- market") else [n]
        for i, s in enumerate(ws):
            b += t(X(x), 112 - h / 2 + 5 + (i - (len(ws) - 1) / 2) * 15, s, 12, AC if c else INK, weight=700)
        b += t(X(x), 134, x, 13, AC if c else INK, weight=700 if c else 600, mono=True)
    b += rect(X(0) - 5, 78, 10, 34, "#b98a55", "none", rx=2) + t(X(0), 156, "wall ở 0", 12.5, INK, weight=600)
    b += t(X(-15.5), 28, "benTrai: 4 ô", 13.5, INK, weight=700) + t(X(7), 28, "benPhai: 3 ô", 13.5, INK, weight=700)
    return svg(760, 168, b, "Bên trái base ở x -8, -13, -18, -23 là Supermarket, Church, Gun Store, Police; bên phải ở x 2, 7, 12 là Hardware, Gas, Hospital", "mk-u6sl")


FIGS = dict(canh_nhoe=fig_canh_nhoe, canh_net=fig_canh_net, canh_phoi=fig_canh_phoi, canh_truc=fig_canh_truc, size=fig_size, ppu=fig_ppu, sheet=fig_sheet,
            pivot=fig_pivot, lop=fig_lop, canh_townkhoi=fig_canh_townkhoi, canh_town=fig_canh_town, slot=fig_slot)
