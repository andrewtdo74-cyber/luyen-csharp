"""Loi ve pixel art: moi hinh chi goi mau qua TEN mau trong phong_cach.json, nen doi file do la doi ca bo hinh."""
import colorsys, json, math, os
import numpy as np
from PIL import Image

CAU_HINH = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "phong_cach.json"), encoding="utf-8"))
MAU, PC = {}, {}


def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def chon(ten=None):
    """Nap mot phong cach: ap do bao hoa, do sang cho tung mau."""
    PC.clear(); MAU.clear()
    PC.update(CAU_HINH["phong_cach"][ten or CAU_HINH["dung"]])
    for k, ds in CAU_HINH["mau"].items():
        ra = []
        for h in ds:
            a, s, v = colorsys.rgb_to_hsv(*(c / 255 for c in rgb(h)))
            ra.append(tuple(round(c * 255) for c in colorsys.hsv_to_rgb(a, min(1, s * PC["bao_hoa"]), min(1, v * PC["sang"]))))
        MAU[k] = ra


def mau(ten, muc=1):
    if ten == "vien":
        return rgb(PC["vien"])
    return MAU[ten][muc]


def no(m):
    """No mask ra 1 pixel theo 4 huong."""
    r = m.copy()
    r[1:] |= m[:-1]; r[:-1] |= m[1:]; r[:, 1:] |= m[:, :-1]; r[:, :-1] |= m[:, 1:]
    return r


class Hinh:
    """Khung ve w x h, goc toa do o tren ben trai."""
    def __init__(s, w, h):
        s.w, s.h = w, h
        s.a = np.zeros((h, w, 4), np.uint8)
        s.Y, s.X = np.mgrid[0:h, 0:w] + 0.5

    def to(s, m, ten, muc=1):
        s.a[m] = (*mau(ten, muc), 255)

    def phan(s, m, ten, muc=None, ke=True):
        """Ve mot bo phan. muc la mang 0..2 (toi, vua, sang). ke: ke duong toi tach voi phan da ve phia sau."""
        if ke:
            v = no(m) & ~m & (s.a[..., 3] > 0)
            s.a[v] = (*[int(c * 0.55) for c in MAU[ten][0]], 255)
        if not PC["bong"]:
            muc = None
        for i in range(3):
            s.to(m & (muc == i) if muc is not None else m & (i == 1), ten, i)

    def que(s, x0, y0, x1, y1, r, ten, r2=None, ke=True):
        """Que bo tron hai dau, sang o canh tren ben trai."""
        dx, dy = x1 - x0, y1 - y0
        t = np.clip(((s.X - x0) * dx + (s.Y - y0) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
        ex, ey = s.X - (x0 + t * dx), s.Y - (y0 + t * dy)
        rr = r if r2 is None else r + (r2 - r) * t
        a = (ex * -0.6 + ey * -0.8) / rr
        s.phan(ex * ex + ey * ey <= rr * rr, ten, np.where(a > 0.45, 2, np.where(a < -0.3, 0, 1)), ke)

    def tron(s, x, y, rx, ry, ten, ke=True):
        u, v = (s.X - x) / rx, (s.Y - y) / ry
        a = -0.6 * u - 0.8 * v
        s.phan(u * u + v * v <= 1, ten, np.where(a > 0.45, 2, np.where(a < -0.4, 0, 1)), ke)

    def o(s, x, y, w, h, ten, muc=1):
        """O chu nhat phang mot mau."""
        x, y = int(x), int(y)
        s.a[max(0, y):max(0, y + h), max(0, x):max(0, x + w)] = (*mau(ten, muc), 255)

    def hop(s, x, y, w, h, ten, vien=True):
        """Hop co canh sang phia tren, canh toi phia duoi va vien."""
        if vien:
            s.o(x, y, w, h, "vien"); x, y, w, h = x + 1, y + 1, w - 2, h - 2
        s.o(x, y, w, h, ten); s.o(x, y, w, 1, ten, 2); s.o(x, y, 1, h, ten, 2)
        s.o(x, y + h - 1, w, 1, ten, 0); s.o(x + w - 1, y, 1, h, ten, 0)

    def da_giac(s, ds, ten, muc=1):
        m = np.ones(s.X.shape, bool); n = len(ds)
        dien = sum(ds[i][0] * ds[(i + 1) % n][1] - ds[(i + 1) % n][0] * ds[i][1] for i in range(n))
        for i in range(n):
            (x0, y0), (x1, y1) = ds[i], ds[(i + 1) % n]
            m &= ((x1 - x0) * (s.Y - y0) - (y1 - y0) * (s.X - x0)) * (1 if dien > 0 else -1) >= 0
        s.to(m, ten, muc)

    def xoa(s, m):
        s.a[m] = 0

    def vien(s):
        """Vien ngoai 1 pixel quanh toan hinh."""
        d = s.a[..., 3] > 0
        s.a[no(d) & ~d] = (*mau("vien"), 255)
        return s

    def dan(s, h, x, y):
        """Dan hinh khac len, cat phan tran ra ngoai."""
        a = h.a if isinstance(h, Hinh) else h
        x, y = int(x), int(y)
        x0, y0, x1, y1 = max(0, x), max(0, y), min(s.w, x + a.shape[1]), min(s.h, y + a.shape[0])
        if x1 <= x0 or y1 <= y0:
            return
        c = a[y0 - y:y1 - y, x0 - x:x1 - x]; m = c[..., 3] > 0
        s.a[y0:y1, x0:x1][m] = c[m]

    def anh(s):
        return Image.fromarray(s.a, "RGBA")


FONT = {  # chu cai 5x7 cho bien hieu
    "A": "01110 10001 10001 11111 10001 10001 10001", "C": "01111 10000 10000 10000 10000 10000 01111",
    "D": "11110 10001 10001 10001 10001 10001 11110", "E": "11111 10000 10000 11110 10000 10000 11111",
    "G": "01111 10000 10000 10011 10001 10001 01111", "H": "10001 10001 10001 11111 10001 10001 10001",
    "I": "111 010 010 010 010 010 111", "K": "10001 10010 10100 11000 10100 10010 10001",
    "L": "10000 10000 10000 10000 10000 10000 11111", "M": "10001 11011 10101 10101 10001 10001 10001",
    "N": "10001 11001 10101 10011 10001 10001 10001", "O": "01110 10001 10001 10001 10001 10001 01110",
    "P": "11110 10001 10001 11110 10000 10000 10000", "R": "11110 10001 10001 11110 10100 10010 10001",
    "S": "01111 10000 10000 01110 00001 00001 11110", "T": "11111 00100 00100 00100 00100 00100 00100",
    "U": "10001 10001 10001 10001 10001 10001 01110", "W": "10001 10001 10001 10101 10101 11011 10001",
}


def chu(h, x, y, s, ten, muc=2, z=1, giua=False):
    """Viet chu, z la do phong."""
    rong = sum(len(FONT[c].split()[0]) + 1 for c in s) * z - z
    if giua:
        x -= rong // 2
    for c in s:
        hang = FONT[c].split()
        for j, r in enumerate(hang):
            for i, b in enumerate(r):
                if b == "1":
                    h.o(x + i * z, y + j * z, z, z, ten, muc)
        x += (len(hang[0]) + 1) * z


def xoay(x, y, do):
    a = math.radians(do); c, s = math.cos(a), math.sin(a)
    return x * c - y * s, x * s + y * c
