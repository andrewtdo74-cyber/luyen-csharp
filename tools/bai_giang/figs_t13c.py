"""Hinh cho bai t13c (doc ghi file)."""
from hinh_chung import *


def fig_ramfile():
    m = "mk-t13c1"
    b = rect(20, 30, 180, 90, PLANE, AC, rx=10, sw=1.5)
    b += t(110, 54, "chương trình (RAM)", 12.5, AC, weight=700)
    b += t(110, 80, "List viec", 13, INK, mono=True)
    b += t(110, 104, "tắt là mất", 11.5, RED, weight=700)
    b += rect(380, 30, 180, 90, "var(--accent-soft)", TEAL, rx=10, sw=1.5)
    b += t(470, 54, "file trên ổ cứng", 12.5, TEAL, weight=700)
    b += t(470, 80, "viec.txt", 13, INK, mono=True)
    b += t(470, 104, "còn mãi", 11.5, TEAL, weight=700)
    b += arrow(204, 60, 376, 60, m, ORG)
    b += t(290, 50, "File.Write…", 12, ORG, weight=700, mono=True)
    b += arrow(376, 96, 204, 96, m, TEAL)
    b += t(290, 138, "File.Read… (lần chạy sau)", 12, TEAL, weight=700, mono=True)
    return svg(580, 156, b, "Chương trình ghi dữ liệu ra file viec.txt và đọc lại ở lần chạy sau", m)


def fig_deThem():
    m = "mk-t13c2"
    b = t(20, 24, "File có sẵn: Dong 1, Dong 2", 13, MUT, "start", 700)
    b += t(20, 58, 'WriteAllText(path, "Moi\\n")', 13, ORG, "start", 700, True)
    b += rect(330, 40, 120, 30, PLANE, ORG, rx=4)
    b += t(340, 61, "Moi", 13, INK, "start", 400, True)
    b += t(470, 61, "cũ bị xóa", 12, RED, "start", 700)
    b += t(20, 118, 'AppendAllText(path, "Moi\\n")', 13, TEAL, "start", 700, True)
    b += rect(330, 92, 120, 76, PLANE, TEAL, rx=4)
    b += lines(340, 112, ["Dong 1", "Dong 2", "Moi"], 13, INK, mono=True, gap=22)
    b += t(470, 158, "thêm vào cuối", 12, TEAL, "start", 700)
    return svg(580, 184, b, "WriteAllText xóa nội dung cũ chỉ còn Moi; AppendAllText giữ Dong 1, Dong 2 và thêm Moi", m)


FIGS = dict(ramfile=fig_ramfile, deThem=fig_deThem)
