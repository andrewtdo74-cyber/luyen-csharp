"""Hinh cho bai t4b (TryParse va dinh dang so)."""
from hinh_chung import *


def fig_try():
    m = "mk-t4b1"
    b = t(380, 22, 'Người dùng gõ "abc" thay vì một con số', 14, INK, weight=700)
    b += rect(10, 36, 360, 170, PLANE, RED, sw=1.6)
    b += t(190, 62, "int.Parse(\"abc\")", 15, RED, weight=700, mono=True)
    b += f'<rect x="30" y="76" width="320" height="64" rx="8" fill="{CON_BG}"/>'
    b += con_text(42, 100, "Unhandled exception.", 13, "#ff8a80")
    b += con_text(42, 122, "FormatException: ...", 13, "#ff8a80")
    b += t(190, 168, "chương trình DỪNG (crash)", 13.5, RED, weight=700)
    b += t(190, 190, "các dòng phía sau không chạy nữa", 12, MUT)
    b += rect(390, 36, 360, 170, PLANE, TEAL, sw=1.6)
    b += t(570, 62, "int.TryParse(\"abc\", out int so)", 13.5, TEAL, weight=700, mono=True)
    b += box(500, 112, "ok", "false", RED, w=90, h=48, vsize=16)
    b += box(640, 112, "so", "0", MUT, w=90, h=48, vsize=18)
    b += t(570, 168, "không crash, chỉ báo \"không được\"", 13.5, TEAL, weight=700)
    b += t(570, 190, "chương trình chạy tiếp bình thường", 12, MUT)
    return svg(760, 216, b, "Parse gặp chữ abc thì chương trình dừng vì lỗi; TryParse thì trả về false và số 0, chương trình chạy tiếp", m)


def fig_fmt():
    m = "mk-t4b2"
    rows = [("{p:F2}", "1234567.89", "F2: giữ 2 chữ số sau dấu chấm"),
            ("{p:N0}", "1,234,568", "N0: có dấu phân cách hàng nghìn, 0 chữ số lẻ"),
            ("{0.256:P1}", "25.6%", "P1: phần trăm, 1 chữ số lẻ"),
            ("[{42,5}]", "[   42]", ",5: chiếm 5 ô, căn phải"),
            ("[{42,-5}]", "[42   ]", ",-5: chiếm 5 ô, căn trái")]
    b = t(20, 22, "double p = 1234567.891;", 14, INK, "start", 700, True)
    for i, (e, r, note) in enumerate(rows):
        y = 36 + i * 42
        b += rect(10, y, 740, 34, PLANE)
        b += t(26, y + 23, e, 14.5, AC, "start", 700, True)
        b += t(170, y + 23, "→", 14, MUT, "start")
        b += f'<rect x="196" y="{y + 5}" width="150" height="24" rx="5" fill="{CON_BG}"/>'
        b += con_text(206, y + 23, r, 14)
        b += t(364, y + 23, note, 12.5, INK, "start")
    return svg(760, 250, b, "Các kiểu định dạng số: F2 hai chữ số lẻ, N0 phân cách hàng nghìn, P1 phần trăm, dấu phẩy 5 căn phải, dấu phẩy âm 5 căn trái", m)


FIGS = dict(tryparse=fig_try, fmt=fig_fmt)
