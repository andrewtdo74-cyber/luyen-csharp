"""Hinh cho bai t13a (try/catch/finally)."""
from hinh_chung import *


def fig_luong():
    m = "mk-t13a1"
    b = ""
    ys = {"try": 30, "catch": 100, "finally": 170, "sau": 236}
    labels = {"try": "try { A; Parse; B }", "catch": "catch { C }", "finally": "finally { D }", "sau": "E (code phía sau)"}
    for k, y in ys.items():
        b += rect(200, y, 200, 44, PLANE, AC if k != "sau" else LINE, rx=8, sw=1.5)
        b += t(300, y + 28, labels[k], 13.5, INK, weight=700, mono=True)
    # loi: try -> catch -> finally -> sau (ben trai, do)
    b += path("M200 60 C150 70 150 110 196 122", RED, m)
    b += path("M200 128 C150 140 150 180 196 192", RED, m)
    b += path("M200 198 C150 210 150 246 196 258", RED, m)
    b += t(30, 110, "CÓ lỗi:", 13, RED, "start", 700)
    b += t(30, 130, "A → C → D → E", 13, RED, "start", 700, True)
    b += t(30, 150, "(bỏ B)", 12, RED, "start")
    # khong loi: try -> finally -> sau (ben phai, xanh)
    b += path("M400 52 C470 80 470 170 404 190", TEAL, m)
    b += path("M400 198 C450 210 450 246 404 258", TEAL, m)
    b += t(470, 120, "KHÔNG lỗi:", 13, TEAL, "start", 700)
    b += t(470, 140, "A → B → D → E", 13, TEAL, "start", 700, True)
    b += t(470, 160, "(bỏ catch)", 12, TEAL, "start")
    return svg(640, 296, b, "Có lỗi: chạy try tới chỗ lỗi, nhảy vào catch, finally rồi code sau. Không lỗi: try, finally rồi code sau", m)


FIGS = dict(luong=fig_luong)
