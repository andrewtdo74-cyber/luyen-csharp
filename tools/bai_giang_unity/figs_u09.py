#!/usr/bin/env python3
"""Hinh SVG cho buoi 9 (den giao thong, vong doi script, Awake va Start, moc thoi gian, coroutine, nap dan)."""
from hinh_unity import *


def _duong(cid, do, mid):
    b = '<rect width="760" height="400" fill="#a9c7e8"/>' + "".join(f'<rect x="{x}" y="{270 - h}" width="{w}" height="{h}" fill="{c}"/>' for x, w, h, c in ((20, 110, 150, "#8fa6bd"), (150, 90, 110, "#9db2c6"), (270, 130, 180, "#8fa6bd"), (620, 120, 130, "#9db2c6")))
    b += '<rect y="262" width="760" height="22" fill="#8d9099"/><rect y="284" width="760" height="116" fill="#4a4d55"/>' + "".join(f'<rect x="{x}" y="338" width="52" height="7" fill="#e6c34a"/>' for x in range(10, 760, 96))
    b += '<rect x="532" y="286" width="12" height="112" fill="#f2f2f2"/><rect x="545" y="170" width="12" height="100" fill="#3a3d45"/><rect x="522" y="44" width="58" height="140" rx="12" fill="#22252c"/>'
    for y, c, on in ((70, "#ef4a3c", do), (114, "#f3c033", False), (158, "#4fc25e", not do)):
        b += (f'<circle cx="551" cy="{y}" r="30" fill="{c}" opacity=".3"/>' if on else "") + f'<circle cx="551" cy="{y}" r="17" fill="{c if on else "#3a3e48"}"/>'
    x = 388 if do else 612
    b += f'<g transform="translate({x} 296)"><path d="M0 26Q4 10 24 8L38 8L54 -12L96 -12L112 8Q134 10 136 26L136 40L0 40z" fill="#c9473c" stroke="#7a221a" stroke-width="2"/><path d="M46 8L58 -6L72 -6L72 8zM78 8L78 -6L92 -6L103 8z" fill="#cfe4f5"/>' + "".join(f'<circle cx="{c}" cy="40" r="13" fill="#22252c"/><circle cx="{c}" cy="40" r="5" fill="#9aa0a8"/>' for c in (30, 106)) + "</g>"
    if not do:
        b += "".join(f'<path d="M{590 - i * 6} {310 + i * 13}H{540 - i * 14}" stroke="#fff" stroke-width="3" opacity=".7" stroke-linecap="round"/>' for i in range(3))
    return svg(760, 400, scene_view(cid, 0, 0, 760, 400, b), "Đèn đỏ: xe đứng yên trước vạch trắng" if do else "Đèn xanh: xe chạy qua vạch trắng", mid)


def fig_canh_xanh():
    return _duong("cl-u9a", False, "mk-u9a")


def fig_canh_do():
    return _duong("cl-u9b", True, "mk-u9b")


def fig_vongdoi():
    m = "mk-u9vd"
    b = ""

    def o(x, y, n, d, c, w=132):
        return rect(x, y, w, 46, BG, c, sw=1.9) + t(x + w / 2, y + 20, n, 14, c, weight=700, mono=True) + t(x + w / 2, y + 37, d, 11.5, MUT)
    for i, (n, d) in enumerate((("Awake", "một lần"), ("OnEnable", "mỗi lần bật"), ("Start", "một lần"))):
        b += o(20, 40 + i * 66, n, d, TEAL) + (path(f"M86 {88 + i * 66}L86 {104 + i * 66}", MUT, m, 2) if i < 2 else "")
    b += t(86, 24, "Sinh ra", 14, TEAL, weight=700) + t(380, 24, "Lặp lại mỗi khung hình", 14, AC, weight=700) + t(672, 24, "Kết thúc", 14, RED, weight=700)
    b += f'<rect x="218" y="38" width="324" height="184" rx="14" fill="var(--accent-soft)" stroke="{AC}" stroke-width="1.6" stroke-dasharray="6 5"/>'
    b += o(234, 58, "Update", "đọc phím, đi lại", AC, 138) + o(388, 58, "coroutine", "chạy tiếp sau chờ", AC, 138) + o(388, 154, "LateUpdate", "camera bám theo", AC, 138) + rect(234, 154, 138, 46, PLANE, LINE) + t(303, 182, "vẽ màn hình", 13, MUT, weight=600)
    b += path("M374 81L384 81", MUT, m, 2) + path("M457 106L457 150", MUT, m, 2) + path("M386 177L376 177", MUT, m, 2) + path("M303 152L303 108", MUT, m, 2)
    b += path("M154 195L186 195L186 81L228 81", MUT, m, 2) + path("M544 130L572 130L572 85L600 85", MUT, m, 2)
    b += o(606, 62, "OnDisable", "mỗi lần tắt", RED) + path("M672 110L672 150", MUT, m, 2) + o(606, 154, "OnDestroy", "một lần", RED)
    return svg(760, 236, b, "Vòng đời: Awake, OnEnable, Start; rồi mỗi khung hình Update, coroutine, LateUpdate, vẽ màn hình; cuối cùng OnDisable và OnDestroy", m)


def fig_awake():
    m = "mk-u9aw"
    b = ""
    for i, (n, c) in enumerate((("Player", "#5c96eb"), ("Walker", "#c9473c"), ("GameManager", "#8a93a3"))):
        y = 44 + i * 44
        b += rect(12, y, 128, 34, PLANE, LINE, rx=8) + f'<rect x="22" y="{y + 11}" width="12" height="12" rx="2" fill="{c}"/>' + t(42, y + 22, n, 13.5, INK, "start", 700)
        for x, s, k in ((166 + (1, 0, 2)[i] * 62, "Awake", TEAL), (398 + (0, 1, 2)[i] * 62, "Start", ORG)):
            b += rect(x, y, 58, 34, BG, k, rx=8, sw=1.8) + t(x + 29, y + 22, s, 13, k, weight=700)
        b += rect(620, y, 128, 34, BG, AC, rx=8, sw=1.8) + t(684, y + 22, "Update...", 13, AC, weight=700)
    b += f'<path d="M378 34V180M602 34V180" stroke="{INK}" stroke-width="2" stroke-dasharray="6 5"/>'
    b += t(258, 26, "mọi Awake, không rõ ai trước", 13, TEAL, weight=700) + t(490, 26, "rồi mới tới Start", 13, ORG, weight=700) + t(684, 26, "mỗi khung hình", 13, AC, weight=700)
    b += path("M166 194L744 194", MUT, m, 1.8) + t(166, 214, "thời gian", 12.5, MUT, "start")
    return svg(760, 222, b, "Ba vật Player, Walker, GameManager: tất cả chạy Awake xong rồi mới bắt đầu chạy Start, sau đó tới Update", m)


def fig_moc():
    m = "mk-u9mc"
    x0, k = 60, 640
    X = lambda s: round(x0 + s * k, 1)
    b = path(f"M{x0 - 20} 110L{X(1.05)} 110", MUT, m, 1.8) + t(X(1.05), 180, "Time.time", 13, MUT, "end", 500, True)
    ke = 0
    for s in (.05, .16, .27, .42, .52, .66, .8):
        ok = s >= ke
        if ok:
            rong = min(k / 3, X(1.02) - X(s))
            b += f'<rect x="{X(s)}" y="96" width="{rong:.1f}" height="28" fill="var(--accent-soft)" stroke="{AC}" stroke-width="1.4" stroke-dasharray="5 4"/>'
            b += t(X(s) + rong / 2, 150, "chờ 1/3 giây", 12.5, AC, weight=600)
            ke = s + 1 / 3
        b += path(f"M{X(s)} 54L{X(s)} 92", "var(--ok)" if ok else RED, m, 2.6) + t(X(s), 44, "bắn" if ok else "bỏ qua", 13, "var(--ok)" if ok else RED, weight=700)
    b += t(x0 - 20, 20, "mỗi mũi tên là một lần bấm chuột", 13, MUT, "start") + t(X(.05) + k / 3, 180, "lanKe", 13.5, INK, weight=700, mono=True) + path(f"M{X(.05) + k / 3:.1f} 166L{X(.05) + k / 3:.1f} 128", INK, m, 1.8)
    return svg(760, 192, b, "Bấm chuột bảy lần trong một giây: chỉ ba lần bấm đầu tiên sau mỗi quãng chờ một phần ba giây là bắn được", m)


def fig_coroutine():
    m = "mk-u9co"
    b = editor(10, 10, 386, 214, "DenGiaoThong.cs")
    rows = (("Bat(bongXanh);", 0), ("yield return new WaitForSeconds(3f);", 1), ("Bat(bongVang);", 0), ("yield return new WaitForSeconds(1f);", 1), ("Bat(bongDo);", 0), ("yield return new WaitForSeconds(3f);", 1))
    for i, (s, y) in enumerate(rows):
        Y = 68 + i * 26
        if y:
            b += f'<rect x="20" y="{Y - 17}" width="366" height="23" rx="5" fill="var(--accent-soft)"/>'
        b += t(32, Y, s.replace(" ", "&#160;"), 13.5, AC if y else INK, "start", 700 if y else 500, True)
    x0, k = 440, 38
    b += t(x0, 34, "Thời gian trôi", 13.5, MUT, "start", 600)
    for a, d, c, y, n in ((0, 3, "#4fc25e", 68, "xanh"), (3, 1, "#e6b030", 120, "vàng"), (4, 3, "#ef4a3c", 172, "đỏ")):
        b += rect(x0 + a * k, y - 14, d * k, 26, c, "none", rx=6) + t(x0 + a * k + d * k / 2, y + 4, n if d > 1 else "", 13, "#1d2733", weight=700)
        if d == 1:
            b += t(x0 + (a + d) * k + 8, y + 4, n, 13, INK, "start", 700)
    b += path(f"M{x0} 200L{x0 + 7.6 * k} 200", MUT, m, 1.8) + "".join(t(x0 + s * k, 218, s, 12.5, INK if s in (0, 3, 4, 7) else MUT, weight=700 if s in (0, 3, 4, 7) else 400, mono=True) for s in range(8))
    b += "".join(f'<path d="M{x0 + s * k} {y}V200" stroke="{LINE}" stroke-width="1.5" stroke-dasharray="4 4"/>' for s, y in ((3, 82), (4, 134), (7, 186)))
    return svg(760, 234, b, "Coroutine bật đèn xanh rồi chờ 3 giây, bật vàng chờ 1 giây, bật đỏ chờ 3 giây; trong lúc chờ game vẫn chạy", m)


def fig_nap():
    m = "mk-u9np"
    b = ""

    def bang(x, n, d, h):
        o = t(x + 100, 24, h, 14, INK, weight=700)
        for i in range(12):
            a, c = x + 14 + i % 6 * 30, 38 + i // 6 * 42
            o += f'<path d="M{a} {c + 34}V{c + 10}Q{a + 7} {c - 4} {a + 14} {c + 10}V{c + 34}z" fill="{"#d9a441" if i < n else "none"}" stroke="{"#7a5410" if i < n else LINE}" stroke-width="1.6"/>'
        return o + t(x + 100, 146, f"{n} trong băng, {d} dự trữ", 13.5, INK, weight=600)
    b += bang(20, 4, 24, "Lúc bấm R") + bang(540, 12, 16, "Nạp xong")
    b += rect(286, 60, 188, 48, "var(--accent-soft)", AC, sw=2) + t(380, 81, "dangNap = true", 13.5, AC, weight=700, mono=True) + t(380, 99, "không bắn được", 12.5, INK) + path("M226 84L282 84", MUT, m, 2.2) + path("M476 84L532 84", MUT, m, 2.2) + t(380, 46, "chờ 1.2 giây", 14, AC, weight=700) + t(380, 132, "băng trống 8 chỗ, lấy 8 viên", 12.5, MUT)
    return svg(760, 160, b, "Bấm R khi băng còn 4 viên và dự trữ 24: chờ 1.2 giây, trong lúc đó không bắn được, xong thì băng đủ 12 và dự trữ còn 16", m)


FIGS = dict(canh_xanh=fig_canh_xanh, canh_do=fig_canh_do, vongdoi=fig_vongdoi, awake=fig_awake, moc=fig_moc, coroutine=fig_coroutine, nap=fig_nap)
