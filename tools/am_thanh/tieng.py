"""Moi tieng dong cua Town 1: vu khi, player, zombie, wall va trap, luc loot, giao dien.
Them hoac sua tieng: viet mot ham nhan (r, i) tra ve mang am, i la so thu tu bien the, roi khai bao trong BANG.
"""
import numpy as np
from tong_hop import (SR, chuan, cong, dap_ung, dat_do_to, duong, giong, go, go_dac, loc, loc_dong, manh, mau, ngau_nhien, on, quet, song, tat, tron,
                      truc, truot, vang, vuot_mep)

KIM = (1, 1.51, 2.27, 2.93, 3.87, 5.1, 6.6)  # ti le tan so cua kim loai
GO = (1, 1.83, 2.76, 4.1, 5.9)               # cua que go nho, nhua cung

# Giong cua tung nhan vat. cao: Hz luc dau, len x lan o giua, xuong x lan o cuoi; ram, hoi, co, run: xem ham giong; ep: do gat; mieng: hinh mieng trong MIENG.
# Cac so nay do may do tim: thu vai tram bo so, giu bo ma mo hinh nhan dang am thanh YAMNet nghe ra tieng ren, gam, het ro nhat.
MIENG = {
    "o": ((0, 430, 900, 2300), (.38, 690, 1120, 2450), (1, 400, 820, 2250)),
    "a": ((0, 500, 1000, 2300), (.5, 760, 1200, 2500), (1, 560, 1000, 2300)),
    "u": ((0, 350, 1500, 2300), (.38, 600, 1300, 2400), (1, 450, 1100, 2250)),
    "e": ((0, 600, 1300, 2600), (.15, 1000, 1700, 2850), (1, 650, 1250, 2500)),
}
BAO = {"dai": ((0, 0), (.12, .8), (.45, 1), (.75, .6), (1, 0)), "gat": ((0, 0), (.05, 1), (.5, .8), (1, 0)), "tat": ((0, 0), (.04, 1), (.35, .75), (1, 0))}
GIONG = {  # cao, len, xuong, mieng, ram, hoi, co, run, ep, duong bao
    "walker_groan_1": (155, 1.46, .95, "e", .24, .90, .955, .02, 1.8, "dai"),
    "walker_groan_2": (149, 1.28, .80, "u", .05, .81, .905, .045, .5, "dai"),
    "walker_groan_3": (125, 1.31, .60, "e", .05, .75, .960, .02, 3.3, "dai"),
    "walker_attack_1": (110, 1.31, .78, "e", .46, .65, .98, .13, 2.9, "gat"),
    "walker_attack_2": (147, 1.11, .72, "a", .24, .57, .99, .03, 1.35, "gat"),
    "walker_hurt_1": (225, 1.31, .70, "o", 0, .90, .886, .12, .3, "tat"),
    "walker_hurt_2": (205, 1.31, .70, "o", .05, .85, .90, .10, .3, "tat"),
    "walker_death_1": (140, 1.47, .75, "u", 0, .86, .916, .046, .3, "tat"),
    "walker_death_2": (185, 1.36, .95, "e", 0, .90, .82, .047, 2.7, "tat"),
    "runner_scream_1": (393, .95, .88, "e", .29, .52, 1.077, .06, .3, "gat"),
    "runner_scream_2": (425, 1.0, .85, "e", .30, .52, 1.09, .06, .3, "gat"),
    "runner_attack_1": (309, 1.19, .85, "e", .11, .90, 1.10, .016, 3.2, "gat"),
    "runner_attack_2": (340, 1.52, .93, "u", .07, .89, 1.12, .025, 1.2, "gat"),
    "runner_hurt": (298, 1.31, .50, "o", 0, .64, 1.053, .064, .3, "tat"),
    "runner_death": (340, 1.0, .95, "e", .36, .58, 1.08, .058, .3, "tat"),
    "tank_roar": (142, 1.28, .70, "e", .17, .90, .745, .014, 3.1, "dai"),
    "tank_attack": (150, 1.30, .72, "e", .17, .90, .76, .014, 3.1, "gat"),
    "tank_hurt": (80, 1.44, .88, "e", .12, .80, .77, .08, .45, "tat"),
    "tank_death": (148, 1.26, .73, "e", .17, .90, .77, .01, 3.1, "tat"),
    "player_hurt_1": (137, 1.42, .54, "e", .49, .49, 1.11, .13, .3, "tat"),
    "player_hurt_2": (152, 1.42, .54, "e", .45, .49, 1.11, .12, .3, "tat"),
    "player_death": (224, 1.2, .74, "e", .37, .63, 1.10, .024, 3.3, "tat"),
}


def keu(r, T, ten, bong=False):
    """Tieng keu theo bang GIONG. bong: cuoi tieng co bong bong trong co hong (luc chet)."""
    cao, len_, xuong, mieng, ram, hoi, co, run, ep, bao = GIONG[ten]
    x = giong(T, r, ((0, cao), (T * .3, cao * len_), (T, cao * xuong)), [(t * T, *f) for t, *f in MIENG[mieng]], khan=ram, hoi=hoi, co=co, run=run, giu=[(t * T, g) for t, g in BAO[bao]])
    if bong:
        n = int(T * 26); x = x * (1 - np.linspace(0, .8, len(x)) * np.interp(truc(T), np.linspace(0, T, n), r.uniform(0, 1, n) ** 1.5))
    return manh(x, ep)


# ---------- Manh nho dung chung ----------
def cach(r, f=2400, k=.005, on_=.5):
    """Tieng kim loai nho, kho: chot sung, khoa, lo xo."""
    return cong(.12, (go_dac(r, .12, f, k, 16, 9000), 0, .8), (go(.12, r, f * 1.7, k * 1.6, KIM), 0, .12), (on(.05, r, ("hp", 1800)) * tat(.05, .002, .0002), 0, on_))


def cop(r, f=190, k=.03, T=.3):
    """Tam go dac bi dap."""
    return cong(T, (go_dac(r, T, f, k), 0, 1), (song(truot(T, f * .8, f * .5, .02)) * tat(T, .025), 0, .3))


def nut(r, T, so, dau=0.0, f=(500, 2600)):
    """Nhieu tieng go nut, ran lien tiep, thua dan ve cuoi."""
    lop = []
    for _ in range(so):
        t = dau + (T - dau - .06) * r.beta(1.1, 2.4); a = r.uniform(.2, 1)
        lop.append((cong(.05, (go_dac(r, .05, r.uniform(*f), r.uniform(.002, .007), 10, 7000), 0, .7), (on(.02, r, ("hp", 1200)) * tat(.02, .0015, .0001), 0, .8)), t, a))
    return cong(T, *lop)


def vun(r, T, k, hat=.008, mu=5.0, lo=165, hi=3100, q=1.3):
    """Go gay vun: tieng on lua thua tung hat ngan, di qua nhieu tan so rieng cua go. k: giay tat dan."""
    n = mau(T); m = mau(hat); hot = loc(np.repeat(r.uniform(0, 1, n // m + 1) ** mu, m)[:n], ("lp", 900))
    l = tron(n + SR // 2); fq = np.fft.rfftfreq(l, 1 / SR); H = sum(dap_ung(fq, [("bp", g, q)]) * r.uniform(.4, 1) for g in np.exp(r.uniform(np.log(lo), np.log(hi), 26)))
    return chuan(np.fft.irfft(np.fft.rfft(on(T, r) * np.maximum(hot, 0), l) * H, l)[:n]) * tat(T, k, .002)


def nga_xuong(r, T=.5, f=75):
    """Than nguoi do xuong duong: vai, roi tay chan, vai ao co dat."""
    def cham(g):
        return cong(.3, (on(.3, r, ("lp", f * 6, .6)) * tat(.3, .04, .012), 0, 1.2), (song(truot(.3, f * 1.5, f * .8, .02)) * tat(.3, .04, .008), 0, .4), (on(.3, r, ("bp", 1300, .5)) * tat(.3, .03, .012), .005, .2 * g))
    return cong(T, (cham(1), 0, 1), (cham(.7), .10, .45), (cham(1.2), .17, .25))


def thit(r, T=.28, nang=1.0):
    """Trung thit: bup tram va tieng uot."""
    hat = np.repeat(r.uniform(0, 1, 200) ** 3, mau(T) // 200 + 1)[:mau(T)]
    return cong(T, (song(truot(T, 150 * nang, 52, .03)) * tat(T, .055), 0, 1.0), (on(T, r, ("lp", 900)) * tat(T, .03, .0006), 0, 1.1),
                (loc(on(T, r) * hat, ("bp", 1300, 1.1), ("lp", 3500)) * tat(T, .07, .004), .008, 1.7))


# ---------- Vu khi ----------
def sung(r, T, crack, body, bup, duoi, day):
    """Phat sung: no danh, than, bup tram, duoi vang ngoai pho."""
    n = on(T, r); f0, f1, kb, gb = bup; kt, gt, f_toi = duoi
    no = n * tat(T, crack, .0002) * 1.3 + loc(n, ("lp", 3200)) * tat(T, body, .0004) * 1.5
    x = manh(cong(T, (no, 0, 1), (song(truot(T, f0, f1, .04)) * tat(T, kb, .001), 0, gb)), day)
    def ham(t, f):
        g = f_toi * np.exp(-t / (T * .35)) + 260
        return 1 / (1 + 1j * f / g) ** 2
    vong_pho = loc_dong(on(T, r) * duong(T, (0, 0), (.02, 1), (T, 1)) * tat(T, kt, .01), ham)
    doi = loc(x, ("lp", 1500), ("hp", 160))
    return cong(T, (x, 0, 1), (chuan(vong_pho), 0, gt), (doi, .083 + .01 * r.random(), .16), (doi, .171 + .02 * r.random(), .09), (doi, .29, .045))


def pistol_shoot(r, i):
    x = sung(r, .9, .007 * (1 + .1 * i), .034, (190 + 9 * i, 58, .05, 1.1), (.17, .16, 2600), 3.2)
    return cong(.9, (x, 0, 1), (cach(r, 2700 + 120 * i), .045, .10), (cach(r, 2100), .085, .08))


def shotgun_shoot(r, i):
    x = sung(r, 1.0, .013, .075, (125 + 8 * i, 38, .12, 1.5), (.24, .24, 1900), 4.2)
    return cong(1.0, (x, 0, 1), (keo(r, .40), .44, .3))


def keo(r, T=.4):
    """Keo bang truot shotgun: lui, toi."""
    truot_ = lambda: quet(.11, r, (0, 1400), (.11, 3200), q=1.5) * duong(.11, (0, 0), (.05, 1), (.11, .2))
    return cong(T, (chuan(truot_()), 0, .35), (cach(r, 1250, .007), .085, 1), (cop(r, 420, .02, .1), .085, .5), (chuan(truot_()), .17, .35), (cach(r, 1650, .008), .26, 1.2), (cop(r, 520, .02, .1), .26, .6))


def pistol_reload(r, i):
    dan = quet(.16, r, (0, 2600), (.16, 1300), q=1.6) * duong(.16, (0, 0), (.04, 1), (.16, 0))
    return cong(1.2, (cach(r, 2900, .004), .06, .7), (chuan(dan), .10, .22), (cop(r, 620, .014, .1), .52, .5), (cach(r, 1900, .005), .53, 1.1), (chuan(quet(.1, r, (0, 1800), (.1, 3600))) * duong(.1, (0, 0), (.06, 1), (.1, 0)), .84, .3),
                (cach(r, 1500, .006), .90, .9), (cach(r, 2300, .007), 1.01, 1.3), (cop(r, 700, .012, .1), 1.01, .5))


def shotgun_reload(r, i):
    lop = []
    for k in range(6):  # 6 vien, khop bang dan trong GDD
        t = .06 + k * .31 + r.uniform(-.012, .012)
        lop += [(cach(r, r.uniform(1500, 1750), .004, .4), t, .55), (chuan(quet(.09, r, (0, 1100), (.09, 2300), q=1.6)) * duong(.09, (0, 0), (.05, 1), (.09, 0)), t + .02, .25), (cop(r, r.uniform(430, 480), .018, .12), t + .10, .8), (cach(r, 2100, .004), t + .105, .5)]
    return cong(2.5, *lop, (keo(r), 2.02, 1.25))


def gun_empty(r, i):
    return cong(.16, (cach(r, 3300, .003, .9), 0, 1), (cop(r, 900, .006, .06), 0, .4), (cach(r, 2500, .003), .055, .35))


def knife_swing(r, i):
    T = .2; return quet(T, r, (0, 1500), (.08, 5200 + 500 * i), (T, 2200), q=2.2) * duong(T, (0, 0), (.03, .25), (.085, 1), (.13, .35), (T, 0))


def axe_swing(r, i):
    T = .34; x = quet(T, r, (0, 420), (.17, 1900 + 200 * i), (T, 650), q=1.6) * duong(T, (0, 0), (.08, .3), (.17, 1), (.24, .35), (T, 0))
    return x * (1 + .35 * np.sin(2 * np.pi * 27 * truc(T)))


def melee_hit(r, i):
    return cong(.3, (thit(r, .3, 1 + .12 * i), 0, 1), (nut(r, .1, 5, f=(700, 1800)), .004, .45))


def bullet_hit(r, i):
    return cong(.22, (thit(r, .22, .9 + .1 * i), .002, .9), (on(.03, r, ("hp", 2200)) * tat(.03, .004, .0002), 0, .55))


# ---------- Player ----------
def footstep(r, i):
    T = .22; hat = np.repeat(r.uniform(0, 1, 150) ** 4, mau(T) // 150 + 1)[:mau(T)]
    soi = loc(on(T, r) * hat, ("bp", 2300 + 250 * i, .7))
    return cong(T, (song(truot(T, 120, 62, .015)) * tat(T, .02, .002), 0, .8), (on(T, r, ("bp", 420 + 35 * i, .8)) * tat(T, .014, .001), 0, 1.6), (soi * tat(T, .035, .006), .012, 1.9), (on(T, r, ("bp", 700, .8)) * tat(T, .012, .002), .062, .7))


def player_hurt(r, i):
    return cong(.42, (keu(r, .36, f"player_hurt_{i + 1}"), .012, 1), (thit(r, .2, .8), 0, .35))


def player_death(r, i):
    return cong(1.9, (keu(r, 1.2, "player_death"), 0, 1), (nga_xuong(r, .45, 85), .95, .8), (nga_xuong(r, .4, 100), 1.22, .5))


def player_heal(r, i):
    """Xe bang va quan bang gac."""
    T = 1.1; xe = np.repeat(r.uniform(.1, 1, 60), mau(.34) // 60 + 1)[:mau(.34)]
    xoet = loc(on(.34, r) * xe, ("hp", 1500), ("lp", 7500)) * duong(.34, (0, 0), (.05, .5), (.28, 1), (.34, 0))
    quan = lambda: quet(.2, r, (0, 900), (.1, 2100), (.2, 1100), q=.9) * duong(.2, (0, 0), (.09, 1), (.2, 0))
    return cong(T, (xoet, 0, .5), (chuan(quan()), .44, .32), (chuan(quan()), .64, .28), (chuan(quan()), .82, .22), (cop(r, 260, .012, .1), .98, .18))


# ---------- Zombie ----------
def zombie_walker_groan(r, i):
    return vang(keu(r, (1.7, 1.4, 2.1)[i], f"walker_groan_{i + 1}"), r, .5, .12, 2000)


def zombie_walker_attack(r, i):
    vung = quet(.24, r, (0, 350), (.13, 1300), (.24, 500), q=1.2) * duong(.24, (0, 0), (.13, 1), (.24, 0))
    return cong(.7, (keu(r, .6, f"walker_attack_{i + 1}"), 0, 1), (chuan(vung), .12, .3), (thit(r, .15, 1.1), .27, .3))


def zombie_walker_hurt(r, i):
    return cong(.44, (keu(r, .4, f"walker_hurt_{i + 1}"), .01, 1), (thit(r, .2), 0, .3))


def zombie_walker_death(r, i):
    return cong(1.6, (keu(r, 1.15, f"walker_death_{i + 1}", True), 0, 1), (nga_xuong(r, .5, 72 + 8 * i), .95 + .06 * i, 1.0))


def zombie_sleep(r, i):
    """Tho khi ngu, lap khit: hit vao co tieng ngay, ngung, tho ra."""
    T = 3.6; vao = duong(T, (0, 0), (.25, 0), (.75, 1), (1.2, 0), (T, 0)); ra = duong(T, (0, 0), (1.55, 0), (2.0, 1), (2.7, .5), (3.2, 0), (T, 0))
    x = giong(T, r, ((0, 61), (2, 67), (T, 61)), ((0, 547, 1870, 2300), (1.3, 547, 1870, 2300), (2.1, 740, 1500, 2300), (T, 547, 1870, 2300)), khan=.29, hoi=.9, co=.92, run=.03)
    return x * (vao * .7 * (1 + .63 * np.clip(np.sin(2 * np.pi * 42 * truc(T)), 0, 1)) + ra)


def zombie_runner_scream(r, i):
    return vang(keu(r, 1.05 + .1 * i, f"runner_scream_{i + 1}"), r, .7, .14, 3200)


def zombie_runner_attack(r, i):
    return cong(.5, (keu(r, .45, f"runner_attack_{i + 1}"), 0, 1), (chuan(quet(.18, r, (0, 700), (.08, 2300), (.18, 900))) * duong(.18, (0, 0), (.08, 1), (.18, 0)), .07, .25))


def zombie_runner_hurt(r, i):
    return cong(.36, (keu(r, .32, "runner_hurt"), .008, 1), (thit(r, .2, 1.1), 0, .28))


def zombie_runner_death(r, i):
    return cong(1.35, (keu(r, .95, "runner_death", True), 0, 1), (nga_xuong(r, .45, 90), .78, .85))


def tram(x, f=48, g=.5):
    """Them am nen rat tram bam theo do to cua tieng gam: nghe to xac."""
    b = np.maximum(loc(np.abs(x), ("lp", 9)), 0); t = np.arange(len(x)) / SR
    return x + g * chuan(b) * song(f * (1 + .06 * np.sin(2 * np.pi * 3.1 * t)))


def zombie_tank_roar(r, i):
    return vang(tram(keu(r, 2.2, "tank_roar"), 46, .35), r, 1.0, .18, 1800)


def zombie_tank_attack(r, i):
    dap = cong(.5, (song(truot(.5, 95, 34, .06)) * tat(.5, .13, .002), 0, 1.3), (on(.5, r, ("lp", 700)) * tat(.5, .05, .001), 0, 1.2), (cop(r, 95, .04, .4), 0, .8))
    return cong(1.0, (tram(keu(r, .7, "tank_attack"), 50, .3), 0, .8), (chuan(dap), .46, 1.1))


def zombie_tank_step(r, i):
    T = .5; return cong(T, (song(truot(T, 82 + 6 * i, 33, .05)) * tat(T, .11, .004), 0, 1.4), (on(T, r, ("lp", 420)) * tat(T, .05, .003), 0, 1.1), (loc(on(T, r), ("bp", 1700, .7)) * tat(T, .07, .012), .02, .28))


def zombie_tank_hurt(r, i):
    return cong(.55, (tram(keu(r, .5, "tank_hurt"), 52, .25), .008, 1), (thit(r, .25, .7), 0, .3))


def zombie_tank_death(r, i):
    do = cong(1.2, (song(truot(1.2, 78, 27, .1)) * tat(1.2, .26, .004), 0, 1.6), (on(1.2, r, ("lp", 500)) * tat(1.2, .13, .004), 0, 1.3), (nut(r, .9, 12, f=(250, 1200)), .03, .3))
    return cong(2.9, (tram(keu(r, 1.9, "tank_death", True), 44, .35), 0, .9), (chuan(do), 1.6, 1.2))


# ---------- Wall, trap, xay ----------
def wall_wood_hit(r, i):
    f = (112, 128, 98)[i]
    return cong(.5, (cop(r, f, .035, .45), 0, 1), (cop(r, f * 1.9, .02, .2), .013, .3), (on(.2, r, ("lp", 500)) * tat(.2, .03, .001), 0, .6), (cop(r, f * 2.6, .014, .12), .075, .16))


def wall_wood_crack(r, i):
    return cong(.9, (cop(r, 130, .03, .3), 0, .7), (on(.3, r, ("lp", 3500)) * tat(.3, .03, .001), 0, .5), (vun(r, .8, .10), .004, 1.8), (vun(r, .35, .06, lo=300), .5, .5))


def wall_wood_break(r, i):
    tam = [(cop(r, r.uniform(95, 260), r.uniform(.015, .035), .4), .05 + 1.2 * r.beta(1.2, 2.4), r.uniform(.3, .8)) for _ in range(12)]
    x = cong(2.0, (on(1.2, r, ("lp", 4700)) * tat(1.2, .19, .001), 0, .45), (vun(r, 2.0, .23), 0, 2.2), (vun(r, 1.8, .45), .12, .8), (song(truot(1, 98, 34, .09)) * tat(1, .12, .002), 0, .5), *tam)
    return manh(x / 2.4, 1.5)


def wall_wood_repair(r, i):
    """Ba nhat bua dong dinh."""
    def bua(k):
        return cong(.3, (cach(r, 1290 * (1 + .04 * k), .0038), 0, 1.4), (cop(r, 91 * (1 + .05 * k), .023), 0, 1), (on(.04, r, ("hp", 1230)) * tat(.04, .004, .0002), 0, .28))
    return vang(cong(1.1, (bua(0), 0, .8), (bua(1), .31, .9), (bua(2), .62, 1.1)), r, .24, .1, 3500)


def build_place(r, i):
    return cong(.6, (cop(r, 105, .035, .5), 0, 1.2), (on(.4, r, ("lp", 600)) * tat(.4, .05, .002), 0, .7), (cop(r, 190, .025, .3), .09, .5), (nut(r, .3, 5), .03, .3))


def trap_spike_hit(r, i):
    return cong(.55, (quet(.12, r, (0, 2500), (.12, 6500), q=3) * duong(.12, (0, 0), (.07, 1), (.12, 0)), 0, .35), (go(.3, r, 1750, .03, KIM), .06, .25), (thit(r, .35, 1.0), .065, 1.2), (cop(r, 230, .03, .2), .07, .4))


def trap_bear_snap(r, i):
    T = 1.1; xich = [(cach(r, r.uniform(2300, 4200), .007, .3), .16 + .5 * r.beta(1.2, 2), r.uniform(.05, .22)) for _ in range(14)]
    return cong(T, (go_dac(r, T, 520, .035, 26, 8000), 0, 1.2), (go(T, r, 1130, .05, KIM), 0, .16), (on(.1, r, ("hp", 900)) * tat(.1, .005, .0002), 0, 1.6), (song(truot(.3, 210, 80, .02)) * tat(.3, .04, .001), 0, .9), (cach(r, 1900, .010), .028, .8), (thit(r, .3), .02, .5), *xich)


# ---------- Luc loot ----------
def container_search(r, i):
    """Luc do, lap khit trong luc giu E."""
    T = 2.4; n = mau(T); y = np.zeros(n)
    def them(x, t, g):
        np.add.at(y, (mau(t) + np.arange(len(x))) % n, g * x)
    for k in range(9):
        d = r.uniform(.16, .34); them(chuan(quet(d, r, (0, r.uniform(700, 1300)), (d * .5, r.uniform(1800, 3600)), (d, r.uniform(800, 1500)), q=.8)) * duong(d, (0, 0), (d * .4, 1), (d, 0)), k * T / 9 + r.uniform(-.05, .05), r.uniform(.25, .5))
    for _ in range(7):
        them(cach(r, r.uniform(1300, 3600), .005, .3) if r.random() < .55 else cop(r, r.uniform(260, 520), .018, .15), r.uniform(0, T), r.uniform(.12, .4))
    return y


def ken_ket(r, T):
    """Ban le go kho, keo ket va lao xao."""
    return chuan(vun(r, T, 9, .004, 5.3, 390, 2850, 8.9)) * duong(T, (0, 0), (T * .2, .7), (T * .7, 1), (T, 0))


def container_open(r, i):
    return vang(cong(.85, (cach(r, 1500, .005), 0, .35), (cop(r, 190, .02, .2), .02, .6), (ken_ket(r, .4), .10, .55), (cop(r, 140, .03, .3), .52, .5)), r, .25, .09, 3500)


def container_locked(r, i):
    """Giat hai lan ma khong mo duoc."""
    def giat(g):
        return cong(.2, (cach(r, r.uniform(1100, 1500), .005), 0, .7), (cop(r, 200, .02, .2), .004, .8), (vun(r, .12, .03, lo=900, hi=5000), .01, .35))
    return vang(cong(.6, *[(giat(g), t, g) for t, g in ((0, .9), (.085, .6), (.24, 1), (.325, .7))]), r, .3, .15, 3500)


def door_open(r, i):
    return vang(cong(1.35, (cach(r, 1150, .006), 0, .31), (cop(r, 163, .02, .2), .03, .6), (cop(r, 195, .02, .2), .10, .4), (ken_ket(r, .75), .16, .63), (cop(r, 121, .035, .4), .87, .45)), r, .25, .09, 3500)


def item_pickup(r, i):
    sot = quet(.13, r, (0, 1200), (.05, 3400), (.13, 1500), q=1) * duong(.13, (0, 0), (.04, 1), (.13, 0))
    t = truc(.3); not_ = lambda f: (np.sin(2 * np.pi * f * t) + .35 * np.sin(4 * np.pi * f * t) * np.exp(-t / .03)) * np.exp(-t / .07) * np.minimum(t / .002, 1)
    return cong(.42, (chuan(sot), 0, .45), (not_(587.3), .03, .5), (not_(880), .10, .6))


def loot_tick(r, i):
    return cong(.12, (go(.1, r, 1900, .008, GO, .005), 0, 1), (on(.02, r, ("hp", 3000)) * tat(.02, .001, .0001), 0, .5))


def loot_time_up(r, i):
    """Chuong bao het gio."""
    T = 1.5; bua = r.uniform(.7, 1, 40); y = np.zeros(mau(T))
    for k in range(20):
        x = go(.4, np.random.default_rng(7), 1480, .11, (1, 2.01, 2.74, 3.9, 5.2), .004); j = mau(k * .052); n = min(len(x), len(y) - j); y[j:j + n] += x[:n] * bua[k]
    return y


# ---------- Xe va radio: dem 10 va cac cau radio trong kich ban Town 1 ----------
def may_no(r, T, cao, mieng, khan, hoi, co, run, ep, giu=(), vong=False):
    """May xe: dung lai ham giong, xung cua day thanh lam tieng no trong xi lanh, khoang mieng lam ong xa."""
    return manh(giong(T, r, cao, ((0, *mieng, 2300), (T, *mieng, 2300)), khan=khan, hoi=hoi, co=co, run=run, giu=giu, vong=vong), ep)


def car_start(r, i):
    """De may: bo de quay, may bat lua, vot ga roi xuong deu."""
    de = truc(1.3); nhip = np.sin(2 * np.pi * 5.4 * de)
    quay = (.55 + .45 * nhip) * (loc(2 * (np.cumsum(181 * (1 + .12 * nhip)) / SR % 1) - 1, ("bp", 1022, .6)) + .52 * on(1.3, r, ("bp", 2044, .7)))
    no = may_no(r, 2.2, ((0, 50), (.35, 175), (.8, 150), (2.2, 105)), (422, 613), .64, .48, .89, .035, .6, ((0, 0), (.12, .9), (.4, 1), (1.6, .75), (2.2, 0)))
    return cong(3.4, (cach(r, 1700, .006), 0, .4), (chuan(quay) * duong(1.3, (0, 0), (.05, 1), (1.2, 1), (1.3, 0)), .08, .9), (no, 1.2, 1))


def car_engine(r, i):
    return may_no(r, 3.0, ((0, 105), (3, 105)), (365, 1377), .74, .59, .76, .028, 2.3, vong=True)


def radio_static(r, i):
    """Tieng re cua radio, lap khit: on o dai giua, tieng no lach tach, tieng rit nhe troi len xuong."""
    T = 4.0; n = mau(T); tach = np.zeros(n); tach[r.integers(0, n, 773)] = r.uniform(-1, 1, 773)
    x = chuan(on(T, r, ("hp", 370), ("lp", 4230), ("pk", 1390, 1.1, 14.8), vong=True)) + 2.6 * loc(tach, ("bp", 1390, 1), vong=True)
    rit = 2460 * (1 + .1 * np.sin(2 * np.pi * truc(T) / T)); rit *= round(rit.sum() / SR) * SR / rit.sum()
    return manh(x + .035 * loc(np.sign(song(np.full(n, 100.0))), ("lp", 900), vong=True) + .1 * song(rit), 2.7)


def radio_press(r, i):
    """Bam may roi tha: mot tieng tach va mot nhip re ngan."""
    return cong(.42, (cach(r, 1900, .005), 0, .9), (on(.24, r, ("hp", 600), ("lp", 3200)) * duong(.24, (0, 0), (.01, 1), (.2, .8), (.24, 0)), .03, .4), (cach(r, 1500, .005), .29, .7))


# ---------- Giao dien va trang thai ----------
def ui_click(r, i):
    return cong(.09, (go(.08, r, 820, .007, GO, .005), 0, 1), (on(.02, r, ("bp", 2600, 1)) * tat(.02, .002, .0003), 0, .5))


def phim(T, f, k, tron=.25):
    t = truc(T); return (np.sin(2 * np.pi * f * t) + tron * np.sin(4 * np.pi * f * t) + tron * .5 * np.sin(6.01 * np.pi * f * t) * np.exp(-t / (k * .4))) * np.exp(-t / k) * np.minimum(t / .003, 1)


def ui_confirm(r, i):
    return cong(.4, (ui_click(r, 0), 0, .5), (phim(.36, 440, .06), .01, .5), (phim(.32, 587.3, .09), .075, .6))


def ui_denied(r, i):
    b = lambda: loc(np.sign(song(np.full(mau(.1), 116.5))) * duong(.1, (0, 0), (.006, 1), (.075, .8), (.1, 0)), ("lp", 900))
    return cong(.3, (b(), 0, .8), (b(), .13, .8))


def quest_done(r, i):
    return vang(cong(1.9, *[(phim(1.5, f, .42, .3), t, g) for f, t, g in ((293.7, 0, .5), (349.2, .11, .5), (440, .22, .55), (587.3, .36, .7), (880, .36, .18))]), r, 1.2, .25)


def dusk_warning(r, i):
    """Coi bao dong xa cuoi pho: het gio ban ngay."""
    T = 5.0; f = duong(T, (0, 150), (1.5, 415), (2.9, 430), (5, 170)); x = np.sign(song(f)) * .4 + 2 * (np.cumsum(f * 1.004) / SR % 1) - 1
    return vang(loc(x, ("lp", 1500), ("hp", 220), ("pk", 700, 1, 5)) * duong(T, (0, 0), (.9, .8), (3, 1), (5, 0)), r, 2.2, .55, 1500)


def night_win(r, i):
    """Binh minh: hop am tu toi sang sang (Dm, Bb, D)."""
    lop = [(phim(3.8, f, 1.0, .35), t + k * .05, .3) for t, hop in ((0, (146.8, 220, 293.7, 349.2)), (.9, (116.5, 233.1, 293.7, 349.2)), (1.8, (146.8, 220, 293.7, 370, 440, 587.3))) for k, f in enumerate(hop)]
    return vang(cong(4.6, *lop) * duong(4.6, (0, 1), (3.4, 1), (4.6, 0)), r, 1.8, .35)


def game_over(r, i):
    T = 4.8; n = lambda f: (2 * (np.cumsum(np.full(mau(T), f)) / SR % 1) - 1) + (2 * (np.cumsum(np.full(mau(T), f * 1.007)) / SR % 1) - 1)
    day = loc(sum(n(f) for f in (73.4, 87.3, 110, 155.6)), ("lp", 520, .8)) * duong(T, (0, 0), (.08, 1), (2.2, .6), (T, 0))
    dap = song(truot(T, 110, 36, .08)) * tat(T, .5, .003)
    chuong = [(phim(2.6, f, .7, .5), t, .55) for f, t in ((440, .25), (415.3, .95), (349.2, 1.65), (293.7, 2.35))]
    return vang(cong(T, (chuan(day), 0, .7), (dap, 0, .9), *chuong) * duong(T, (0, 1), (3.6, 1), (T, 0)), r, 2.0, .4, 2200)


# (thu muc, ten, so bien the, do to dB, lap, nhan hien tren trang, khi nao dung)
BANG = [
    ("Weapons", "pistol_shoot", 3, -14, 0, "Pistol bắn", ""),
    ("Weapons", "pistol_reload", 1, -24, 0, "Pistol nạp đạn", "dài 1,2 giây, bằng thời gian nạp trong GDD"),
    ("Weapons", "shotgun_shoot", 2, -11.5, 0, "Shotgun bắn", "có sẵn tiếng lên đạn, dài 1 giây"),
    ("Weapons", "shotgun_reload", 1, -23, 0, "Shotgun nạp đạn", "6 viên, dài 2,5 giây"),
    ("Weapons", "gun_empty", 1, -28, 0, "Hết đạn", "bấm bắn khi băng rỗng"),
    ("Weapons", "knife_swing", 2, -27, 0, "Vung dao", ""),
    ("Weapons", "axe_swing", 2, -25, 0, "Vung rìu", "dùng được cho gậy"),
    ("Weapons", "melee_hit", 3, -20, 0, "Đánh trúng", "dao, rìu, gậy trúng zombie"),
    ("Weapons", "bullet_hit", 3, -23, 0, "Đạn trúng", "đạn trúng zombie"),
    ("Player", "footstep", 4, -32, 0, "Bước chân", "đi trên phố và trong nhà"),
    ("Player", "player_hurt", 2, -21, 0, "Player trúng đòn", ""),
    ("Player", "player_death", 1, -20, 0, "Player chết", ""),
    ("Player", "player_heal", 1, -28, 0, "Băng bó", "dùng băng gạc hoặc medkit"),
    ("Zombies", "zombie_walker_groan", 3, -26, 0, "Walker rên", "phát thỉnh thoảng"),
    ("Zombies", "zombie_walker_attack", 2, -22, 0, "Walker đánh", ""),
    ("Zombies", "zombie_walker_hurt", 2, -24, 0, "Walker trúng đòn", ""),
    ("Zombies", "zombie_walker_death", 2, -22, 0, "Walker chết", ""),
    ("Zombies", "zombie_sleep", 1, -34, 1, "Zombie ngủ", "trong nhà ban ngày, lặp"),
    ("Zombies", "zombie_runner_scream", 2, -21, 0, "Runner hét", "lúc xuất hiện"),
    ("Zombies", "zombie_runner_attack", 2, -22, 0, "Runner đánh", ""),
    ("Zombies", "zombie_runner_hurt", 1, -23, 0, "Runner trúng đòn", ""),
    ("Zombies", "zombie_runner_death", 1, -22, 0, "Runner chết", ""),
    ("Zombies", "zombie_tank_roar", 1, -16, 0, "Tank gầm", "lúc xuất hiện"),
    ("Zombies", "zombie_tank_attack", 1, -16, 0, "Tank đánh", "đánh player hoặc wall"),
    ("Zombies", "zombie_tank_step", 2, -23, 0, "Tank bước", ""),
    ("Zombies", "zombie_tank_hurt", 1, -21, 0, "Tank trúng đòn", ""),
    ("Zombies", "zombie_tank_death", 1, -16, 0, "Tank chết", ""),
    ("Building", "wall_wood_hit", 3, -20, 0, "Wall bị đánh", ""),
    ("Building", "wall_wood_crack", 1, -19, 0, "Wall nứt", "khi đổi sang hình nứt hoặc sắp sập"),
    ("Building", "wall_wood_break", 1, -13, 0, "Wall sập", "khi HP về 0"),
    ("Building", "wall_wood_repair", 1, -23, 0, "Sửa wall", "ba nhát búa"),
    ("Building", "build_place", 1, -22, 0, "Đặt công trình", "wall mới hoặc trap"),
    ("Building", "trap_spike_hit", 1, -21, 0, "Spike đâm", ""),
    ("Building", "trap_bear_snap", 1, -17, 0, "Bear trap sập", ""),
    ("Loot", "container_search", 1, -31, 1, "Lục đồ", "trong lúc giữ E, lặp"),
    ("Loot", "container_open", 1, -25, 0, "Mở container", ""),
    ("Loot", "container_locked", 1, -26, 0, "Container bị khóa", "container hiếm"),
    ("Loot", "door_open", 1, -24, 0, "Mở cửa tòa nhà", ""),
    ("Loot", "item_pickup", 1, -27, 0, "Nhặt đồ", ""),
    ("Loot", "loot_tick", 1, -31, 0, "Đồng hồ loot", "mỗi giây khi gần hết giờ"),
    ("Loot", "loot_time_up", 1, -21, 0, "Hết giờ loot", ""),
    ("Story", "car_start", 1, -17, 0, "Nổ máy xe", "đêm 10 trong kịch bản"),
    ("Story", "car_engine", 1, -24, 1, "Máy xe chạy", "lúc xe kéo rào, lặp"),
    ("Story", "radio_static", 1, -32, 1, "Radio rè", "nền cho các câu của Vy, lặp"),
    ("Story", "radio_press", 1, -26, 0, "Bấm máy radio", ""),
    ("UI", "ui_click", 1, -31, 0, "Bấm nút", ""),
    ("UI", "ui_confirm", 1, -28, 0, "Đồng ý", "xác nhận trừ AP"),
    ("UI", "ui_denied", 1, -29, 0, "Không được", "thiếu AP hoặc vật liệu"),
    ("UI", "quest_done", 1, -24, 0, "Xong một bước quest", ""),
    ("UI", "dusk_warning", 1, -24, 0, "Hoàng hôn", "còi báo khi AP về 0"),
    ("UI", "night_win", 1, -22, 0, "Qua đêm", "mở màn hình kết toán"),
    ("UI", "game_over", 1, -20, 0, "Thua", "player chết"),
]

# Hat giong ngau nhien cua tung file: thu 20 hat, giu hat nghe ro nhat. File khong co o day dung hat 0.
HAT = {
    "pistol_shoot_1": 12, "pistol_shoot_2": 7, "pistol_shoot_3": 6, "pistol_reload": 17, "shotgun_shoot_1": 16, "shotgun_shoot_2": 13, "shotgun_reload": 17,
    "gun_empty": 18, "knife_swing_1": 12, "knife_swing_2": 8, "axe_swing_1": 15, "melee_hit_1": 18, "melee_hit_2": 11, "melee_hit_3": 9, "bullet_hit_1": 10,
    "bullet_hit_2": 19, "bullet_hit_3": 11, "footstep_1": 4, "footstep_2": 10, "footstep_3": 19, "footstep_4": 17, "player_hurt_1": 3, "player_hurt_2": 13,
    "player_death": 11, "zombie_walker_groan_1": 5, "zombie_walker_groan_2": 13, "zombie_walker_groan_3": 17, "zombie_walker_attack_1": 18, "zombie_walker_attack_2": 11,
    "zombie_walker_hurt_1": 9, "zombie_walker_hurt_2": 12, "zombie_walker_death_1": 14, "zombie_walker_death_2": 19, "zombie_sleep": 11, "zombie_runner_scream_1": 4,
    "zombie_runner_scream_2": 17, "zombie_runner_attack_1": 19, "zombie_runner_attack_2": 16, "zombie_runner_hurt": 9, "zombie_runner_death": 10,
    "zombie_tank_attack": 11, "zombie_tank_hurt": 16, "zombie_tank_death": 9, "wall_wood_hit_1": 5, "wall_wood_hit_2": 16, "wall_wood_hit_3": 8, "wall_wood_crack": 13,
    "wall_wood_break": 24, "wall_wood_repair": 9, "build_place": 9, "trap_spike_hit": 15, "container_locked": 13,
    "car_start": 6, "car_engine": 2, "radio_static": 8, "radio_press": 7,
}


def tat_ca():
    """(thu muc, ten file, lap, mang am) cua moi tieng dong, da can do to."""
    for tm, ten, n, muc, lap, *_ in BANG:
        for i in range(n):
            k = f"{ten}_{i + 1}" if n > 1 else ten
            x = globals()[ten](ngau_nhien(f"{k}#{HAT[k]}" if k in HAT else k), i)
            yield tm, k, lap, dat_do_to(x if lap else vuot_mep(x), muc)
