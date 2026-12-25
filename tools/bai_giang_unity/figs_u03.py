#!/usr/bin/env python3
"""Hinh SVG cho buoi 3 (ba phan cua script, doi song bien, kieu du lieu, doc phim, phuong thuc, for, tham chieu script)."""
from hinh_unity import *

OK = "var(--ok)"


def fig_baphan():
    m = "mk-u3bp"
    b = editor(10, 10, 420, 376, "MayBom.cs")
    rows = [("public class MayBom : MonoBehaviour", 0, 0), ("{", 0, 0), ("public BongBay bong;", 1, 1), ("private int soLanBom = 0;", 1, 1), ("", 0, 0), ("void Start() { ... }", 1, 2), ("void Update()", 1, 2), ("{", 1, 2),
            ("DemLanBom();", 2, 2), ("}", 1, 2), ("", 0, 0), ("void DemLanBom()", 1, 3), ("{", 1, 3), ("soLanBom++;", 2, 3), ("}", 1, 3), ("}", 0, 0)]
    y0, g = 60, 21
    for a, z, c in ((2, 3, AC), (5, 9, TEAL), (11, 14, ORG)):
        b += rect(38, y0 + a * g - 16, 378, (z - a + 1) * g + 2, "none", c, rx=6, sw=1.8)
    for i, (s, d, k) in enumerate(rows):
        b += t(24 + d * 26, y0 + i * g, s.replace(" ", "&#160;"), 13.5, INK if k else MUT, "start", 600 if k else 500, True)
    for y, c, n, h, d1, d2 in ((y0 + 2.5 * g, AC, 1, "Biến của class", "Cả script cùng nhớ và cùng dùng.", "Để public thì hiện ra Inspector."),
                               (y0 + 7 * g, TEAL, 2, "Phương thức của Unity", "Unity tự gọi vào đúng lúc.", "Sai một chữ trong tên là không chạy."),
                               (y0 + 12.5 * g, ORG, 3, "Phương thức của bạn", "Bạn đặt tên, bạn gọi.", "Không ai gọi thì không chạy.")):
        y = round(y - 4)
        b += path(f"M418 {y}L466 {y}", c, None, 2) + num(482, y, n, c) + t(506, y - 8, h, 15.5, INK, "start", 700) + lines(506, y + 12, [d1, d2], 13, MUT)
    return svg(760, 398, b, "Script MayBom gồm ba phần: biến của class, phương thức của Unity là Start và Update, và phương thức của bạn là DemLanBom", m)


def fig_doisong():
    m = "mk-u3ds"
    b = t(136, 30, "Khung hình", 13, MUT, "end")
    for i in range(4):
        x = 160 + i * 150
        b += rect(x, 12, 130, 28, PLANE, LINE, rx=6) + t(x + 65, 31, f"Update lần {i + 1}", 13, INK, weight=600)
    b += t(136, 78, "Biến của class", 14, AC, "end", 700) + t(136, 97, "int diem", 12.5, MUT, "end", 500, True)
    b += rect(152, 56, 596, 58, "var(--accent-soft)", AC, rx=10, sw=1.8)
    for i in range(4):
        x = 160 + i * 150
        b += t(x + 65, 94, str(i + 1), 26, AC, weight=700, mono=True)
        if i < 3:
            b += path(f"M{x + 92} 85L{x + 188} 85", AC, m)
    b += t(136, 152, "Biến trong Update", 14, ORG, "end", 700) + t(136, 171, "int tam", 12.5, MUT, "end", 500, True)
    for i in range(4):
        x = 160 + i * 150
        b += rect(x, 130, 130, 58, BG, ORG, rx=10, sw=1.8, extra='stroke-dasharray="6 4"') + t(x + 65, 160, "1", 26, ORG, weight=700, mono=True) + t(x + 65, 179, "xong thì bỏ", 11.5, MUT)
    b += t(450, 214, "Hộp trên chỉ có một và được dùng mãi. Hộp dưới mỗi khung hình là một hộp mới, bắt đầu lại từ 0.", 13, INK)
    return svg(760, 226, b, "Sau bốn lần Update, biến của class tăng 1, 2, 3, 4, còn biến khai báo trong Update lần nào cũng bằng 1", m)


def fig_kieu():
    m = "mk-u3k"
    b = editor(10, 10, 356, 262, "BongBay.cs") + win(430, 10, 320, 262, "Inspector")
    b += t(444, 58, "▾ Bong Bay (Script)", 13, INK, "start", 700)
    rows = [("public int soLan = 3;", "So Lan", "3"), ("public float co = 1.5f;", "Co", "1.5"), ('public string ten = "Bong";', "Ten", "Bong"),
            ("public bool daNo = false;", "Da No", None), ("public Color mauSac;", "Mau Sac", "#"), ("public MayBom may;", "May", "None (May Bom)")]
    for i, (c, n, v) in enumerate(rows):
        y = 70 + i * 33
        k = c.split()[1]
        b += t(26, y + 14, "public&#160;", 13, MUT, "start", 500, True) + t(26 + 7 * 7.8, y + 14, k, 13, AC, "start", 700, True) + t(26 + (8 + len(k)) * 7.8, y + 14, c.split(k, 1)[1].strip().replace(" ", "&#160;"), 13, INK, "start", 500, True)
        b += path(f"M372 {y + 10}L422 {y + 10}", MUT, m, 1.6)
        if v is None:
            b += t(444, y + 14, n, 12, INK, "start", 500) + rect(590, y + 1, 18, 18, PLANE, LINE, rx=4) + t(616, y + 14, "tick = true", 11.5, MUT, "start")
        elif v == "#":
            b += t(444, y + 14, n, 12, INK, "start", 500) + rect(590, y, 146, 20, "#e8803a", LINE, rx=4)
        else:
            b += field(444, y, 292, n, v, INK, i == 5)
    return svg(760, 284, b, "Sáu biến public và ô tương ứng trong Inspector: số nguyên, số lẻ, chữ, ô tick, ô màu, và ô kéo thả một script khác", m)


def fig_phim():
    m = "mk-u3p"
    x0, w, n = 214, 53, 10
    b = t(200, 34, "Ngón tay", 13.5, INK, "end", 700)
    b += path(f"M{x0} 40L{x0 + 2 * w} 40L{x0 + 2 * w + 8} 18L{x0 + 7 * w} 18L{x0 + 7 * w + 8} 40L{x0 + n * w} 40", INK, None, 2.4)
    b += t(x0 + 4.6 * w, 36, "đang giữ phím", 12.5, MUT) + t(x0 + 2 * w - 6, 16, "bấm xuống", 12, MUT, "end") + t(x0 + 7 * w + 14, 16, "nhả ra", 12, MUT, "start")
    b += t(200, 72, "Khung hình", 13.5, INK, "end", 700)
    for i in range(n):
        b += rect(x0 + i * w + 2, 54, w - 4, 26, PLANE, LINE, rx=5) + t(x0 + i * w + w / 2, 72, str(i + 1), 13, INK, weight=600)
    for r, (ten, dung, c) in enumerate((("isPressed", range(2, 7), AC), ("wasPressedThisFrame", (2,), ORG))):
        y = 96 + r * 50
        b += t(200, y + 23, ten, 13.5 if r == 0 else 13, c, "end", 700, True)
        for i in range(n):
            d = i in dung
            b += rect(x0 + i * w + 2, y, w - 4, 36, c if d else BG, c if d else LINE, rx=6) + t(x0 + i * w + w / 2, y + 23, "true" if d else "false", 12.5, BG if d else MUT, weight=700 if d else 400, mono=True)
    b += t(480, 212, "Cùng một lần bấm: 5 khung hình đang giữ, nhưng chỉ 1 khung hình vừa bấm.", 13.5, INK, weight=600)
    return svg(760, 224, b, "Phím được giữ từ khung hình 3 tới 7: isPressed đúng ở cả 5 khung hình, wasPressedThisFrame chỉ đúng ở khung hình 3", m)


def fig_phuongthuc():
    m = "mk-u3pt"
    b = t(105, 30, "Nơi gọi", 14, MUT, weight=700) + rect(10, 44, 190, 54, BG, AC, sw=2) + t(105, 77, "bong.Bom(0.25f);", 14.5, INK, weight=700, mono=True)
    b += path("M204 71L262 71", AC, m, 2.4) + t(232, 60, "0.25", 13, AC, weight=700, mono=True)
    b += t(420, 30, "Nơi viết", 14, MUT, weight=700) + rect(268, 44, 304, 176, BG, INK, sw=1.6)
    b += rect(354, 54, 95, 26, "var(--accent-soft)", AC, rx=6)
    b += t(280, 72, "void&#160;Bom(float&#160;luong)", 14, INK, "start", 700, True)
    for i, s in enumerate(["co += luong;", "if (co >= coToiDa)", "   nổ", "else", "   vẽ lại to hơn"]):
        b += t(300, 104 + i * 24, s.replace(" ", "&#160;").replace(">", "&gt;"), 13.5, INK if i not in (2, 4) else TEAL, "start", 500 if i not in (2, 4) else 700, i not in (2, 4))
    b += path("M576 120L614 120", MUT, m, 2.2)
    c = Cam(690, 170, 30)
    b += t(690, 30, "Kết quả", 14, MUT, weight=700) + c.ball((-1.3, 2, 0), .5) + c.ball((1, 2, 0), .95) + path("M668 158L714 158", MUT, m, 2)
    b += t(690, 200, "to thêm 0.25", 13, INK, weight=600)
    return svg(760, 232, b, "Lời gọi bong.Bom(0.25f) đưa số 0.25 vào tham số luong; phương thức cộng vào cỡ bóng, quá cỡ thì nổ, chưa thì vẽ lại to hơn", m)


def fig_hangrao():
    m = "mk-u3hr"
    b = rect(10, 10, 740, 150, SKY, LINE) + f'<rect x="11" y="122" width="738" height="37" fill="{GROUND}"/>'
    for i in range(6):
        x = 80 + i * 112
        b += f'<rect x="{x - 11}" y="62" width="22" height="68" fill="#d9dde3" stroke="rgb(0 0 0/.35)"/>' + f'<circle cx="{x}" cy="40" r="15" fill="#1d2733"/>' + t(x, 45, f"{i}", 15, "#fff", weight=700, mono=True)
        b += t(x, 184, f"{-4 + i * 1.5:g}", 15, INK, weight=700, mono=True)
        if i < 5:
            b += path(f"M{x + 16} 96L{x + 96} 96", "#1d2733", m, 1.6)
    b += t(136, 88, "1,5 m", 12.5, "#1d2733", weight=700) + t(30, 45, "i =", 14, "#1d2733", weight=700, mono=True) + t(30, 184, "x =", 14, MUT, weight=700, mono=True)
    b += t(380, 212, "x = -4 + i * 1.5", 15, AC, weight=700, mono=True)
    return svg(760, 224, b, "Vòng for với i từ 0 tới 5 đặt sáu cây cột ở x bằng -4, -2.5, -1, 0.5, 2, 3.5", m)


def fig_noi():
    m = "mk-u3n"
    b = win(10, 10, 176, 150, "Hierarchy") + t(26, 62, "San", 13.5, INK, "start") + rect(20, 72, 154, 26, "var(--accent-soft)", AC, rx=5) + t(26, 90, "MayBom", 13.5, INK, "start", 700)
    b += rect(20, 104, 154, 26, BG, ORG, rx=5, sw=1.8) + t(26, 122, "Bong", 13.5, ORG, "start", 700)
    b += win(250, 10, 262, 150, "Inspector") + t(264, 60, "▾ May Bom (Script)", 13, INK, "start", 700)
    b += field(264, 74, 236, "Bong", "Bong", INK, True) + field(264, 104, 236, "Moi Lan Bom", "0.25", INK)
    b += path("M176 118C222 118 206 85 256 85", ORG, m, 2.4) + t(219, 142, "kéo thả", 13, ORG, weight=700)
    c = Cam(660, 150, 44)
    b += rect(560, 10, 190, 150, SKY, LINE) + f'<rect x="561" y="122" width="188" height="37" fill="{GROUND}"/>' + c.ball((0, 1.35, 0), .72)
    b += path("M504 84L604 84", AC, m, 2.4) + t(530, 74, "Bom", 12.5, AC, weight=700, mono=True)
    b += t(380, 188, "Kéo một lần trong Editor, sau đó biến bong luôn trỏ tới quả bóng này.", 13.5, INK, weight=600)
    return svg(760, 200, b, "Kéo vật Bong từ Hierarchy vào ô Bong của script May Bom, nhờ vậy MayBom gọi được phương thức Bom của quả bóng", m)


def _canh(cid, xong, mid):
    c = Cam(380, 252, 62, -14, 20)
    b = c.ground(4)
    if xong:
        for i in range(6):
            b += c.shadow(-4 + i * 1.5, 3.6, .25, .2) + c.cube((-4 + i * 1.5, .5, 3.6), (.3, 1, .3))
    b += c.shadow(-2.5, 0, .75, .6) + c.cube((-2.5, .5, 0), (1, 1, 1), 0, (92, 150, 235))
    r = 1.05 if xong else .5
    b += c.shadow(0, 0, r, r * .8) + c.ball((0, 1.5, 0), r)
    x, y = c.p((0, 1.5, 0))
    if xong:
        b += rect(24, 24, 214, 64, "rgb(20 22 27/.82)", "none", rx=8) + t(38, 50, "Bom lan 4", 14, "#e8eaed", "start", 500, True) + t(38, 74, "Bong to 2", 14, "#e8eaed", "start", 500, True)
        b += rect(566, 338, 170, 40, "#fff", "#1d2733", rx=8, sw=2) + t(651, 363, "phím cách", 15, "#1d2733", weight=700)
    return svg(760, 400, scene_view(cid, 0, 0, 760, 400, b), "Đang Play: hàng rào sáu cột đã dựng xong, quả bóng to gấp đôi sau bốn lần bơm" if xong else "Trước khi Play: mặt sân, máy bơm là khối xanh và quả bóng nhỏ, chưa có hàng rào", mid)


def fig_canh_dau():
    return _canh("cl-u3c1", False, "mk-u3c1")


def fig_canh_xong():
    return _canh("cl-u3c2", True, "mk-u3c2")


FIGS = dict(baphan=fig_baphan, doisong=fig_doisong, kieu=fig_kieu, phim=fig_phim, phuongthuc=fig_phuongthuc, hangrao=fig_hangrao, noi=fig_noi,
            canh_dau=fig_canh_dau, canh_xong=fig_canh_xong)
