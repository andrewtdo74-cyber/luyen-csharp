#!/usr/bin/env python3
"""Hinh SVG cho buoi 2 (GameObject, Component, Transform, Start/Update, Inspector, deltaTime)."""
from hinh_unity import *


def fig_component():
    m = "mk-u2com"
    b = t(150, 22, "GameObject: HopXoay", 15, INK, weight=700)
    c = Cam(150, 160, 78)
    b += rect(20, 36, 260, 214, PLANE, LINE) + c.shadow(.1, .1, .75, .6) + c.cube(ry=18, col=(120, 170, 235))
    comps = [("Transform", "nằm ở đâu, xoay thế nào, to bao nhiêu", AC, "vật nào cũng có"), ("Mesh Filter + Mesh Renderer", "hình khối và màu sắc để nhìn thấy", TEAL, "bỏ đi thì vật tàng hình"),
             ("Box Collider", "vùng va chạm hình hộp", TEAL, "bỏ đi thì vật khác đi xuyên qua"), ("Xoay Vat (Script)", "code của bạn", ORG, "bỏ đi thì hộp đứng yên")]
    b += t(545, 22, "Các component gắn trên nó", 15, INK, weight=700)
    for i, (n, d, col, x) in enumerate(comps):
        y = 36 + i * 55
        b += rect(350, y, 400, 48, BG, col, rx=8, sw=1.8) + f'<rect x="350" y="{y}" width="7" height="48" rx="3" fill="{col}"/>'
        b += t(368, y + 20, n, 14, INK, "start", 700) + t(368, y + 38, d + "; " + x, 12, MUT, "start")
        b += path(f"M346 {y + 24}L312 {y + 24}", LINE, None, 2)
    b += path("M312 60L312 225M312 143L286 143", LINE, m, 2)
    return svg(760, 262, b, "GameObject HopXoay mang bốn component: Transform, Mesh Filter và Mesh Renderer, Box Collider, và script Xoay Vat", m)


def fig_parent():
    m = "mk-u2par"
    b = win(10, 10, 210, 180, "Hierarchy")
    for i, (d, n, c) in enumerate([(0, "▾ Xe", ORG), (1, "ThanXe", INK), (1, "BanhTruoc", INK), (1, "BanhSau", INK)]):
        b += t(26 + d * 26, 62 + i * 28, n, 14, c, "start", 700 if not d else 500)
    b += t(26, 178, "thụt vào = là con của Xe", 12, MUT, "start")

    def xe(x0, op=1):
        c = Cam(x0, 128, 30, -20, 20)
        s = c.shadow(0, 0, 1.6, .9) + c.ball((-.8, .3, -.6), .32, "#3b3f46") + c.ball((.8, .3, -.6), .32, "#3b3f46")
        return f'<g opacity="{op}">' + c.cube((0, .85, 0), (2.5, .7, 1.1), 0, (232, 128, 58)) + s.replace('fill="rgb(0 0 0/.22)"', 'fill="none"') + c.cube((-.15, 1.45, 0), (1.3, .55, .95), 0, (240, 215, 195)) + "</g>"
    b += rect(250, 10, 500, 180, SKY, LINE) + f'<rect x="251" y="140" width="498" height="49" fill="{GROUND}"/>'
    b += xe(350, .4) + xe(610) + arrow(420, 104, 530, 104, m, "#1d2733")
    b += t(476, 92, "kéo Xe", 13, "#1d2733", weight=700) + t(500, 178, "Di chuyển vật cha, mọi vật con đi theo", 13.5, "#10201a", weight=700)
    return svg(760, 200, b, "Hierarchy có Xe là vật cha, ThanXe và hai bánh là vật con; di chuyển Xe thì các vật con đi theo", m)


def fig_axes():
    m = "mk-u2ax"
    c = Cam(230, 200, 46)
    b = heads(m) + scene_view("cl-u2ax", 10, 10, 440, 270, c.ground(3))
    b += c.axis((0, 0, 0), (2.6, 0, 0), X_COL, "X", m) + c.axis((0, 0, 0), (0, 2.6, 0), Y_COL, "Y", m) + c.axis((0, 0, 0), (0, 0, 2.6), Z_COL, "Z", m)
    x, y = c.p((0, 0, 0))
    b += f'<circle cx="{x}" cy="{y}" r="5" fill="#111"/>' + t(x - 8, y + 21, "(0, 0, 0)", 13, "#111", "end", 700, True)
    for i, (n, col, a, d) in enumerate([("X", X_COL, "trái / phải", "tăng X: sang phải"), ("Y", Y_COL, "lên / xuống", "tăng Y: lên cao"), ("Z", Z_COL, "gần / xa", "tăng Z: đi vào trong màn hình")]):
        yy = 52 + i * 62
        b += f'<circle cx="486" cy="{yy}" r="17" fill="{col}"/>' + t(486, yy + 6, n, 17, "#fff", weight=700) + t(514, yy - 2, a, 15, INK, "start", 700) + t(514, yy + 17, d, 13, MUT, "start")
    b += t(470, 244, "Một đơn vị = 1 mét.", 13.5, INK, "start", 600) + t(470, 264, "Khối Cube mới tạo có cạnh dài 1.", 13, MUT, "start")
    return svg(760, 290, b, "Ba trục trong Unity: X đỏ sang phải, Y xanh lá lên trên, Z xanh dương đi vào trong", m)


def _tf(cid, pos, ry, size, vals, hl, mid):
    c = Cam(240, 240, 52)
    b = scene_view(cid, 0, 0, 480, 340, c.ground(3) + c.shadow(pos[0], pos[2], .8, .7) + c.cube(pos, size, ry, (120, 170, 235)))
    b += f'<rect x="480" y="0" width="280" height="340" fill="{PLANE}"/>' + win(492, 60, 256, 168, "Inspector")
    b += t(504, 106, "▾ Transform", 13, INK, "start", 700)
    for i, (n, v, h) in enumerate(zip(("Position", "Rotation", "Scale"), vals, hl)):
        b += xyz(504, 120 + i * 32, 236, n, v, h)
    return svg(760, 340, b, "Khối hộp trong Scene và số Transform tương ứng: " + ", ".join(" ".join(v) for v in vals), mid)


def fig_tf_truoc():
    return _tf("cl-u2t1", (0, .5, 0), 0, (1, 1, 1), [("0", "0.5", "0"), ("0", "0", "0"), ("1", "1", "1")], [(), (), ()], "mk-u2t1")


def fig_tf_sau():
    return _tf("cl-u2t2", (1.5, 1, 0), 45, (1, 2, 1), [("1.5", "1", "0"), ("0", "45", "0"), ("1", "2", "1")], [(0, 1), (1,), (1,)], "mk-u2t2")


def fig_frames():
    m = "mk-u2fr"
    b = path("M30 118L744 118", MUT, m, 2.5) + t(738, 142, "thời gian", 12.5, MUT, "end")
    b += rect(30, 40, 112, 50, BG, ORG, sw=2) + t(86, 62, "Start()", 15, ORG, weight=700, mono=True) + t(86, 80, "một lần", 12, MUT) + path("M86 92L86 114", ORG, m)
    for i in range(6):
        x = 170 + i * 92
        b += rect(x, 40, 80, 50, BG, AC, sw=2) + t(x + 40, 62, "Update()", 13, AC, weight=700, mono=True) + t(x + 40, 80, f"hình {i + 1}", 12, MUT) + path(f"M{x + 40} 92L{x + 40} 114", AC, m)
    b += t(86, 142, "bấm Play", 12.5, INK, weight=700) + t(396, 22, "Mỗi hình vẽ ra (khung hình), Unity gọi Update một lần", 14, INK, weight=700)
    b += path("M262 152L262 160L354 160L354 152", MUT, None, 1.6) + t(308, 178, "Time.deltaTime: số giây giữa hai hình", 13, INK, weight=600)
    return svg(760, 190, b, "Khi bấm Play, Start được gọi một lần, sau đó Update được gọi ở mỗi khung hình; Time.deltaTime là số giây giữa hai khung hình", m)


def fig_inspector():
    m = "mk-u2ins"
    b = editor(10, 14, 370, 186, "XoayVat.cs")
    rows = [("public class XoayVat : MonoBehaviour", 0), ("{", 0), ("public float tocDoXoay = 90f;", 1), ("private int soVong = 0;", 1), ("}", 0)]
    b += rect(38, 100, 300, 26, "var(--accent-soft)", AC, rx=5)
    for i, (s, d) in enumerate(rows):
        b += t(26 + d * 24, 66 + i * 26 + (0), s.replace(" ", "&#160;"), 13.5, INK if i != 3 else MUT, "start", 600 if i == 2 else 500, True)
    b += win(480, 14, 270, 186, "Inspector") + t(494, 64, "▾ Xoay Vat (Script)", 13, INK, "start", 700)
    b += field(494, 78, 244, "Script", "XoayVat", MUT) + field(494, 106, 244, "Toc Do Xoay", "90", INK, True)
    b += t(494, 156, "soVong không hiện vì là private", 12.5, MUT, "start") + arrow(342, 113, 488, 113, m, AC)
    b += t(415, 102, "public", 13, AC, weight=700, mono=True)
    return svg(760, 212, b, "Biến public tocDoXoay trong code hiện thành ô Toc Do Xoay trong Inspector; biến private soVong không hiện", m)


def fig_delta():
    m = "mk-u2dt"
    b = t(240, 20, "Máy yếu: 30 hình mỗi giây", 14, INK, weight=700) + t(590, 20, "Máy mạnh: 60 hình mỗi giây", 14, INK, weight=700)
    rows = [("Không nhân", "Rotate(0, 1, 0)", "30 hình × 1°", "30°", "60 hình × 1°", "60°", RED, "Mỗi máy một tốc độ"), ("Có nhân", "90 × deltaTime", "30 hình × 3°", "90°", "60 hình × 1,5°", "90°", "var(--ok)", "Máy nào cũng như nhau")]
    for i, (a, code, s1, r1, s2, r2, col, kl) in enumerate(rows):
        y = 34 + i * 112
        b += t(10, y + 40, a, 14, col, "start", 700) + t(10, y + 60, code, 11, MUT, "start", 500, True)
        for x, s, r in ((130, s1, r1), (480, s2, r2)):
            b += rect(x, y, 220, 80, BG, col, sw=1.8) + t(x + 14, y + 34, s, 14, INK, "start", 500) + t(x + 14, y + 58, "sau 1 giây", 12.5, MUT, "start") + t(x + 204, y + 52, r, 30, col, "end", 700)
        b += t(415, y + 46, "≠" if i == 0 else "=", 30, col, weight=700) + t(415, y + 98, kl, 13.5, col, weight=700)
    return svg(760, 250, b, "Không nhân deltaTime: sau một giây máy 30 hình xoay 30 độ, máy 60 hình xoay 60 độ. Có nhân deltaTime: cả hai đều xoay 90 độ", m)


def _canh(cid, xong, mid):
    c = Cam(380, 250, 66, -28, 26)
    b = c.ground(3, GROUND if not xong else "#6f8f66")
    if xong:
        b += c.shadow(-1.5, 1, .8, .6) + c.cube((-1.5, 1, 1), (1, 1, 1), 32, (92, 150, 235)) + c.shadow(1.2, -1, .55, .45) + c.ball((1.2, .5, -1), .5)
        (x1, y1), (x2, y2) = c.p((-1, .5, -1)), c.p((2.8, .5, -1))
        b += f'<path d="M{x1 + 40} {y1 + 48}L{x2} {y2 + 48}" stroke="#fff" stroke-width="3" stroke-dasharray="8 6" marker-end="url(#{mid})" marker-start="url(#{mid})"/>'
        hx, hy = c.p((-1.5, 1.9, 1))
        b += f'<path d="M{hx - 40} {hy}A42 14 0 1 1 {hx + 30} {hy + 8}" stroke="#fff" stroke-width="3" fill="none" marker-end="url(#{mid})"/>'
    return svg(760, 400, scene_view(cid, 0, 0, 760, 400, b), "Màn chơi sau khi làm xong: khối hộp xanh xoay tròn, quả bóng cam chạy qua lại" if xong else "Màn chơi lúc đầu: chỉ có mặt sân", mid).replace(f'fill="{MUT}"/></marker>', 'fill="#fff"/></marker>')


def fig_canh_dau():
    return _canh("cl-u2c1", False, "mk-u2c1")


def fig_canh_xong():
    return _canh("cl-u2c2", True, "mk-u2c2")


FIGS = dict(component=fig_component, parent=fig_parent, axes=fig_axes, tf_truoc=fig_tf_truoc, tf_sau=fig_tf_sau, frames=fig_frames,
            inspector=fig_inspector, delta=fig_delta, canh_dau=fig_canh_dau, canh_xong=fig_canh_xong)
