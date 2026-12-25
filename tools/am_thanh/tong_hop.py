"""Loi tong hop am thanh: nguon am, bo loc, giong noi, vang, do to. Chi dung numpy.
Moi am thanh la mang float mot chieu (mono) hoac 2 cot (stereo), 44100 mau moi giay.
"""
import hashlib
import numpy as np

SR = 44100


def ngau_nhien(ten):
    """Bo so ngau nhien rieng cua tung am thanh: chay lai van ra dung am do."""
    return np.random.default_rng(int(hashlib.md5(("am-thanh:" + ten).encode()).hexdigest()[:12], 16))


def mau(t):
    return int(round(t * SR))


def truc(T):
    return np.arange(mau(T)) / SR


def cong(T, *phan):
    """Tron nhieu lop: (am, giay bat dau, do to)."""
    y = np.zeros(mau(T))
    for x, t, g in phan:
        i = mau(t); n = min(len(x), len(y) - i)
        if n > 0:
            y[i:i + n] += g * x[:n]
    return y


def tat(T, k, len_=.001):
    """Duong bao: len nhanh roi tat dan, k giay thi con 1/e."""
    t = truc(T)
    return np.minimum(t / len_, 1) * np.exp(-t / k)


def duong(T, *diem):
    """Duong gap khuc qua cac diem (giay, gia tri)."""
    return np.interp(truc(T), *zip(*diem))


def tron(n):
    """So nho nhat >= n chi gom thua so 2, 3, 5: bien doi Fourier nhanh hon nhieu lan."""
    return min(b * 2 ** max(0, int(np.ceil(np.log2(n / b)))) for b in (3 ** i * 5 ** j for i in range(9) for j in range(6)))


# ---------- Bo loc: nhan dap ung tan so trong mien Fourier. vong=True thi am dau noi khit am cuoi (cho file lap) ----------
def dap_ung(f, loc):
    H = np.ones(len(f), complex); w = 2 * np.pi * f / SR; z = np.exp(-1j * w)
    for kieu, f0, *r in loc:
        q = r[0] if r else .707; w0 = 2 * np.pi * min(f0, SR * .48) / SR; c, al = np.cos(w0), np.sin(w0) / (2 * q)
        if kieu == "lp":
            b, a = ((1 - c) / 2, 1 - c, (1 - c) / 2), (1 + al, -2 * c, 1 - al)
        elif kieu == "hp":
            b, a = ((1 + c) / 2, -1 - c, (1 + c) / 2), (1 + al, -2 * c, 1 - al)
        elif kieu == "bp":
            b, a = (al, 0, -al), (1 + al, -2 * c, 1 - al)
        else:  # "pk": tang hoac giam quanh f0, r[1] la dB
            A = 10 ** (r[1] / 40); b, a = (1 + al * A, -2 * c, 1 - al * A), (1 + al / A, -2 * c, 1 - al / A)
        H *= (b[0] + b[1] * z + b[2] * z * z) / (a[0] + a[1] * z + a[2] * z * z)
    return H


def loc(x, *bo_loc, vong=False):
    n = len(x); m = n if vong else tron(n + SR // 2)
    H = dap_ung(np.fft.rfftfreq(m, 1 / SR), bo_loc)
    return np.fft.irfft(np.fft.rfft(x, m, axis=0) * (H if x.ndim == 1 else H[:, None]), m, axis=0)[:n]


def loc_dong(x, ham, cua=1024, vong=False):
    """Bo loc doi theo thoi gian. ham(giay, tan so) tra ve dap ung cua moi khung."""
    b = cua // 4; w = np.sqrt(np.hanning(cua + 1)[:-1]); n = len(x)
    p = np.concatenate([x[-cua:], x, x[:cua]]) if vong else np.pad(x, cua)
    k = (len(p) - cua) // b + 1; i = np.arange(k)[:, None] * b + np.arange(cua)
    t = (np.arange(k) * b + cua / 2 - cua) / SR
    if vong:
        t = t % (n / SR)
    F = np.fft.irfft(np.fft.rfft(p[i] * w, axis=1) * ham(np.clip(t, 0, n / SR)[:, None], np.fft.rfftfreq(cua, 1 / SR)[None]), cua, axis=1) * w
    y = np.zeros(len(p)); np.add.at(y, i, F)
    return y[cua:cua + n] / 2


def on(T, r, *bo_loc, vong=False):
    x = r.standard_normal(mau(T))
    return loc(x, *bo_loc, vong=vong) if bo_loc else x


def quet(T, r, *diem, q=1.2, vong=False):
    """Tieng on chay qua mot dai tan doi theo (giay, Hz): gio, vut dao."""
    ts, fs = zip(*diem)
    def ham(t, f):
        f0 = np.exp(np.interp(t, ts, np.log(fs))); u = np.maximum(f, 1) / f0
        return 1 / (1 + 1j * q * (u - 1 / u))
    return loc_dong(r.standard_normal(mau(T)), ham, vong=vong)


def song(f):
    """Song sin theo tan so f (mang Hz)."""
    return np.sin(2 * np.pi * np.cumsum(f) / SR)


def truot(T, f0, f1, k):
    """Tan so tut tu f0 ve f1, k giay thi di duoc 63% duong."""
    return f1 + (f0 - f1) * np.exp(-truc(T) / k)


def go(T, r, f0, k, ti_le=(1, 1.52, 2.31, 2.94, 3.87, 5.13), lech=.03):
    """Vat ran bi go: nhieu tan so tat dan, tan so cao tat nhanh hon. k: giay tat cua tan so thap nhat."""
    t = truc(T); y = np.zeros(len(t))
    for i, u in enumerate(ti_le):
        f = f0 * u * (1 + lech * r.uniform(-1, 1))
        if f < SR * .45:
            y += np.sin(2 * np.pi * f * t + r.uniform(0, 6.28)) * np.exp(-t / (k / (1 + .55 * i))) * r.uniform(.5, 1) / (1 + .35 * i)
    return y * np.minimum(t / .0004, 1)


def go_dac(r, T, f, k, so=20, tren=3200):
    """Go dac bi go: xung ngan kich nhieu tan so rieng nam day nhau, nghe "coc" chu khong ngan nhu chuong."""
    n = mau(T); m = mau(.004); e = np.zeros(n); e[:min(n, m)] = (r.standard_normal(m) * np.exp(-np.arange(m) / mau(.0012)))[:n]; e[0] += 3
    l = tron(n + SR // 2); fq = np.fft.rfftfreq(l, 1 / SR); H = 0
    for g in [f, *np.sort(np.exp(r.uniform(np.log(f * 1.35), np.log(max(tren, f * 4)), so - 1)))]:
        H = H + dap_ung(fq, [("bp", g, max(np.pi * g * k / (1 + .5 * (g / f - 1) ** .7), .9))]) * r.uniform(.4, 1) * (g / f) ** -.35
    return chuan(np.fft.irfft(np.fft.rfft(e, l) * H, l)[:n])


def manh(x, k=2.0):
    """Ep am to lai, them hai am cho day."""
    return np.tanh(x * k) / np.tanh(k)


def chuan(x):
    return x / (np.abs(x).max() + 1e-9)


def vang(x, r, T=.6, ty_le=.2, toi=3000, tre=.012, vong=False):
    """Vang cua khong gian xung quanh. x 1 cot ra 1 cot, 2 cot ra 2 cot."""
    n = mau(T * 1.3); t = np.arange(n) / SR; cot = 1 if x.ndim == 1 else 2
    ir = r.standard_normal((n, cot)) * np.exp(-6.9 * t / T)[:, None]
    ir = loc(ir, ("lp", toi, .6), ("hp", 180)); ir /= np.sqrt((ir ** 2).sum(0)); ir = np.vstack([np.zeros((mau(tre), cot)), ir])
    X = x[:, None] if cot == 1 else x; m = len(X) if vong else tron(len(X) + len(ir))
    if vong and len(ir) > m:
        ir = ir[:m]
    y = X + ty_le * np.fft.irfft(np.fft.rfft(X, m, axis=0) * np.fft.rfft(ir, m, axis=0), m, axis=0)[:len(X)]
    return y[:, 0] if cot == 1 else y


# ---------- Giong: day thanh rung (xung co jitter) + hoi tho, di qua cac formant cua khoang mieng ----------
def giong(T, r, cao, mieng, khan=.5, hoi=.3, co=1.0, run=.03, giu=(), vong=False):
    """cao: (giay, Hz) cua day thanh; mieng: (giay, F1, F2, F3); khan: do ram (0..1); hoi: luong hoi; co: co hong, nho hon 1 la to xac."""
    n = mau(T); f = np.exp(np.interp(truc(T), [d[0] for d in cao], np.log([d[1] for d in cao])))
    nhieu = np.interp(np.arange(n), np.arange(0, n + 900, 900), r.standard_normal(len(np.arange(0, n + 900, 900))))
    if vong:
        w = np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / 4000); nhieu *= w
    pha = np.cumsum(f * (1 + run * nhieu)) / SR
    if vong:
        pha *= max(1, round(pha[-1])) / pha[-1]
    chu, p = pha.astype(int), pha % 1
    # moi chu ky mot do to rieng, chu ky le yeu hon: nghe ram va gam
    bien = r.uniform(1 - .75 * khan, 1, chu.max() + 2); bien[1::2] *= 1 - .55 * khan
    xung = np.where(p < .42, .5 - .5 * np.cos(np.pi * p / .42), np.where(p < .62, np.cos(np.pi / 2 * (p - .42) / .2), 0))
    day = np.diff(xung * bien[chu], prepend=0) * SR / f / 12
    tho = on(T, r, ("hp", 300), ("lp", 7000), vong=vong) * (.25 + xung) * .5
    F = np.array(mieng, float)
    def ham(t, fq):
        H = np.ones((len(t), fq.shape[1]), complex); fq = np.maximum(fq, 1)
        for i, (bw, mac) in enumerate(((90, 0), (120, 0), (190, 0), (260, 3500), (340, 4600))):
            Fi = (np.interp(t, F[:, 0], F[:, i + 1]) if i < 3 else mac) * co; B = bw * (1 + 1.2 * khan)
            H *= Fi ** 2 / (Fi ** 2 - fq ** 2 + 1j * fq * B)
        return H / (1 + 250 / fq * 1.0)
    y = loc_dong(day * (1 - .5 * hoi) + tho * hoi, ham, vong=vong)
    if giu:
        y *= duong(T, *giu)
    return chuan(y)


# ---------- Do to ----------
def do_to(x, cua=.2):
    """Do to (gan voi LUFS) cua doan to nhat dai `cua` giay; cua=None la ca bai."""
    y = loc(x if x.ndim > 1 else x[:, None], ("pk", 3500, .5, 3.5), ("hp", 60, .5)); e = (y ** 2).sum(1) * (1 if x.ndim > 1 else 2)
    if cua is None:
        return -.7 + 10 * np.log10(e.mean() + 1e-12)
    m = mau(cua); c = np.cumsum(np.concatenate([[0], e, np.zeros(m)]))
    return -.7 + 10 * np.log10((c[m:] - c[:-m]).max() / m + 1e-12)


def dat_do_to(x, muc, cua=.2, dinh=.89):
    """Dua am ve do to `muc` (dB); dinh nhon vuot `dinh` thi bo tron chu khong cat vuong."""
    for _ in range(6):
        x = x * 10 ** ((muc - do_to(x, cua)) / 20)
        a = np.abs(x); v = .7 * dinh
        x = np.where(a > v, np.sign(x) * (v + (dinh - v) * np.tanh((a - v) / (dinh - v))), x)
    return x


def vuot_mep(x, dau=.0008, cuoi=.02):
    """Bat dau va ket thuc o 0 de khong nghe tieng cach."""
    n = len(x); w = np.minimum(1, np.minimum(np.arange(n) / mau(dau), (n - 1 - np.arange(n)) / mau(cuoi)))
    return x * (w if x.ndim == 1 else w[:, None])
