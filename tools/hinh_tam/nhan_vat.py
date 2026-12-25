"""Player, survivor va zombie: mot bo xuong, moi dong tac la cac goc khop. Moi hinh quay mat sang PHAI, chan cham day khung."""
import math
import numpy as np
from ve import Hinh, xoay

# Vu khi: danh sach que (x0, y0, x1, y1, ban kinh, mau), goc toa do o tay cam, nong sung huong +x
VU_KHI = {
    "knife": [(-2, 0, 2, 0, 1.3, "go"), (3, -.3, 9, -.3, 1.2, "kim_loai")],
    "axe": [(-4, 0, 13, 0, 1.0, "go"), (11, 0, 11, 2.5, 1.4, "kim_loai"), (9.5, 4.5, 12.5, 4.5, 1.6, "kim_loai")],
    "bat": [(-3, 0, 3, 0, 1.0, "go"), (3, 0, 15, 0, 1.9, "go")],
    "pistol": [(0, 0, -1, 3, 1.3, "thep_toi"), (0, -2, 8, -2, 1.5, "thep_toi")],
    "shotgun": [(-9, 1.5, -2, -.5, 1.8, "go"), (-1, -1.5, 16, -1.5, 1.2, "thep_toi"), (5, .5, 11, .5, 1.3, "go")],
    "smg": [(-7, -1, -2, -1, .9, "thep_toi"), (0, 0, -1, 3, 1.2, "thep_toi"), (-2, -1.5, 9, -1.5, 1.8, "thep_toi"), (5, 0, 6, 6, 1.2, "thep_toi"), (9, -1.5, 12, -1.5, .8, "kim_loai")],
    "rifle": [(-10, 1.5, -2, -.5, 1.8, "go"), (-2, -1, 9, -1, 1.5, "go"), (6, -1.8, 20, -1.8, .9, "thep_toi"), (-1, -4.5, 6, -4.5, 1.1, "thep_toi"), (2, -3, 3, -3, .8, "thep_toi")],
}
HAI_TAY = {"shotgun": (7, 1), "axe": (-3, 0), "bat": (-2, 0), "pistol": (-1, 1), "smg": (6, 2), "rifle": (8, 0)}


def ve_vu_khi(h, ten, x, y, goc=0, k=1.0):
    for x0, y0, x1, y1, r, m in VU_KHI[ten]:
        a, b = xoay(x0 * k, y0 * k, goc), xoay(x1 * k, y1 * k, goc)
        h.que(x + a[0], y + a[1], x + b[0], y + b[1], r * k, m)


GOC = dict(khung=64, dau=6.6, co=1.5, than=12.5, vai=4.7, hong=4.0, dui=7.0, cang=7.0, r_chan=2.3, tay=6.6, r_tay=1.9,
           da="da", toc="toc", ao="ao", tay_ao=1, quan="quan", giay="giay", mu=None, balo=None, zombie=False)
NGUOI = {
    "player": dict(GOC, balo="balo"),
    "survivor_a": dict(GOC, ao="xanh", toc="dong", quan="quan_z"),
    "survivor_b": dict(GOC, ao="xanh_la", toc="thep_toi", quan="go"),
}
Z = dict(GOC, zombie=True, da="da_z", quan="quan_z", ao="ao_z", tay_ao=.4)
ZOMBIE = {
    "walker": dict(Z),
    "walker_b": dict(Z, ao="ao_z2", quan="quan", toc="khoi"),
    "worker": dict(Z, ao="ao_tho", mu="cong_nhan", quan="quan"),
    "police": dict(Z, ao="ao_canh", mu="canh_sat", quan="ao_canh"),
    "doctor": dict(Z, ao="ao_bs", quan="xanh", tay_ao=1),
    "runner": dict(Z, ao="ao_runner", quan="quan", vai=3.7, hong=3.2, r_chan=1.9, r_tay=1.5, dui=7.6, cang=7.6, dau=6.1),
    "tank": dict(Z, khung=128, da="da_tank", ao="thep_toi", dau=9.5, co=0, than=27, vai=15, hong=11, dui=13, cang=12, r_chan=6, tay=16, r_tay=5.6, tay_ao=0, toc="da_tank"),
}


def khop(dx, dy, a, b, gap=1):
    """IK hai dot: tra ve vi tri khuyu tay khi ban tay o (dx, dy)."""
    d = min(max(math.hypot(dx, dy), abs(a - b) + .01), a + b - .01)
    g = math.atan2(dy, dx) + gap * math.acos((a * a + d * d - b * b) / (2 * a * d))
    return a * math.cos(g), a * math.sin(g)


def ve(c, p):
    """p: nga (do, duong la ra truoc), ha (ha hong), chan ((dui, cang) x2: gan, xa), tay ((x, y) x2 so voi vai), vk, goc_vk, dau, x."""
    N = c["khung"]; h = Hinh(N, N); k = c["than"] / GOC["than"]
    nga, chan = p.get("nga", 0), p.get("chan", ((-7, -7), (9, 5)))
    huong = lambda do, l: (math.sin(math.radians(do)) * l, math.cos(math.radians(do)) * l)
    # tinh vi tri voi hong o (0, 0) roi dat diem thap nhat cham day khung
    ds_chan = []
    for (d, g) in chan:
        g0 = huong(d, c["dui"]); g1 = huong(g, c["cang"]); ds_chan.append((g0, (g0[0] + g1[0], g0[1] + g1[1]), g))
    vai = huong(180 - nga, c["than"]); tr = huong(180 - nga, c["than"] - c["vai"] * .55)
    goc_dau = nga + p.get("dau", 0); d2 = huong(180 - goc_dau, c["vai"] * .55 + c["co"] + c["dau"] * .8)
    dau = (tr[0] + d2[0] + (2 * k if c["zombie"] else 0) * math.cos(math.radians(nga)), tr[1] + d2[1])
    day = max([m[1] + c["r_chan"] for _, m, _ in ds_chan] + [c["hong"], vai[1] + c["vai"], dau[1] + c["dau"] - .5])
    oy = N - 1 - day; ox = N / 2 - 1 + p.get("x", 0)
    xs = [m[0] for _, m, _ in ds_chan] + [vai[0], dau[0]]
    ox += max(0, 9 * k - (ox + min(xs))) - max(0, ox + max(xs) + 9 * k - N)

    def ve_chan(i):
        g, m, a = ds_chan[i]; r = c["r_chan"]; q = c["quan"]
        h.que(ox, oy, ox + g[0], oy + g[1], r * 1.15, q, r)
        h.que(ox + g[0], oy + g[1], ox + m[0], oy + m[1], r, q, r * .85, ke=False)
        b = huong(a + 90, r * 1.5)
        h.que(ox + m[0], oy + m[1], ox + m[0] + b[0], oy + m[1] + b[1], r * .95, c["giay"])

    def ve_tay(i):
        x, y = xoay(*p.get("tay", ((3, 11), (-2, 11)))[i], nga * .5); x, y = x * k, y * k
        L = c["tay"]; d = math.hypot(x, y)
        if d > 2 * L - .3:
            x, y = x * (2 * L - .3) / d, y * (2 * L - .3) / d
        e = khop(x, y, L, L); X, Y = ox + tr[0] + (0 if i == 0 else 1.5 * k), oy + tr[1]; r = c["r_tay"]
        ao = c["ao"]; da = c["da"]
        h.que(X, Y, X + e[0], Y + e[1], r * 1.1, ao if c["tay_ao"] else da)
        t = c["tay_ao"]
        h.que(X + e[0], Y + e[1], X + x, Y + y, r, da)
        if t == 1:
            h.que(X + e[0], Y + e[1], X + e[0] + (x - e[0]) * .55, Y + e[1] + (y - e[1]) * .55, r * 1.05, ao, ke=False)
        h.tron(X + x, Y + y, r * 1.15, r * 1.15, da, ke=False)
        return X + x, Y + y

    vk = p.get("vk")
    if vk and vk in HAI_TAY and not p.get("mot_tay"):  # tay xa vuon toi cho cam thu hai
        x, y = xoay(*HAI_TAY[vk], p.get("goc_vk", 0)); g = p["tay"][0]
        p = dict(p, tay=(g, (g[0] + x - 1.5, g[1] + y)))
    ve_tay(1); ve_chan(1)
    if c["balo"]:
        b = huong(180 - nga, c["than"] * .62); s = xoay(-5.6, 0, nga)
        h.que(ox + b[0] * .55 + s[0], oy + b[1] * .55 + s[1], ox + b[0] * 1.25 + s[0], oy + b[1] * 1.25 + s[1], 3.3, c["balo"])
    ve_chan(0)
    # than: toa do rieng u ngang, v doc theo song lung
    a = math.radians(nga); U = (h.X - ox) * math.cos(a) + (h.Y - oy) * math.sin(a); V = (h.X - ox) * math.sin(a) - (h.Y - oy) * math.cos(a)
    T = c["than"]; t = np.clip(V / T, 0, 1); rong = c["hong"] + (c["vai"] - c["hong"]) * t
    goc_vai = np.clip((V - T + c["vai"] * .5) / (c["vai"] * .5), 0, 1)
    m = (V >= -1.5 * k) & (V <= T) & (np.abs(U) <= rong * np.sqrt(1 - .5 * goc_vai ** 2))
    muc = np.where(U < -rong * .45, 0, np.where((U > rong * .35) & (V > T * .3), 2, 1))
    h.phan(m, c["ao"], muc)
    h.to(m & (V < 1.2 * k), c["quan"], 0)
    if c["zombie"]:
        if c["ao"] == "ao_bs":
            h.to(m & (np.abs(U - rong * .4) < .6), "ao_bs", 0)
        if c["ao"] == "ao_tho":
            h.to(m & (np.abs(V - T * .5) < 1.1), "mu_vang", 2)
        h.to(m & ((U - 1.5 * k) ** 2 + (V - T * .5) ** 2 < (1.9 * k) ** 2), "mau", 0)
        h.to(m & ((U - 1.8 * k) ** 2 + (V - T * .58) ** 2 < (1.2 * k) ** 2), "mau", 1)
        h.to(m & (V < 3.5 * k) & (((U * 1.3).astype(int) % 3) == 0) & (U < 0), c["da"], 0)
    else:
        h.to(m & (np.abs(U - rong * .5) < .5) & (V > 1.5), c["ao"], 0)
    # dau: toa do rieng u huong mat, v len dinh dau
    a = math.radians(goc_dau); R = c["dau"]; X, Y = h.X - ox - dau[0], h.Y - oy - dau[1]
    U = X * math.cos(a) + Y * math.sin(a); V = X * math.sin(a) - Y * math.cos(a)
    m = (np.abs(U / R) ** 2.6 + np.abs(V / (R * .98)) ** 2.6) <= 1
    h.phan(m, c["da"], np.where((U < -R * .3) | (V < -R * .6), 0, np.where((V > 0) & (U > R * .1), 2, 1)))
    toc = m & ((V > R * .38) | ((U < -R * .35) & (V > -R * .3)))
    if c["zombie"]:
        toc &= ((U * 1.1).astype(int) % 3 != 1) | (V > R * .7)
    if c["toc"] != c["da"]:
        h.to(toc, c["toc"], 1); h.to(toc & (V > R * .68) & (U > -R * .3), c["toc"], 2)
    mat = lambda x, y, w, z: (np.abs(U - x * R) <= w * k / 2) & (np.abs(V - y * R) <= z * k / 2)
    if p.get("nham"):
        h.to(m & mat(.5, .05, 3, 1), "vien")
    elif c["zombie"]:
        h.to(m & mat(.5, .1, 3.2, 3.2), "vien"); h.to(m & mat(.55, .1, 1.8, 1.8), "do" if k > 1.5 else "trang", 2)
    else:
        h.to(m & mat(.52, .02, 1.8, 3), "vien")
    if c["zombie"]:
        h.to(m & mat(.62, -.5, 4.2, 2.1 if not p.get("ha_mieng") else 3.6), "mau", 0); h.to(m & mat(.7, -.38, 1, 1), "trang", 2)
    if c["mu"]:
        q = "mu_vang" if c["mu"] == "cong_nhan" else "ao_canh"
        v = (np.abs(U / (R * 1.08)) ** 2.4 + np.abs((V - R * .3) / (R * .85)) ** 2.4 <= 1) & (V > R * .38)
        h.phan(v, q, np.where(V > R * .85, 2, 1)); h.phan((np.abs(V - R * .4) < 1) & (U > -R * 1.05) & (U < R * 1.5), q, np.zeros_like(U))
        if q == "ao_canh":
            h.to((np.abs(U - R * .4) < 1) & (np.abs(V - R * .75) < 1), "dong", 2)
    if vk:
        g = p["tay"][0]; x, y = xoay(*g, nga * .5); L = c["tay"] * 2 - .3; d = math.hypot(x, y); s = min(1, L / max(d, .1))
        ve_vu_khi(h, vk, ox + tr[0] + x * s, oy + tr[1] + y * s, p.get("goc_vk", 0))
    ve_tay(0)
    return h.vien()


def di(i, n, bien=27, gap=42, nga=4, **kw):
    """Khung thu i cua mot buoc di n khung."""
    q = 2 * math.pi * i / n
    f = lambda q: (bien * math.sin(q), bien * math.sin(q) - gap * max(0, math.cos(q)))
    return dict(nga=nga, chan=(f(q), f(q + math.pi)), **kw)


CAM = {None: ((3, 11), (-2, 11), 0), "knife": ((8, 5), (3, 8), -20), "axe": ((7, 5), None, -55), "pistol": ((10.5, 1), None, 0), "shotgun": ((5, 4), None, 0)}


def cam(vk, dx=0, dy=0, goc=0):
    t, x, g = CAM[vk]
    return dict(tay=((t[0] + dx, t[1] + dy), x or (3, 8)), vk=vk, goc_vk=g + goc)


def nga_xuong(z=False):
    d = [(0, 0, 0), (-14, 12, 8), (-34, 30, 10), (-58, 55, 38), (-80, 80, 70), (-88, 88, 86)]
    if z:
        d = [(-n * .8, a, b) for n, a, b in d]; d = [(12, 5, -20), (28, 20, -45), (48, 25, -70), (70, 0, -85), (86, -60, -88), (90, -84, -90)]
    return [dict(nga=n, chan=((a, b), (a * .8 + 6, b * .8)), tay=((4, 9 - i), (-3, 9 - i)) if not z else ((5 + i, 8 - i * 1.4), (3 + i, 9 - i * 1.4)), nham=i > 3, dau=0) for i, (n, a, b) in enumerate(d)]


def dong_tac_nguoi(day_du=True):
    """{ten: (fps, lap, [tu the])}"""
    r = {}
    for vk in (None, "knife", "axe", "pistol", "shotgun") if day_du else ("pistol", "shotgun"):
        t = f"{vk}_" if vk else ""
        r[t + "idle"] = (5, 1, [dict(cam(vk, 0, d), nga=n) for d, n in ((0, 2), (.6, 2), (1, 3), (.6, 3))])
        if vk is None:
            r["walk"] = (12, 1, [di(i, 8, tay=((9 * math.sin(2 * math.pi * i / 8 + math.pi), 10), (9 * math.sin(2 * math.pi * i / 8), 10))) for i in range(8)])
        elif day_du:
            r[t + "walk"] = (12, 1, [di(i, 8, **cam(vk, 0, .7 * (i % 4 > 1))) for i in range(8)])
        if vk == "pistol":
            r[t + "shoot"] = (15, 0, [dict(cam(vk, *a), nga=n) for a, n in (((-2, -1, -14), -3), ((-1, -.5, -6), 0), ((0, 0, 0), 2))])
        if vk == "shotgun":
            r[t + "shoot"] = (12, 0, [dict(cam(vk, *a), nga=n) for a, n in (((-3, -1, -12), -8), ((-2, 0, -6), -4), ((-1, 1, 6), 1), ((0, 0, 0), 2))])
        if vk in ("pistol", "shotgun") and day_du:
            tay = [(8, 5), (4, 11), (7, 10), (8, 5), (9, 0)] if vk == "pistol" else [(10, 5), (5, 12), (9, 6), (5, 12), (9, 6)]
            r[t + "reload"] = (5 if vk == "pistol" else 2.5, 0, [dict(cam(vk, goc=g), nga=3, dau=10, mot_tay=1) | dict(tay=((7, 0) if vk == "pistol" else (4, 4), h)) for h, g in zip(tay, (-10, -40, -35, -30, -8))])
        if vk == "knife":
            r["knife_attack"] = (12, 0, [dict(tay=(a, b), vk=vk, goc_vk=g, nga=n, chan=c) for a, b, g, n, c in (
                ((-3, 4), (6, 5), -10, -6, ((-10, -14), (12, 4))), ((4, 1), (3, 7), -5, 6, ((-16, -22), (20, 6))), ((13, 1), (-3, 7), 0, 14, ((-24, -30), (28, 4))), ((9, 4), (1, 8), 15, 7, ((-14, -18), (16, 6))))])
        if vk == "axe":
            r["axe_attack"] = (12, 0, [dict(tay=(a, (0, 0)), vk=vk, goc_vk=g, nga=n, chan=c) for a, g, n, c in (
                ((8, -5), -80, -6, ((-8, -12), (10, 2))), ((2, -11), -115, -12, ((-10, -14), (12, 2))), ((9, -4), -40, 8, ((-18, -24), (22, 4))), ((11, 4), 25, 18, ((-26, -34), (30, 4))), ((9, 6), 35, 16, ((-24, -30), (28, 4))), ((7, 5), -30, 6, ((-12, -16), (14, 4))))])
    r["hurt"] = (10, 0, [dict(nga=-14, dau=-8, tay=((-5, 7), (6, 6)), nham=1, chan=((-14, -20), (16, 8))), dict(nga=-6, tay=((-1, 9), (3, 9)), nham=1)])
    r["death"] = (10, 0, nga_xuong())
    if day_du:
        quy = ((-20, -88), (74, 4))
        r["loot"] = (6, 1, [dict(nga=16 + n, dau=8, tay=(a, b), chan=quy) for n, a, b in ((0, (9, 5), (7, 8)), (3, (11, 7), (6, 5)), (4, (8, 9), (10, 6)), (2, (6, 6), (11, 8)))])
        r["climb"] = (8, 1, [dict(nga=6, dau=-8, tay=(a, b), chan=c) for a, b, c in (((6, -10), (7, 2), ((10, -30), (55, -35))), ((6, -5), (7, -4), ((32, -30), (32, -30))), ((6, 2), (7, -10), ((55, -35), (10, -30))), ((6, -4), (7, -5), ((32, -30), (32, -30))))])
    return r


def dong_tac_zombie(ten):
    if ten == "runner":
        idle = dict(nga=20, dau=-12)
        tay = lambda i, n: ((7 * math.sin(2 * math.pi * i / n + math.pi) + 6, 5), (7 * math.sin(2 * math.pi * i / n) + 6, 6))
        di_ = (14, [di(i, 8, 46, 70, 30, dau=-20, tay=tay(i, 8), ha_mieng=1) for i in range(8)]); ten_di = "run"
    elif ten == "tank":
        idle = dict(nga=10, dau=-6, chan=((-14, -10), (16, 8)))
        di_ = (7, [di(i, 8, 20, 26, 12 + 2 * (i % 4 > 1), dau=-6, tay=((3 + 4 * math.sin(2 * math.pi * i / 8 + math.pi), 11), (4 + 4 * math.sin(2 * math.pi * i / 8), 11))) for i in range(8)]); ten_di = "walk"
    else:
        idle = dict(nga=9, dau=4)
        di_ = (8, [di(i, 8, 18, 26, 9 + 3 * math.sin(2 * math.pi * i / 8), dau=3, tay=((11, 1.5 + math.sin(2 * math.pi * i / 8)), (11, -1 - math.sin(2 * math.pi * i / 8)))) for i in range(8)]); ten_di = "walk"
    treo = ((5, 10), (3, 11))
    don = [dict(idle, nga=-6, tay=((9, -8), (10, -9)), ha_mieng=1), dict(idle, nga=-10, tay=((7, -11), (9, -11)), ha_mieng=1), dict(idle, nga=16, tay=((11, -4), (12, -2)), ha_mieng=1, chan=((-20, -26), (24, 4))),
           dict(idle, nga=26, tay=((10, 6), (11, 5)), chan=((-24, -32), (28, 4))), dict(idle, nga=14, tay=((8, 7), (7, 8)))]
    r = {"idle": (4, 1, [dict(idle, tay=tuple((x, y + d) for x, y in treo), nga=idle["nga"] + d) for d in (0, 1, 2, 1)]), ten_di: (di_[0], 1, di_[1]), "attack": (10, 0, don),
         "hurt": (10, 0, [dict(idle, nga=-12, dau=-10, tay=((6, 3), (-4, 6)), ha_mieng=1), dict(idle, nga=-2, tay=((6, 7), (0, 9)))]), "death": (10, 0, nga_xuong(True))}
    if ten in ("walker", "walker_b", "worker", "police", "doctor"):  # zombie ngu san trong toa nha
        r["sleep"] = (2, 1, [dict(nga=-12 + d, dau=30 + 2 * d, tay=((3, 11), (-1, 11)), chan=((86, 84), (80, 88)), nham=1) for d in (0, 2)])
    return r


def tat_ca():
    for ten, c in NGUOI.items():
        for d, (fps, lap, ds) in dong_tac_nguoi(ten == "player").items():
            yield "Characters", f"{ten}_{d}", fps, lap, [ve(c, p) for p in ds]
    for ten, c in ZOMBIE.items():
        for d, (fps, lap, ds) in dong_tac_zombie(ten).items():
            yield "Zombies", f"zombie_{ten}_{d}", fps, lap, [ve(c, p) for p in ds]
