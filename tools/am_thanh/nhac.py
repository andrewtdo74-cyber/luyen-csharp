"""Nhac nen ngay va dem, viet bang not. Moi bai dai dung so o nhip, moi am ngan ra khoi cuoi bai deu vong ve dau nen lap khong nghe cho noi.
Doi bai: sua hop am, giai dieu, nhip trong ngay() va dem(). Not viet theo so MIDI: 62 la D4, cong 12 la len mot quang tam.
"""
import numpy as np
from tong_hop import SR, chuan, dat_do_to, duong, loc, manh, mau, ngau_nhien, on, quet, song, tat, tron, truc, truot, vang

hz = lambda n: 440 * 2 ** ((n - 69) / 12)


class Ban:
    """Ban nhac: nhip/phut, so o 4/4. them(am, phach, do to, lech trai phai -1..1)."""
    def __init__(self, bpm, so_o):
        self.n = tron(so_o * 240 / bpm * SR); self.p = self.n / SR / (so_o * 4); self.y = np.zeros((self.n, 2))

    def them(self, x, phach, g=1.0, lech=0.0):
        a = (lech + 1) * np.pi / 4; x = g * (x[:, None] * [np.cos(a), np.sin(a)] * 1.414 if x.ndim == 1 else x); i = mau(phach * self.p) % self.n
        while len(x):  # phan tran qua cuoi bai cong tiep vao dau bai
            k = min(len(x), self.n - i); self.y[i:i + k] += x[:k]; x, i = x[k:], 0


def day_gay(r, n, T, sang=.5, k=1.0):
    """Day dan guitar (Karplus-Strong). sang: do sang cua cu gay; k: do ngan."""
    f = hz(n); P = int(SR / f - .5); m = int(T * SR) + 4 * P
    d = loc(r.uniform(-1, 1, P), ("lp", 700 + 6000 * sang), vong=True); c = int(P * .18); d = d - np.roll(d, c)
    giam = .5 ** (P / SR / (k * .9 * (110 / f) ** .35)); y = [d]
    for _ in range(m // P + 1):
        d = giam * (.5 * d + .5 * np.concatenate([d[-1:], d[:-1]])); y.append(d)
    y = np.concatenate(y); t = np.arange(mau(T)) * f * (P + .5) / SR
    y = np.interp(t, np.arange(len(y)), y)
    return chuan(loc(y, ("hp", 70), ("pk", 210, 1.1, 3), ("pk", 2600, 1, -3))) * np.minimum(1, np.minimum(np.arange(len(y)) / 40, (len(y) - np.arange(len(y))) / 2000))


def day_keo(r, not_, T, sang=900, vao=1.2, ra=1.5, rung=.0025):
    """Dan day keo dai: moi not ba rang cua lech nhau, stereo."""
    y = np.zeros((mau(T), 2)); t = truc(T)
    for n in not_:
        for j in range(4):
            f = hz(n) * (1 + r.uniform(-.004, .004)) * (1 + rung * np.sin(2 * np.pi * r.uniform(3.5, 5.5) * t + r.uniform(0, 6)))
            y[:, j % 2] += 2 * ((np.cumsum(f) / SR + r.random()) % 1) - 1
    return loc(y, ("lp", sang, .7), ("lp", sang * 1.8), ("hp", 90)) * duong(T, (0, 0), (vao, 1), (T - ra, 1), (T, 0))[:, None] / (2 * len(not_))


def tram(n, T, am=.35):
    """Bass tron, them chut hoa am de loa nho van nghe."""
    x = song(np.full(mau(T), hz(n))); return manh(x + am * x ** 2 - am / 2, 1.6) * duong(T, (0, 0), (.008, 1), (T * .6, .7), (T, 0))


def trong(r, f=52, k=.16, gon=.25):
    return song(truot(.6, f * 3.2, f, .022)) * tat(.6, k, .001) + gon * on(.6, r, ("lp", 2500)) * tat(.6, .006, .0003)


def trong_tom(r, f=95):
    return song(truot(.5, f * 1.7, f, .04)) * tat(.5, .13, .001) + .35 * on(.5, r, ("bp", 700, .6)) * tat(.5, .03, .0005)


def canh(r, k=.018, f=7000):
    return on(.12, r, ("hp", f)) * tat(.12, k, .0006)


def snare(r):
    return on(.4, r, ("bp", 1900, .5)) * tat(.4, .07, .0006) + .5 * song(truot(.4, 260, 175, .02)) * tat(.4, .05, .0006)


def ngay():
    """Ban ngay: 76 nhip/phut, re thu. Guitar moc thua, it trong; cang ve cuoi cang day vi gio dang het."""
    r = ngau_nhien("music_day"); b = Ban(76, 24); v = Ban(76, 24)  # v: phan cho vao vang nhieu
    hop = [(38, (57, 62, 65, 69)), (34, (58, 62, 65, 70)), (41, (57, 60, 65, 69)), (36, (55, 60, 64, 67)),
           (38, (57, 62, 65, 69)), (34, (58, 62, 65, 70)), (43, (58, 62, 67, 70)), (33, (57, 61, 64, 69))]
    moc = (0, 2, 1, 3, 2, 1, 3, 2); moc2 = (0, 1, 2, 3, 1, 2, 3, 2)
    for o in range(24):
        goc, h = hop[o % 8]; day = o // 8
        for k in range(8):  # moc guitar
            if day == 0 and k in (3, 7) or r.random() < .06:
                continue
            x = day_gay(r, h[(moc if o % 2 == 0 else moc2)[k]], 2.4, r.uniform(.22, .42), 1.0)
            b.them(x, o * 4 + k / 2 + r.uniform(-.012, .02) + .035 * (k % 2), .23 * (1.25 if k == 0 else .85) * r.uniform(.85, 1.1), -.28)
        b.them(day_gay(r, goc + 12, 3.2, .16, 1.6), o * 4, .30, -.12)
        if o % 2 == 0:  # nen day keo hai o mot lan
            v.them(day_keo(r, (h[0] - 12, h[1], h[2]), 8 * b.p + 1.2, 620 + 160 * day, 1.6, 2.0), o * 4, .30 + .06 * day)
        if day >= 1:
            b.them(tram(goc, 3.4 * b.p), o * 4, .20)
            for k in range(8):
                b.them(canh(r, .022, 6000), o * 4 + k / 2 + (.04 if k % 2 else 0), .020 * (1.5 if k % 2 else 1), .35)
            b.them(trong(r, 50, .12, .1), o * 4, .26)
            if day == 2:
                b.them(trong(r, 50, .12, .1), o * 4 + 2.5, .19); b.them(snare(r), o * 4 + 2, .055, .1)
    gd = [(8, 0, 74, 3), (8, 3, 72, 1), (9, 0, 70, 3), (10, 0, 69, 2), (10, 2, 72, 2), (11, 0, 67, 4), (12, 0, 74, 2), (12, 2, 77, 2), (13, 0, 74, 4), (14, 0, 70, 2), (14, 2, 74, 2), (15, 0, 73, 4),
          (16, 0, 81, 3), (16, 3, 79, 1), (17, 0, 77, 3), (18, 0, 76, 2), (18, 2, 72, 2), (19, 0, 76, 3), (20, 0, 77, 2), (20, 2, 81, 2), (21, 0, 82, 3), (22, 0, 79, 2), (22, 2, 77, 2), (23, 0, 76, 2), (23, 2, 73, 2)]
    for o, p, n, d in gd:  # giai dieu, co tieng doi
        x = day_gay(r, n, 2.6, .5, 1.5)
        for lan, g in ((0, .24), (1, .085), (2, .035)):
            v.them(x, o * 4 + p + .75 * lan, g, .3 - .5 * (lan % 2))
    gio = np.stack([quet(b.n / SR, r, *[(b.n / SR * i / 8, f) for i, f in enumerate((300, 520, 380, 640, 330, 560, 420, 600, 300))], q=1.1, vong=True) for _ in range(2)], 1)
    y = vang(b.y, r, 1.1, .10, 3500, vong=True) + vang(v.y, r, 2.6, .38, 2800, .025, vong=True) + .010 * gio
    return dat_do_to(loc(y, ("hp", 35), vong=True), -25, None)


def dem():
    """Ban dem: 116 nhip/phut, re Phrygian. Bass doc moc kep, trong tom; o 17-24 day nhat, o 25-28 lang xuong chi con tim dap."""
    r = ngau_nhien("music_night"); b = Ban(116, 32); v = Ban(116, 32)
    cau = ((38, 38, 0, 38, 38, 0, 39, 38), (38, 38, 0, 38, 41, 0, 39, 38))
    cau2 = ((34, 34, 0, 34, 34, 0, 36, 34), (33, 33, 0, 33, 37, 0, 36, 33))
    for o in range(32):
        d = 0 if o < 8 else 1 if o < 16 else 2 if o < 24 else 3 if o < 28 else 4
        dong = (cau2 if o % 8 >= 6 else cau)[o % 2]
        if d == 3:
            for k in (0, .55, 2, 2.55):
                b.them(trong(r, 44, .13, .05), o * 4 + k, .42 if k in (0, 2) else .28)
        else:
            for k, n in enumerate(dong):
                if n:
                    b.them(tram(n, .42 * b.p, .5), o * 4 + k / 2, .30 if d else .24)
                    if d == 2:
                        b.them(loc(tram(n + 12, .3 * b.p, .9), ("hp", 300)), o * 4 + k / 2, .13)
            for k in ((0, 2) if d == 0 else (0, 1.5, 2, 3.5) if d == 1 else (0, 1, 1.5, 2, 3, 3.5)):
                b.them(trong(r, 48, .14, .3), o * 4 + k, .38)
            if d:
                for k in range(16):
                    if d == 2 or k % 2 == 0 or r.random() < .3:
                        b.them(canh(r, .012 if k % 4 else .03), o * 4 + k / 4, .035 * r.uniform(.6, 1.1), .3 * (-1) ** k)
            if d in (1, 2, 4):
                b.them(snare(r), o * 4 + 1, .13, .05); b.them(snare(r), o * 4 + 3, .13, .05)
            if o % 4 == 3:
                for k, f in enumerate((130, 130, 110, 110, 92, 78)):
                    b.them(trong_tom(r, f), o * 4 + 2.5 + k / 4, .26, .5 - .2 * k)
    for o in range(0, 32, 4):  # nen am u, hai not cach nua cung
        v.them(day_keo(r, (26, 38, 45 if o % 8 == 0 else 44), 16 * b.p + 2, 330, 1.5, 2.2), o * 4, .55)
    for o in range(8, 24, 2):  # day keo run, cang luc cang cao
        h = {0: (62, 65, 69), 2: (63, 67, 70), 4: (62, 65, 70), 6: (61, 64, 69)}[o % 8]; T = 8 * b.p
        rung = .55 + .45 * np.sin(2 * np.pi * (4 / b.p) * truc(T) - np.pi / 2)
        v.them(day_keo(r, tuple(n + (12 if o >= 16 else 0) for n in h), T, 1500 + 500 * (o >= 16), .5, .3) * rung[:, None], o * 4, .30 + .06 * (o >= 16))
    for o in (2, 6, 10, 14, 25, 27):  # tieng chuong xa, lac dieu
        for n, g in ((74, .10), (75.3, .06), (81, .04)):
            t = truc(3.5); v.them(np.sin(2 * np.pi * hz(n) * t) * np.exp(-t / .9) * np.minimum(t / .004, 1), o * 4 + 1.5, g, .5 if o % 4 == 2 else -.5)
    for o in (15, 31):  # gio dang len truoc khi vao doan day va truoc khi lap
        T = 4 * b.p; v.them(quet(T, r, (0, 400), (T, 5200), q=1.5) * (truc(T) / T) ** 2.2, o * 4, .11)
    y = vang(b.y, r, .7, .08, 3500, vong=True) + vang(v.y, r, 2.2, .35, 2600, .02, vong=True)
    y = loc(y, ("hp", 32), vong=True)
    return dat_do_to(manh(y / np.abs(y).max(), 1.5), -23, None)


BANG = [
    ("Music", "music_day", ngay, "Nhạc ban ngày", "chậm, buồn, dày dần"),
    ("Music", "music_night", dem, "Nhạc ban đêm", "dồn dập, có trống"),
]
