#!/usr/bin/env python3
"""Hinh SVG cho buoi 7 (canh 3D truoc sau, Mesh Material Light, FOV, Near Far, ba loai den, forward, LateUpdate, parallax)."""
from hinh_unity import *
from figs_u06 import _anh

NAU, LA, TUONG, MAI, GO, NGUOI = (122, 82, 48), (92, 150, 76), (214, 190, 150), (168, 78, 58), (186, 132, 76), (92, 150, 235)
XAM = (200, 200, 200)


def _san(cam, mau=True):
    """San nho: nha, bon cay, thung go, nhan vat. mau=False: tat ca xam, khong bong."""
    vat = [("hop", (-4, 1.5, 5), (4, 3, 4), TUONG), ("hop", (-4, 3.25, 5), (4.6, .5, 4.6), MAI), ("hop", (-4, .9, 2.98), (.9, 1.8, .06), (110, 70, 44)),
           ("hop", (2.4, .5, 2), (1, 1, 1), GO), ("hop", (3.6, .5, 2.6), (1, 1, 1), GO), ("hop", (3, 1.4, 2.4), (.8, .8, .8), GO), ("hop", (0, 1, 1), (.7, 2, .7), NGUOI)]
    for x, z in ((5.5, 7), (1.5, 9), (7.5, 3), (-8.2, 1.5)):
        vat += [("hop", (x, 1, z), (.4, 2, .4), NAU), ("cau", (x, 2.8, z), 1.25, LA)]
    o = cam.dat(-900, 900, -10, 900, "rgb(120 160 92)" if mau else "rgb(176 176 176)")
    if mau:
        b = "".join(cam.bong(v[1], v[2]) if v[0] == "hop" else cam.bong(v[1], (v[2] * 1.7,) * 3) for v in vat)
        o += f'<g opacity=".3">{b}</g>'
    for v in sorted(vat, key=lambda v: -cam.sau(v[1])):
        c = v[3] if mau else XAM
        o += cam.hop(v[1], v[2], c, phang=not mau) if v[0] == "hop" else cam.cau(v[1], v[2], c, phang=not mau)
    return o


def _canh3d(cid, mid, fov, mau, mo_ta):
    cam = PCam((0, 4.2, -9), (0, 1.4, 4), fov, 760, 400)
    troi = f'<linearGradient id="{cid}g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5f9fe0"/><stop offset=".6" stop-color="#cfe4f5"/></linearGradient><rect width="760" height="400" fill="url(#{cid}g)"/>' if mau else '<rect width="760" height="400" fill="#8f9296"/>'
    return svg(760, 400, scene_view(cid, 0, 0, 760, 400, troi + _san(cam, mau)), mo_ta, mid)


def fig_canh_tho():
    return _canh3d("cl-u7a", "mk-u7a", 60, False, "Chưa cấu hình: nhà, cây, thùng, nhân vật đều xám, không có bóng đổ, nền trời xám")


def fig_canh_xong():
    return _canh3d("cl-u7b", "mk-u7b", 60, True, "Đã cấu hình: cỏ xanh, nhà mái đỏ, cây, thùng gỗ, nhân vật xanh, bóng đổ rõ và bầu trời xanh")


def fig_canh_fov30():
    return _canh3d("cl-u7c", "mk-u7c", 30, True, "FOV 30: chỉ thấy phần giữa sân, vật trông to và gần")


def fig_canh_fov80():
    return _canh3d("cl-u7d", "mk-u7d", 80, True, "FOV 80: thấy cả sân và nhiều trời, vật trông nhỏ và xa hơn")


def fig_baphan():
    m = "mk-u7bp"
    b = ""
    for i, (h, d, c) in enumerate((("Mesh", "hình dáng", AC), ("Material", "bề mặt", ORG), ("Light", "ánh sáng", TEAL))):
        x = 100 + i * 180
        b += rect(x - 70, 14, 140, 136, PLANE, LINE) + t(x, 176, h, 15.5, c, weight=700) + t(x, 196, d, 13, MUT)
        if i < 3:
            b += t(x + 90, 92, "+" if i < 2 else "=", 26, MUT, weight=700)
    k = Cam(100, 100, 52)
    P = lambda x, y, z: k.p((x, y, z))
    canh = [((x, y, z), (X, Y, Z)) for x in (-.5, .5) for y in (0, 1) for z in (-.5, .5) for X, Y, Z in ((.5, y, z), (x, 1, z), (x, y, .5)) if (x, y, z) != (X, Y, Z)]
    b += "".join(f'<path d="M{P(*p)[0]} {P(*p)[1]}L{P(*q)[0]} {P(*q)[1]}" stroke="{AC}" stroke-width="2"/>' for p, q in canh)
    b += f'<circle cx="280" cy="82" r="46" fill="#ba844c" stroke="rgb(0 0 0/.25)"/>' + "".join(f'<path d="M{280 - w} {82 + y}Q280 {76 + y} {280 + w} {82 + y}" stroke="rgb(70 40 15/.4)" stroke-width="2.4" fill="none"/>' for y, w in ((-24, 38), (-8, 45), (8, 45), (24, 38)))
    b += '<circle cx="460" cy="82" r="22" fill="#ffd45e" stroke="#c98d13" stroke-width="2"/>' + "".join(f'<path d="M{460 + 30 * cos(a):.1f} {82 + 30 * sin(a):.1f}L{460 + 42 * cos(a):.1f} {82 + 42 * sin(a):.1f}" stroke="#c98d13" stroke-width="3.5" stroke-linecap="round"/>' for a in (radians(45 * j) for j in range(8)))
    k2 = Cam(655, 100, 56)
    b += k2.shadow(.35, .1, .9, .55) + k2.cube((0, .5, 0), col=(222, 160, 96)) + t(655, 176, "Vật nhìn thấy được", 15.5, INK, weight=700)
    return svg(760, 208, b, "Mesh là hình dáng, cộng Material là bề mặt gỗ, cộng Light là ánh sáng, ra khối hộp gỗ nhìn thấy được", m)


def fig_clip():
    m = "mk-u7cl"
    cx, cy, a = 60, 130, radians(24)
    X = lambda d, s: (round(cx + d, 1), round(cy + s * d * sin(a) / cos(a), 1))
    n, f = 120, 520
    b = f'<clipPath id="cl-u7cl"><rect x="0" y="0" width="760" height="262"/></clipPath><g clip-path="url(#cl-u7cl)">'
    b += f'<path d="M{X(n, -1)[0]} {X(n, -1)[1]}L{X(f, -1)[0]} {X(f, -1)[1]}L{X(f, 1)[0]} {X(f, 1)[1]}L{X(n, 1)[0]} {X(n, 1)[1]}z" fill="var(--accent-soft)" stroke="{AC}" stroke-width="2"/>'
    b += f'<path d="M{X(n, -1)[0]} {X(n, -1)[1]}L{cx} {cy}L{X(n, 1)[0]} {X(n, 1)[1]}" stroke="{AC}" stroke-width="1.6" stroke-dasharray="5 4" fill="none"/></g>'
    b += f'<rect x="{cx - 34}" y="{cy - 14}" width="28" height="28" rx="4" fill="{INK}"/><path d="M{cx - 6} {cy - 8}L{cx + 4} {cy - 13}L{cx + 4} {cy + 13}L{cx - 6} {cy + 8}z" fill="{INK}"/>' + t(cx - 16, cy + 36, "Camera", 13, INK, weight=600)
    b += t(X(n, 1)[0], X(n, 1)[1] + 22, "Near", 14.5, AC, weight=700) + t(X(f, 1)[0] + 12, cy + 100, "Far", 14.5, AC, "start", 700)
    for x, y, on, s in ((cx + 62, cy, 0, "gần quá"), (cx + 230, cy - 34, 1, "được vẽ"), (cx + 400, cy + 50, 1, "được vẽ"), (cx + 610, cy - 6, 0, "xa quá")):
        b += rect(x - 14, y - 14, 28, 28, "#ba844c" if on else "none", "rgb(0 0 0/.3)" if on else RED, rx=4, sw=1.8, extra="" if on else 'stroke-dasharray="4 3"')
        b += t(x, y - (50 if s == "gần quá" else 22), s, 13, "var(--ok)" if on else RED, weight=700)
    return svg(760, 262, b, "Vùng nhìn hình nón cụt giữa Near và Far: vật ở trong được vẽ, vật gần hơn Near hoặc xa hơn Far không được vẽ", m)


def fig_den():
    b = ""
    for i, (n, d) in enumerate((("Directional", "mặt trời, sáng khắp màn"), ("Point", "bóng đèn, ngọn lửa"), ("Spot", "đèn pin, đèn đường"))):
        x = 10 + i * 252
        v = f'<rect x="{x}" y="10" width="236" height="150" fill="#1d2536"/>'
        cx = x + 118
        if i == 0:
            v += f'<rect x="{x}" y="10" width="236" height="150" fill="#ffd98a" opacity=".5"/>' + "".join(f'<path d="M{x + 14 + j * 40} 18l34 52" stroke="#ffe9b8" stroke-width="3" stroke-linecap="round"/>' for j in range(5))
        elif i == 1:
            v += f'<radialGradient id="u7den1"><stop offset="0" stop-color="#ffd98a" stop-opacity=".95"/><stop offset="1" stop-color="#ffd98a" stop-opacity="0"/></radialGradient><circle cx="{cx}" cy="76" r="80" fill="url(#u7den1)"/><circle cx="{cx}" cy="76" r="7" fill="#fff6dd"/>'
        else:
            v += f'<linearGradient id="u7den2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd98a" stop-opacity=".95"/><stop offset="1" stop-color="#ffd98a" stop-opacity=".25"/></linearGradient><path d="M{cx - 5} 26L{cx + 5} 26L{cx + 62} 132L{cx - 62} 132z" fill="url(#u7den2)"/><rect x="{cx - 10}" y="16" width="20" height="11" rx="3" fill="#8b93a5"/>'
        v += f'<rect x="{x}" y="132" width="236" height="28" fill="rgb(255 255 255/.12)"/>' + "".join(f'<rect x="{cx + dx - 11}" y="110" width="22" height="22" fill="{c}"/>' for dx, c in ((-72, ("#e0b27c", "#6b5a48", "#3a3f4d")[i]), (0, ("#e0b27c", "#f0c58d", "#f0c58d")[i]), (72, ("#e0b27c", "#6b5a48", "#3a3f4d")[i])))
        b += scene_view(f"cl-u7dn{i}", x, 10, 236, 150, v) + t(cx, 184, n, 15, INK, weight=700) + t(cx, 204, d, 13, MUT)
    return svg(760, 214, b, "Directional chiếu song song khắp màn, Point sáng quanh một điểm rồi mờ dần, Spot chiếu một hình nón từ trên xuống", "mk-u7dn")


def fig_huong():
    m = "mk-u7hg"
    b = heads(m) + f'<defs><marker id="{m}F" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0L10 5L0 10z" fill="{ORG}"/></marker></defs>'
    for x0, xoay, s in ((190, 0, "Chưa xoay"), (570, 90, "Rotation Y = 90")):
        k = Cam(x0, 128, 46, yaw=-24, pitch=42)
        b += k.ground(2, grid=True) + k.shadow(0, 0, .5, .5) + k.cube((0, .55, 0), (.6, 1.1, .6), ry=xoay, col=(92, 150, 235))
        mx, mz = (0, .42) if not xoay else (.42, 0)
        b += k.cube((mx, .8, mz), (.24, .18, .24), ry=xoay, col=(240, 200, 90))
        z = lambda p: k.p(p)
        (a1, a2), (b1, b2) = z((-1.2, .02, -1)), z((-1.2, .02, 1))
        b += f'<path d="M{a1} {a2}L{b1} {b2}" stroke="{Z_COL}" stroke-width="4" marker-end="url(#{m}Z)"/>'
        d = (0, 1) if not xoay else (1, 0)
        (a1, a2), (b1, b2) = z((d[0] * .7, .55, d[1] * .7)), z((d[0] * 2, .55, d[1] * 2))
        b += f'<path d="M{a1} {a2}L{b1} {b2}" stroke="{ORG}" stroke-width="4" marker-end="url(#{m}F)"/>' + t(x0, 252, s, 14.5, INK, weight=700)
    b += f'<path d="M214 280L244 280" stroke="{Z_COL}" stroke-width="4"/>' + t(252, 285, "Vector3.forward", 13.5, INK, "start", 600, True) + f'<path d="M420 280L450 280" stroke="{ORG}" stroke-width="4"/>' + t(458, 285, "transform.forward", 13.5, INK, "start", 600, True)
    return svg(760, 296, b, "Khi chưa xoay, Vector3.forward và transform.forward cùng hướng; khi xoay 90 độ quanh Y, transform.forward chỉ sang phải còn Vector3.forward giữ nguyên", m)


def fig_late():
    m = "mk-u7lt"
    b = f'<rect x="10" y="30" width="556" height="112" rx="12" fill="none" stroke="{LINE}" stroke-width="2"/>' + t(24, 22, "Một khung hình", 13.5, MUT, "start", 600)
    for i, (h, d, c) in enumerate((("Update", "nhân vật, zombie, đạn dời chỗ", ORG), ("LateUpdate", "camera, phông nền bám theo", AC), ("Vẽ lên màn hình", "mọi thứ đã đúng chỗ", TEAL))):
        x = 26 + i * 184
        b += rect(x, 50, 158, 72, BG, c, sw=2) + t(x + 79, 78, h, 14.5, c, weight=700) + "".join(t(x + 79, 98 + k * 15, s, 12, INK) for k, s in enumerate(_chia(d)))
        if i < 2:
            b += path(f"M{x + 160} 86L{x + 182} 86", MUT, m, 2.2)
    b += path("M568 86L606 86", MUT, m, 2.2) + rect(612, 50, 138, 72, PLANE, LINE) + t(681, 82, "Khung hình", 13.5, MUT, weight=600) + t(681, 100, "kế tiếp", 13.5, MUT, weight=600)
    return svg(760, 152, b, "Trong một khung hình: Update dời nhân vật, rồi LateUpdate dời camera, rồi mới vẽ lên màn hình, sau đó sang khung kế tiếp", m)


def _chia(s, n=20):
    """Ngat chu thanh hai dong."""
    a, b = "", ""
    for w in s.split():
        if not b and len(a) + len(w) < n:
            a += (" " if a else "") + w
        else:
            b += (" " if b else "") + w
    return [x for x in (a, b) if x]


def fig_parallax():
    m = "mk-u7px"
    b = t(150, 20, "Lớp", 13, MUT, "end", 600) + t(455, 20, "Quãng dời trong màn chơi", 13, MUT, weight=600) + t(750, 20, "Người chơi thấy", 13, MUT, "end", 600)
    b += path("M640 30L640 190", LINE, None, 1.4, True)
    for i, (n, h, c) in enumerate((("Trời", 1, "#6fa4b8"), ("Phố xa", .8, "#8a9db0"), ("Phố gần", .5, "#4f6c80"), ("Căn nhà", 0, "#a5683f"))):
        y = 34 + i * 40
        b += rect(18, y + 4, 22, 22, c, "none", rx=4) + t(150, y + 20, n, 14, INK, "end", 700) + t(166, y + 20, f"heSo {h:g}", 12.5, MUT, "start", 500, True)
        w = 340 * h
        b += (path(f"M638 {y + 15}L{640 - w:.0f} {y + 15}", c, m, 3) if h else f'<circle cx="640" cy="{y + 15}" r="5" fill="{c}"/>') + t(640 - w - 12, y + 20, f"{10 * h:g}", 14, INK, "end", 700, True)
        b += t(750, y + 20, "đứng yên" if h == 1 else f"trôi {10 - 10 * h:g} unit", 13, INK, "end", 600)
    return svg(760, 200, b, "Camera đi 10 unit: trời dời 10 nên trông đứng yên, phố xa dời 8 nên trôi 2, phố gần dời 5 nên trôi 5, căn nhà đứng yên nên trôi đủ 10", m)


def fig_canh_ngay():
    return _anh("u07-ngay", "Town_01 lúc 12 AP: trời sáng, màu sắc đầy đủ", "mk-u7n1")


def fig_canh_dem():
    return _anh("u07-dem", "Town_01 lúc 0 AP: cả phố ngả xanh đậm và tối, hai cột đèn đường chiếu vàng", "mk-u7n2")


FIGS = dict(canh_tho=fig_canh_tho, canh_xong=fig_canh_xong, baphan=fig_baphan, canh_fov30=fig_canh_fov30, canh_fov80=fig_canh_fov80, clip=fig_clip,
            den=fig_den, huong=fig_huong, late=fig_late, parallax=fig_parallax, canh_ngay=fig_canh_ngay, canh_dem=fig_canh_dem)
