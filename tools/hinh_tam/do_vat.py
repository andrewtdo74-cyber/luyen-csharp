"""Moi hinh khong phai nhan vat: sung, cong trinh, pho, nen, noi that, icon, UI, hieu ung.
Moi ham ve tra ve danh sach khung; bang CAC_HINH o cuoi file ghi thu muc, ten, diem neo (pivot) va cach nhap vao Unity."""
import math, random
import numpy as np
from ve import Hinh, chu, xoay
from nhan_vat import VU_KHI, ve_vu_khi, ve as ve_nguoi, NGUOI


def ngau(h, hat=1):
    return np.random.default_rng(hat).random((h.h, h.w))


def cham(h, x, y, w, ha, ten, muc, ti_le, hat=1):
    """Rac cac cham mau de be mat bot phang."""
    m = (ngau(h, hat) < ti_le) & (h.X > x) & (h.X < x + w) & (h.Y > y) & (h.Y < y + ha)
    h.to(m, ten, muc)


# ---------- vu khi roi ----------
def sung_roi(ten):
    h = Hinh(48, 24); ve_vu_khi(h, ten, 16, 12); return [h.vien()]


# ---------- cong trinh ----------
def wall(kl):
    ra = []
    for muc in range(4):
        h = Hinh(64, 96); rnd = random.Random(7)
        if muc == 3:  # da sap
            for i in range(9):
                a = rnd.uniform(-35, 35); x, y = rnd.randint(12, 52), 92 - rnd.randint(0, 9); d = xoay(rnd.randint(6, 12), 0, a)
                h.que(x - d[0], y - d[1], x + d[0], y + d[1], 3, "kim_loai" if kl and i % 2 else "go")
            ra.append(h.vien()); continue
        cot = "thep_toi" if kl else "go"
        for x in (10, 47):
            h.hop(x, 2 + muc * 3, 8, 94 - muc * 3, cot)
        for i in range(7):
            y = 6 + i * 13; mat = (muc == 1 and i == 1) or (muc == 2 and i in (0, 1, 4))
            if kl:
                if muc == 2 and i in (1, 2):
                    continue
                h.hop(5, y, 54, 14, "kim_loai")
                for x in (8, 54):
                    h.o(x, y + 3, 2, 2, "kim_loai", 0); h.o(x, y + 9, 2, 2, "kim_loai", 0)
                for x in range(14, 52, 6):
                    h.o(x, y + 2, 2, 10, "kim_loai", 0)
            elif mat:
                h.hop(4, y, rnd.randint(14, 20), 12, "go"); h.hop(46, y + 1, 14, 11, "go")
            else:
                lech = rnd.choice((0, 1, 2)); h.hop(3 + lech, y, 58 - lech, 12, "go")
                h.o(8 + i * 3, y + 4, 22, 1, "go", 0); h.o(34, y + 7, 16, 1, "go", 0)
                for x in (13, 50):
                    h.o(x, y + 5, 2, 2, "thep_toi", 1)
        for j in range(muc * 3):  # vet nut
            x, y = rnd.randint(16, 44), rnd.randint(14, 82)
            for _ in range(5):
                x2, y2 = x + rnd.randint(-5, 5), y + rnd.randint(2, 5); m = h.a[..., 3] > 0
                dx, dy = x2 - x, y2 - y; t = np.clip(((h.X - x) * dx + (h.Y - y) * dy) / (dx * dx + dy * dy), 0, 1)
                h.to(m & ((h.X - x - t * dx) ** 2 + (h.Y - y - t * dy) ** 2 < .7), "vien"); x, y = x2, y2
        ra.append(h.vien())
    return ra


def spike():
    ra = []
    for mon in (0, 1):
        h = Hinh(64, 32)
        for i in range(6):
            x = 9 + i * 9; cao = (22, 19)[i % 2]
            if mon and i in (1, 4):
                cao = 9
            h.que(x, 27, x + 3, 28 - cao, 2.6, "go", .6)
            if mon and cao > 10:
                h.to((h.Y < 14) & (h.a[..., 3] > 0) & (abs(h.X - x - 3) < 4), "mau", 1)
        h.hop(3, 25, 58, 7, "go"); ra.append(h.vien())
    return ra


def bear():
    ra = []
    for sap in (0, 1):
        h = Hinh(48, 32)
        h.hop(6, 27, 36, 5, "thep_toi"); h.que(24, 26, 24, 27, 3, "ri")
        for d in (-1, 1):
            if sap:
                ds = [(24 + d * 13, 27), (24 + d * 11, 17), (24 + d * 2, 9)]
            else:
                ds = [(24 + d * 7, 26), (24 + d * 14, 23), (24 + d * 20, 16)]
            for a, b in zip(ds, ds[1:]):
                h.que(*a, *b, 1.6, "kim_loai")
            for k in range(4):
                t = k / 3; a, b = ds[1], ds[2]; x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
                h.que(x, y, x - d * 4, y - (0 if sap else 3), 1.2, "kim_loai", .5)
        ra.append(h.vien())
    return ra


def o_xay():
    ra = []
    for ten in ("xanh_la", "do"):
        h = Hinh(64, 96); m = (h.X < 2) | (h.X > 62) | (h.Y < 2) | (h.Y > 94)
        h.to(m & (((h.X + h.Y) // 6) % 2 == 0), ten, 2); ra.append(h)
    return ra


# ---------- pho ----------
def dat(loai):
    h = Hinh(64, 64)
    if loai == "top":
        h.o(0, 0, 64, 64, "duong"); h.o(0, 0, 64, 20, "be_tong"); h.o(0, 0, 64, 2, "be_tong", 2); h.o(0, 14, 64, 6, "be_tong", 0); h.o(0, 20, 64, 2, "vien")
        for x in (0, 32):
            h.o(x, 2, 1, 12, "be_tong", 0)
        cham(h, 0, 3, 64, 10, "be_tong", 0, .03); cham(h, 0, 23, 64, 41, "duong", 0, .05, 2); cham(h, 0, 23, 64, 41, "duong", 2, .03, 3)
    else:
        h.o(0, 0, 64, 64, "duong"); cham(h, 0, 0, 64, 64, "duong", 0, .05, 4); cham(h, 0, 0, 64, 64, "duong", 2, .03, 5)
        if loai == "line":
            h.o(10, 28, 44, 5, "mu_vang"); cham(h, 10, 28, 44, 5, "duong", 1, .15, 6)
    return [h]


def cua(h, x, y, ten="go", kinh=True):
    h.hop(x - 3, y - 3, 46, 63, "be_tong"); h.hop(x, y, 40, 60, ten); h.o(x + 19, y + 1, 1, 58, "vien")
    for i in (0, 1):
        if kinh:
            h.hop(x + 4 + i * 18, y + 5, 14, 26, "kinh"); h.o(x + 7 + i * 18, y + 8, 2, 14, "kinh", 2)
        h.o(x + 16 + i * 6, y + 36, 2, 6, "dong", 2)


def cua_so(h, x, y, w, ha, dong=False, khung="trang"):
    h.hop(x, y, w, ha, khung); h.hop(x + 2, y + 2, w - 4, ha - 4, "kinh")
    for i in range(3):
        m = (abs((h.X - x) + (h.Y - y) - w * .5 - i * 3) < 1) & (h.X > x + 4) & (h.X < x + w - 4) & (h.Y > y + 4) & (h.Y < y + ha - 4)
        h.to(m, "kinh", 2)
    if dong:
        for k in (.18, .5, .8):
            h.hop(x - 3, y + int(ha * k) - 3, w + 6, 8, "go")
    else:
        h.o(x + w // 2 - 1, y + 2, 2, ha - 4, khung, 0)


def tuong(h, x, y, w, ha, ten, kieu):
    h.hop(x, y, w, ha, ten)
    if kieu == "gach":
        for j in range(y + 5, y + ha - 2, 5):
            h.o(x + 1, j, w - 2, 1, ten, 0)
            for i in range(x + 5 + (j // 5 % 2) * 5, x + w - 2, 10):
                h.o(i, j + 1, 1, 4, ten, 0)
    elif kieu == "van":
        for j in range(y + 7, y + ha - 2, 7):
            h.o(x + 1, j, w - 2, 1, ten, 0)
    cham(h, x + 2, y + 2, w - 4, ha - 4, ten, 2 if kieu == "vua" else 0, .03, x + ha)


def bien(h, x, y, w, s, nen, chu_mau="trang", z=2):
    h.hop(x, y, w, 7 * z + 8, nen); chu(h, x + w // 2, y + 4, s, chu_mau, 2, z, True)


# Dau cong y te dung mau xanh la: chu thap do nen trang la bieu tuong duoc luat quoc te bao ho.
def nha(ten):
    """Mat tien 256x192, cua luon o giua (x 108-148) de dat vao slot nao cung khop."""
    h = Hinh(256, 192); D = 132
    if ten == "supermarket":
        tuong(h, 4, 52, 248, 140, "vua", "vua"); h.hop(0, 46, 256, 10, "be_tong")
        for x in (14, 60, 164, 210):
            cua_so(h, x, 118, 34, 50, x == 210)
        for i in range(16):
            h.o(i * 16, 100, 16, 12, "xanh_la" if i % 2 else "trang", 1); h.o(i * 16, 112, 16, 2, "vien")
        h.o(0, 99, 256, 1, "vien"); bien(h, 34, 62, 188, "SUPERMARKET", "xanh_la")
    elif ten == "church":
        tuong(h, 30, 90, 196, 102, "trang", "van"); h.da_giac([(20, 92), (128, 40), (236, 92)], "thep_toi"); h.da_giac([(40, 90), (128, 48), (216, 90)], "trang")
        tuong(h, 100, 34, 56, 92, "trang", "van"); h.da_giac([(94, 36), (128, 8), (162, 36)], "thep_toi")
        h.o(126, 0, 4, 18, "go"); h.o(121, 4, 14, 4, "go")
        h.tron(128, 58, 12, 12, "thep_toi"); h.tron(128, 58, 10, 10, "xanh"); h.o(127, 48, 2, 20, "thep_toi"); h.o(118, 57, 20, 2, "thep_toi")
        for x in (44, 72, 166, 194):
            h.tron(x + 9, 122, 9, 9, "xanh"); h.hop(x, 120, 18, 40, "xanh"); h.o(x + 8, 114, 2, 45, "thep_toi"); h.o(x + 1, 138, 16, 2, "thep_toi"); h.o(x + 3, 124, 4, 10, "mu_vang", 2)
        chu(h, 128, 106, "CHURCH", "thep_toi", 0, 1, True)
    elif ten == "hardware":
        tuong(h, 4, 58, 248, 134, "gach", "gach"); h.hop(0, 50, 256, 12, "go"); bien(h, 52, 70, 152, "HARDWARE", "ao_tho")
        cua_so(h, 16, 112, 74, 54); cua_so(h, 166, 112, 74, 54, True)
        for i, x in enumerate((26, 42, 58, 72)):
            h.que(x, 160, x + 2, 134, 1.4, "go"); h.que(x, 134, x + 6, 134, 2.2, "kim_loai")
        for i in range(4):
            h.hop(206 + i * 2, 186 - i * 6, 44 - i * 4, 6, "go")
    elif ten == "gas":
        tuong(h, 88, 72, 164, 120, "trang", "van"); h.hop(84, 64, 172, 12, "do"); bien(h, 172, 84, 64, "GAS", "do")
        cua_so(h, 166, 118, 74, 46, True); h.hop(0, 44, 104, 20, "do"); h.o(1, 52, 102, 4, "trang", 2); h.hop(12, 63, 7, 129, "kim_loai"); h.hop(84, 63, 7, 129, "kim_loai")
        for x in (28, 56):
            h.hop(x, 138, 20, 54, "do"); h.hop(x + 3, 143, 14, 12, "trang"); h.o(x + 5, 147, 10, 1, "vien"); h.o(x + 5, 150, 7, 1, "vien"); h.que(x + 21, 152, x + 21, 176, .9, "thep_toi"); h.que(x + 18, 150, x + 21, 152, 1.2, "thep_toi")
    elif ten == "gun":
        tuong(h, 4, 60, 248, 132, "be_tong", "gach"); h.hop(0, 52, 256, 12, "thep_toi"); bien(h, 80, 70, 96, "GUNS", "thep_toi", "mu_vang")
        for x in (16, 168):
            cua_so(h, x, 112, 72, 50, khung="thep_toi")
            for i in range(x + 6, x + 70, 8):
                h.o(i, 114, 2, 46, "thep_toi", 2)
        ve_vu_khi(h, "rifle", 30, 86, 0, 1.4); ve_vu_khi(h, "shotgun", 206, 86, 0, 1.4)
    elif ten == "hospital":
        tuong(h, 4, 44, 248, 148, "trang", "vua"); h.hop(0, 38, 256, 10, "xanh"); bien(h, 60, 54, 136, "HOSPITAL", "xanh")
        for x in (14, 218):
            h.hop(x, 52, 24, 24, "trang"); h.o(x + 9, 55, 6, 18, "xanh_la"); h.o(x + 3, 61, 18, 6, "xanh_la")
        for x in (14, 60, 164, 210):
            cua_so(h, x, 86, 32, 28, x == 60); cua_so(h, x, 134, 32, 34, x == 164)
        h.hop(96, 112, 64, 10, "do")
    elif ten == "police":
        tuong(h, 4, 48, 248, 144, "gan_ngay", "gach"); h.hop(0, 40, 256, 12, "be_tong"); bien(h, 76, 58, 104, "POLICE", "ao_canh")
        for x in (92, 146):
            h.hop(x, 86, 18, 34, "be_tong")
        h.hop(86, 82, 84, 9, "trang"); h.tron(52, 72, 11, 11, "dong"); h.tron(52, 72, 6, 6, "ao_canh"); h.tron(204, 72, 11, 11, "dong"); h.tron(204, 72, 6, 6, "ao_canh")
        for x in (18, 60, 164, 206):
            cua_so(h, x, 116, 30, 46, khung="thep_toi")
            for i in range(x + 6, x + 28, 6):
                h.o(i, 118, 1, 42, "thep_toi", 2)
    elif ten == "base":
        tuong(h, 14, 82, 228, 110, "go", "van"); h.da_giac([(2, 86), (46, 38), (210, 38), (254, 86)], "ri")
        for j in range(46, 86, 8):
            m = (h.Y > j) & (h.Y < j + 1.1) & (h.a[..., 3] > 0); h.to(m, "ri", 0)
        h.hop(188, 20, 20, 36, "gach"); cua_so(h, 30, 110, 54, 44, True); cua_so(h, 172, 110, 54, 44, True)
        h.hop(98, 56, 60, 22, "go"); chu(h, 128, 60, "HOME", "mu_vang", 2, 2, True)
        for i in range(5):
            h.que(174 + i * 13, 186, 182 + i * 13, 186, 5, "vua")
        for i in range(4):
            h.que(181 + i * 13, 177, 188 + i * 13, 177, 5, "vua")
    if ten != "hospital":
        cua(h, 108, D, "go" if ten in ("church", "hardware", "base") else "thep_toi", ten != "church")
    else:
        cua(h, 108, D, "kim_loai")
    return [h.vien()]


def den():
    h = Hinh(48, 144); h.hop(8, 134, 14, 10, "thep_toi"); h.que(15, 135, 15, 12, 1.8, "thep_toi"); h.que(15, 11, 34, 8, 1.6, "thep_toi"); h.que(33, 10, 42, 11, 2.6, "thep_toi"); h.o(33, 13, 9, 2, "lua", 2); return [h.vien()]


def xe():
    ra = []
    for mo in (0, 1):
        h = Hinh(128, 64); x = lambda ds: h.da_giac(ds, "xanh")
        x([(34, 34), (46, 16), (88, 16), (102, 34)]); h.da_giac([(39, 33), (48, 19), (66, 19), (66, 33)], "kinh"); h.da_giac([(70, 33), (70, 19), (86, 19), (96, 33)], "kinh"); h.da_giac([(44, 33), (54, 19), (58, 19), (48, 33)], "kinh", 2)
        h.hop(8, 32, 112, 22, "xanh"); h.o(10, 46, 108, 2, "xanh", 0); h.o(67, 34, 1, 18, "vien"); h.o(72, 38, 6, 2, "thep_toi")
        h.o(116, 37, 4, 5, "lua", 2); h.o(8, 37, 3, 6, "do"); cham(h, 10, 34, 106, 18, "ri", 1, .06, 3)
        if mo:
            h.que(14, 32, 4, 14, 2.4, "xanh"); h.o(12, 31, 18, 3, "vien")
        for a in (30, 98):
            h.tron(a, 54, 10, 10, "thep_toi"); h.tron(a, 54, 4.5, 4.5, "kim_loai")
        ra.append(h.vien())
    return ra


def rao_trai():
    h = Hinh(96, 128); h.hop(10, 70, 76, 58, "ri")
    for i in range(16, 84, 10):
        h.o(i, 73, 2, 52, "ri", 0)
    h.hop(20, 34, 60, 37, "xanh_la")
    for i in range(26, 78, 10):
        h.o(i, 37, 2, 31, "xanh_la", 0)
    h.que(6, 126, 50, 20, 3, "go"); h.que(90, 126, 44, 26, 3, "go"); h.hop(30, 44, 38, 16, "mu_vang"); chu(h, 49, 48, "STOP", "vien", z=1, giua=True); return [h.vien()]


def nho(ten):
    if ten == "trash":
        h = Hinh(32, 48); h.hop(5, 14, 22, 34, "kim_loai"); h.hop(3, 9, 26, 7, "kim_loai"); h.hop(12, 5, 8, 5, "kim_loai")
        for x in (10, 15, 20):
            h.o(x, 18, 2, 27, "kim_loai", 0)
    elif ten == "hydrant":
        h = Hinh(32, 32); h.hop(8, 27, 16, 5, "do"); h.que(16, 26, 16, 12, 4.5, "do"); h.que(9, 17, 23, 17, 2.4, "dong"); h.hop(9, 7, 14, 4, "do")
    elif ten == "bench":
        h = Hinh(64, 32); h.hop(8, 18, 4, 14, "thep_toi"); h.hop(52, 18, 4, 14, "thep_toi"); h.hop(3, 16, 58, 5, "go"); h.hop(3, 4, 58, 5, "go"); h.hop(3, 10, 58, 5, "go")
    elif ten == "barrel":
        h = Hinh(32, 48); h.hop(4, 8, 24, 40, "do"); h.hop(3, 18, 26, 4, "do"); h.hop(3, 33, 26, 4, "do"); h.hop(10, 24, 12, 7, "mu_vang")
    elif ten == "tree":
        h = Hinh(96, 144); h.que(48, 142, 47, 60, 5, "go", 3); h.que(48, 86, 28, 58, 2.5, "go"); h.que(47, 78, 68, 52, 2.5, "go")
        for x, y, r in ((28, 46, 19), (68, 44, 19), (48, 28, 22), (47, 54, 17)):
            h.tron(x, y, r, r * .85, "la")
        h.to((ngau(h, 8) < .05) & (h.a[..., 3] > 0) & (h.Y < 70), "la", 2); m = (h.Y > 74) & (h.a[..., 3] > 0) & ((h.X < 26) | (h.X > 70)); h.xoa(m)
    return [h.vien()]


# ---------- nen parallax ----------
def nen(lop, buoi):
    if lop == "sky":
        h = Hinh(1280, 720); t = np.clip(h.Y / 720 * 2.6 + (ngau(h, 9) - .5) * .5, 0, 2.99)
        for i in range(3):
            h.to((t >= i) & (t < i + 1), "troi_" + buoi, i)
        if buoi == "dem":
            h.to((ngau(h, 5) < .0012) & (h.Y < 400), "trang", 1); r = (h.X - 960) ** 2 + (h.Y - 130) ** 2; h.to(r < 40 ** 2, "trang", 2); h.to(r < 40 ** 2 - 700 + 0 * r, "trang", 1); h.to((h.X - 972) ** 2 + (h.Y - 120) ** 2 < 60, "trang", 0); h.to((h.X - 948) ** 2 + (h.Y - 142) ** 2 < 110, "trang", 0)
        else:
            rnd = random.Random(4)
            for _ in range(9):
                x, y = rnd.randint(90, 1190), rnd.randint(50, 330)
                for k in range(5):
                    m = ((h.X - x - k * 22 + 44) / rnd.randint(22, 34)) ** 2 + ((h.Y - y) / rnd.randint(8, 16)) ** 2 < 1; h.to(m & (h.Y < y + 5), "troi_ngay", 2)
        return [h]
    rnd = random.Random(lop); xa = lop == "far"; h = Hinh(1280, 384 if xa else 256); ten = ("xa_" if xa else "gan_") + buoi; x = 0
    while x < 1280:  # nha cua, het khung thi vua khit nen lap ngang duoc
        w = min(rnd.choice((56, 72, 88, 104) if xa else (96, 128, 160)), 1280 - x)
        if 1280 - x - w < 40:
            w = 1280 - x
        cao = rnd.randint(120, 340) if xa else rnd.randint(90, 170); y = h.h - cao; h.o(x, y, w, cao, ten, rnd.choice((0, 1)) if xa else 1)
        h.o(x, y, 2, cao, ten, 2)
        if xa:
            k = rnd.random()
            if k < .4:
                h.o(x + w // 2, y - 26, 2, 26, ten, 1)
            elif k > .65:  # goc nha bi vo
                h.xoa((h.X > x) & (h.X < x + w) & (h.Y >= y) & (h.Y < y + (h.X - x) * .5 + 4 * np.sin(h.X)))
        else:
            h.da_giac([(x, y + 1), (x + w * .5, y - 34), (x + w, y + 1)], ten, 0)
        for j in range(y + (56 if xa else 22), h.h - 30, 22 if xa else 40):
            for i in range(x + 10, x + w - 12, 16 if xa else 30):
                sang = rnd.random() < .06 and buoi == "dem"; h.o(i, j, 6 if xa else 14, 10 if xa else 20, "lua" if sang else ten, (1 if sang else 2) if (i + j) % 3 or sang else 0)
        x += w
    if not xa:
        for i in range(0, 1280, 16):  # hang rao thap
            h.o(i + 2, 212, 10, 44, ten, 0); h.o(i + 5, 208, 4, 4, ten, 0)
        h.o(0, 224, 1280, 4, ten, 0)
    return [h]


# ---------- noi that ----------
def tuong_trong(loai):
    h = Hinh(64, 64)
    if loai == "floor":
        h.o(0, 0, 64, 64, "thep_toi"); h.o(0, 0, 64, 12, "go"); h.o(0, 0, 64, 2, "go", 2); h.o(0, 11, 64, 1, "vien")
        for x in (0, 22, 43):
            h.o(x, 2, 1, 9, "go", 0)
        cham(h, 0, 14, 64, 50, "thep_toi", 0, .05)
    elif loai == "wall_tile":
        h.o(0, 0, 64, 64, "ao_bs", 0)
        for i in range(0, 64, 16):
            for j in range(0, 64, 16):
                h.o(i + 1, j + 1, 15, 15, "ao_bs", 1)
    elif loai == "wall_brick":
        h.o(0, 0, 64, 64, "be_tong", 1)
        for j in range(0, 64, 8):
            h.o(0, j, 64, 1, "be_tong", 0)
            for i in range((j // 8 % 2) * 8, 64, 16):
                h.o(i, j, 1, 8, "be_tong", 0)
    else:
        h.o(0, 0, 64, 64, "vua", 1)
        for i in range(0, 64, 16):
            h.o(i, 0, 1, 64, "vua", 0)
    return [h]


def thang():
    h = Hinh(32, 64)
    for y in range(4, 64, 16):
        h.hop(5, y, 22, 5, "go")
    h.hop(3, -2, 6, 68, "go"); h.hop(23, -2, 6, 68, "go"); return [h]


def hop_do(ten):
    ra = []
    for mo in (0, 1):
        rnd = random.Random(ten)
        if ten == "shelf":
            h = Hinh(64, 80); h.hop(3, 2, 58, 78, "go"); h.o(6, 5, 52, 72, "go", 0)
            for j in (28, 53):
                for x in range(8, 54, 9):
                    if (not mo and rnd.random() < .85) or (mo and x == 26):
                        c = rnd.randint(9, 17); h.hop(x, j - c, 8, c, rnd.choice(("do", "xanh", "xanh_la", "mu_vang", "trang")))
                h.hop(4, j, 56, 5, "go")
            if not mo:
                h.hop(12, 60, 18, 17, "vua"); h.hop(34, 63, 16, 14, "vua")
        elif ten == "cabinet":
            h = Hinh(48, 80); h.hop(3, 2, 42, 78, "kim_loai")
            if mo:
                h.o(8, 8, 32, 66, "thep_toi", 0); h.hop(9, 38, 30, 4, "kim_loai"); h.hop(1, 6, 8, 70, "kim_loai"); h.hop(39, 6, 8, 70, "kim_loai")
            else:
                h.o(23, 4, 1, 74, "vien"); h.o(19, 38, 2, 8, "vien"); h.o(26, 38, 2, 8, "vien")
                for j in (10, 14, 18):
                    h.o(9, j, 10, 1, "kim_loai", 0); h.o(28, j, 10, 1, "kim_loai", 0)
        elif ten == "crate":
            h = Hinh(48, 48)
            if mo:
                h.que(8, 10, 40, 4, 2.6, "go"); h.o(6, 14, 36, 8, "vien")
            h.hop(4, 14, 40, 34, "go"); h.que(9, 43, 39, 20, 2, "go"); h.hop(4, 14, 40, 6, "go"); h.hop(4, 42, 40, 6, "go"); h.hop(4, 14, 6, 34, "go"); h.hop(38, 14, 6, 34, "go")
            if mo:
                h.o(9, 15, 30, 5, "vien")
        elif ten == "fridge":
            h = Hinh(48, 80); h.hop(5, 2, 38, 78, "ao_bs"); h.o(6, 28, 36, 1, "vien")
            if mo:
                h.o(9, 32, 30, 44, "kinh", 0); h.o(9, 46, 30, 1, "trang"); h.o(9, 60, 30, 1, "trang"); h.hop(0, 30, 8, 48, "ao_bs"); h.o(28, 53, 5, 7, "xanh_la")
            else:
                h.o(36, 12, 2, 10, "thep_toi"); h.o(36, 36, 2, 16, "thep_toi")
        elif ten == "counter":
            h = Hinh(96, 56); h.hop(4, 24, 88, 32, "go"); h.hop(1, 20, 94, 7, "be_tong"); h.hop(58, 4, 24, 17, "thep_toi"); h.hop(62, 0, 16, 7, "kinh")
            for i in range(3):
                x = 8 + i * 28; h.hop(x, 30, 25, 23, "go"); h.o(x + 10, 34, 5, 2, "dong", 2)
            if mo:
                h.o(9, 31, 23, 10, "vien"); h.hop(6, 40, 29, 14, "go"); h.o(18, 45, 5, 2, "dong", 2)
        elif ten == "safe":  # container hiem
            h = Hinh(48, 56); h.hop(3, 4, 42, 48, "thep_toi"); h.hop(7, 51, 8, 5, "thep_toi"); h.hop(33, 51, 8, 5, "thep_toi")
            if mo:
                h.o(9, 10, 30, 36, "vien"); h.o(11, 28, 26, 1, "kim_loai"); h.hop(0, 7, 9, 42, "thep_toi")
            else:
                h.hop(8, 9, 32, 38, "thep_toi"); h.tron(24, 26, 8, 8, "dong"); h.tron(24, 26, 4, 4, "thep_toi"); h.que(24, 26, 24, 16, 1, "dong"); h.hop(33, 34, 5, 8, "mu_vang")
        elif ten == "corpse":
            c = dict(NGUOI["survivor_a"], ao="ao_z2", da="khoi", toc="toc")
            k = ve_nguoi(c, dict(nga=-88, chan=((88, 86), (76, 88)), tay=((6, 6), (-3, 8)), nham=1)); h = Hinh(64, 24)
            h.tron(26, 23, 22, 2.6, "mau"); h.dan(k.a[40:], 0, 0)
            if mo:
                h.o(44, 20, 6, 3, "vua"); h.o(52, 21, 4, 2, "vua")
        ra.append(h.vien())
    return ra


def giuong():
    h = Hinh(80, 40); h.hop(3, 6, 5, 34, "kim_loai"); h.hop(72, 14, 5, 26, "kim_loai"); h.hop(5, 24, 70, 8, "kim_loai"); h.hop(6, 17, 68, 9, "trang"); h.hop(30, 15, 44, 12, "xanh"); h.hop(8, 12, 18, 8, "trang"); return [h.vien()]


def cua_ra():
    h = Hinh(64, 80); h.hop(10, 14, 44, 66, "be_tong"); h.hop(13, 18, 38, 62, "thep_toi"); h.o(44, 48, 3, 6, "dong", 2); h.hop(14, 1, 36, 13, "xanh_la"); chu(h, 32, 4, "OUT", "trang", 2, 1, True); return [h.vien()]


# ---------- icon ----------
def icon(ten):
    h = Hinh(32, 32); q = h.que
    if ten in VU_KHI:
        k = {"knife": 1.9, "axe": 1.35, "bat": 1.3, "pistol": 1.9, "shotgun": 1.0, "smg": 1.25, "rifle": .85}[ten]
        g = -45 if ten in ("knife", "axe", "bat") else -20; ds = VU_KHI[ten]; cx = (min(d[0] for d in ds) + max(d[2] for d in ds)) / 2; cy = (min(min(d[1], d[3]) for d in ds) + max(max(d[1], d[3]) for d in ds)) / 2
        d = xoay(cx * k, cy * k, g); ve_vu_khi(h, ten, 16 - d[0], 16 - d[1], g, k)
    elif ten == "ammo_9mm":
        for x in (9, 16, 23):
            q(x, 24, x, 14, 2.6, "dong"); q(x, 13, x, 10, 2.4, "ri", 1.2); h.o(x - 3, 25, 6, 2, "dong", 0)
    elif ten == "ammo_shell":
        for x in (10, 21):
            h.hop(x - 4, 6, 9, 15, "do"); h.hop(x - 5, 20, 11, 7, "dong")
    elif ten == "ammo_556":
        for x in (8, 16, 24):
            q(x, 25, x, 14, 2.3, "dong"); q(x, 13, x, 5, 1.8, "ri", .6)
    elif ten == "wood":
        for y in (9, 16, 23):
            q(6, y, 25, y, 3.6, "go"); h.tron(25, y, 3, 3, "go"); h.o(24, y - 1, 2, 2, "go", 0)
    elif ten == "nails":
        for x, y, a in ((9, 8, 60), (17, 6, 80), (24, 9, 110)):
            d = xoay(16, 0, a); q(x, y, x + d[0], y + d[1], 1.3, "kim_loai", .6); e = xoay(3, 0, a + 90); q(x - e[0], y - e[1], x + e[0], y + e[1], 1.1, "kim_loai")
    elif ten == "metal":
        h.da_giac([(4, 20), (12, 10), (28, 12), (20, 23)], "kim_loai", 1); h.da_giac([(4, 20), (20, 23), (20, 27), (4, 24)], "kim_loai", 0); h.da_giac([(20, 23), (28, 12), (28, 16), (20, 27)], "thep_toi", 2); h.o(12, 13, 2, 2, "thep_toi"); h.o(21, 15, 2, 2, "thep_toi")
    elif ten in ("fuel", "gas_can"):
        t = "do" if ten == "fuel" else "mu_vang"; h.hop(6, 9, 20, 19, t); h.hop(8, 4, 10, 6, t); h.o(11, 7, 4, 2, "vien"); q(22, 9, 26, 5, 1.8, "thep_toi"); m = (abs(abs(h.X - 16) - abs(h.Y - 18.5)) < 1) & (abs(h.X - 16) < 6); h.to(m, t, 0)
    elif ten == "parts":
        for i in range(8):
            d = xoay(9, 0, i * 45); q(14, 14, 14 + d[0], 14 + d[1], 2, "kim_loai", ke=False)
        h.tron(14, 14, 7.5, 7.5, "kim_loai", ke=False); h.tron(14, 14, 3, 3, "thep_toi"); h.tron(24, 24, 5, 5, "dong"); h.tron(24, 24, 2, 2, "thep_toi")
    elif ten == "bandage":
        h.tron(14, 16, 9.5, 10, "trang"); h.tron(14, 16, 4, 4.5, "vua"); h.hop(14, 21, 14, 6, "trang"); h.o(22, 22, 3, 3, "xanh_la")
    elif ten == "medkit":
        h.hop(4, 10, 24, 18, "xanh_la"); h.hop(11, 5, 10, 6, "thep_toi"); h.tron(16, 19, 6, 6, "trang"); h.o(15, 15, 2, 8, "xanh_la"); h.o(12, 18, 8, 2, "xanh_la")
    elif ten == "medicine":
        h.hop(8, 10, 16, 18, "ao_tho"); h.hop(7, 4, 18, 7, "trang"); h.hop(8, 15, 16, 8, "trang"); h.o(15, 16, 2, 6, "xanh_la"); h.o(13, 18, 6, 2, "xanh_la")
    elif ten == "food":
        h.hop(7, 6, 18, 22, "kim_loai"); h.hop(7, 11, 18, 12, "do"); h.tron(16, 17, 4, 4, "mu_vang"); h.hop(6, 5, 20, 4, "kim_loai")
    elif ten == "candle":
        h.hop(12, 13, 8, 14, "trang"); h.hop(7, 25, 18, 4, "dong"); h.tron(16, 8, 2.6, 4.5, "lua"); h.o(16, 9, 1, 4, "lua", 2)
    elif ten == "flashlight":
        q(7, 24, 18, 13, 3, "thep_toi"); q(19, 12, 22, 9, 4.6, "thep_toi", 5.4); q(23, 6, 27, 11, 1.8, "lua"); h.o(14, 14, 3, 2, "do")
    elif ten == "battery":
        h.hop(9, 8, 14, 20, "thep_toi"); h.hop(9, 8, 14, 8, "dong"); h.hop(13, 4, 6, 5, "kim_loai"); h.o(15, 19, 2, 6, "trang"); h.o(13, 21, 6, 2, "trang")
    elif ten == "backpack":
        q(11, 6, 21, 6, 2, "balo"); h.hop(5, 7, 22, 21, "balo"); h.hop(5, 7, 22, 10, "balo"); h.hop(9, 18, 14, 9, "balo"); h.o(14, 14, 4, 5, "dong", 2)
    elif ten == "watch":
        h.hop(11, 2, 10, 28, "go"); h.tron(16, 16, 8.5, 8.5, "kim_loai"); h.tron(16, 16, 6, 6, "trang"); h.o(16, 12, 1, 5, "vien"); h.o(16, 16, 4, 1, "vien")
    elif ten == "armor":
        h.da_giac([(6, 5), (26, 5), (27, 26), (5, 26)], "ao_canh"); h.xoa(((h.X - 16) / 5) ** 2 + ((h.Y - 5) / 6) ** 2 < 1); h.o(8, 15, 16, 1, "ao_canh", 0); h.hop(8, 17, 7, 7, "ao_canh"); h.hop(17, 17, 7, 7, "ao_canh"); h.o(9, 11, 5, 2, "mu_vang")
    elif ten == "radio":
        q(23, 11, 27, 3, .9, "kim_loai"); h.hop(3, 10, 26, 18, "thep_toi"); h.tron(11, 19, 5.5, 5.5, "kim_loai"); h.tron(11, 19, 3, 3, "thep_toi"); h.hop(18, 13, 9, 6, "lua"); h.o(19, 22, 3, 3, "do"); h.o(24, 22, 3, 3, "kim_loai")
    elif ten == "map":
        h.hop(4, 6, 8, 20, "vua"); h.hop(12, 8, 8, 20, "vua"); h.hop(20, 6, 8, 20, "vua")
        for x, y in ((6, 20), (9, 17), (13, 19), (16, 16), (19, 14)):
            h.o(x, y, 2, 1, "xanh")
        h.to((abs(abs(h.X - 24) - abs(h.Y - 12)) < 1) & (abs(h.X - 24) < 3), "do")
    elif ten == "car_key":
        h.tron(10, 11, 6, 6, "thep_toi"); h.tron(8, 9, 1.8, 1.8, "kim_loai"); q(14, 15, 25, 26, 1.7, "kim_loai"); q(21, 22, 24, 19, 1.2, "kim_loai"); q(18, 19, 20, 17, 1.2, "kim_loai")
    return [h.vien()]


ICON = [*VU_KHI, "ammo_9mm", "ammo_shell", "ammo_556", "wood", "nails", "metal", "fuel", "parts", "bandage", "medkit", "medicine", "food", "candle", "flashlight", "battery", "backpack", "watch", "armor", "gas_can", "radio", "map", "car_key"]


# ---------- UI ----------
def ui(ten):
    if ten == "panel":
        h = Hinh(48, 48); h.hop(0, 0, 48, 48, "giao_dien"); h.hop(3, 3, 42, 42, "giao_dien"); h.o(5, 5, 38, 38, "giao_dien", 0)
        for x in (4, 42):
            for y in (4, 42):
                h.o(x, y, 2, 2, "mu_vang")
    elif ten in ("slot", "slot_selected"):
        h = Hinh(40, 40); h.hop(0, 0, 40, 40, "mu_vang" if "sel" in ten else "giao_dien"); h.o(3, 3, 34, 34, "vien"); h.o(4, 4, 32, 32, "giao_dien", 0)
    elif ten == "button":
        ra = []
        for t in ("giao_dien", "xanh", "giao_dien", "giao_dien"):
            h = Hinh(48, 24); i = len(ra); y = 2 if i == 2 else 0; h.hop(0, y, 48, 24 - y, t)
            if i < 2:
                h.o(1, 20, 46, 3, t, 0)
            if i > 1:
                h.o(2, y + 2, 44, 19 - y, t, 0)
            ra.append(h)
        return ra
    elif ten == "bar_frame":
        h = Hinh(128, 16); h.o(0, 0, 128, 16, "vien"); h.o(1, 1, 126, 14, "giao_dien", 2); h.o(3, 3, 122, 10, "vien")
    elif ten.startswith("bar_"):
        t = {"bar_hp": "do", "bar_wall": "xanh_la", "bar_time": "mu_vang"}[ten]; h = Hinh(120, 8); h.o(0, 0, 120, 8, t); h.o(0, 0, 120, 2, t, 2); h.o(0, 6, 120, 2, t, 0)
    elif ten == "ap":
        ra = []
        for t, m in (("mu_vang", 1), ("giao_dien", 0)):
            h = Hinh(16, 24); h.da_giac([(9, 2), (3, 13), (8, 13), (13, 9)], t, m); h.da_giac([(8, 11), (13, 11), (6, 22)], t, m); ra.append(h.vien())
        return ra
    elif ten == "bullet":
        ra = []
        for t in ("dong", "giao_dien"):
            h = Hinh(8, 16); h.que(4, 12, 4, 7, 2.2, t); h.que(4, 6, 4, 4, 1.8, "ri" if t == "dong" else t, 1); ra.append(h.vien())
        return ra
    elif ten == "clock":
        h = Hinh(32, 32); h.tron(16, 16, 13, 13, "mu_vang"); h.tron(16, 16, 10, 10, "trang"); h.que(16, 16, 16, 9, .9, "thep_toi"); h.que(16, 16, 21, 18, .9, "do"); h.vien()
    elif ten == "sun":
        h = Hinh(32, 32)
        for i in range(8):
            a, b = xoay(10, 0, i * 45), xoay(13, 0, i * 45); h.que(16 + a[0], 16 + a[1], 16 + b[0], 16 + b[1], 1.3, "lua")
        h.tron(16, 16, 7.5, 7.5, "mu_vang"); h.vien()
    elif ten == "moon":
        h = Hinh(32, 32); h.tron(15, 16, 11, 11, "trang"); h.xoa((h.X - 21) ** 2 + (h.Y - 12) ** 2 < 81); h.vien()
    elif ten == "key_e":
        h = Hinh(24, 24); h.hop(2, 2, 20, 20, "trang"); h.o(3, 18, 18, 3, "trang", 0); chu(h, 12, 6, "E", "vien", z=1, giua=True); h.o(10, 13, 0, 0, "vien")
    elif ten == "crosshair":
        h = Hinh(32, 32)
        for x, y, w, a in ((15, 3, 2, 8), (15, 21, 2, 8), (3, 15, 8, 2), (21, 15, 8, 2), (15, 15, 2, 2)):
            h.o(x, y, w, a, "trang", 2)
        h.vien()
    return [h]


# ---------- hieu ung ----------
def hieu_ung(ten):
    ra = []; rnd = random.Random(ten)
    if ten == "muzzle":
        for r in (9, 13, 6):
            h = Hinh(32, 32)
            for a in (0, -28, 28, -60, 60):
                L = r * (1.6 if a == 0 else .9 if abs(a) < 40 else .5); d = xoay(L, 0, a); h.que(4, 16, 4 + d[0], 16 + d[1], r * .3, "lua", .5, ke=False)
            h.tron(5, 16, r * .45, r * .4, "trang", ke=False); ra.append(h)
    elif ten == "spark":
        for i in range(3):
            h = Hinh(32, 32)
            for k in range(7):
                a = k * 51 + 10; p, q = xoay(2 + i * 4, 0, a), xoay(5 + i * 4, 0, a); h.que(16 + p[0], 16 + p[1], 16 + q[0], 16 + q[1], 1.3 - i * .3, "lua", .4, ke=False)
            ra.append(h)
    elif ten == "blood":
        hat = [(rnd.uniform(-25, 60), rnd.uniform(1, 4.6), rnd.uniform(1.2, 2.6)) for _ in range(16)]
        for i in range(5):
            h = Hinh(48, 32)
            for a, v, r in hat:
                d = xoay(v * (i + 1) * 1.6, 0, -a); h.tron(8 + d[0], 14 + d[1] + i * i * .8, max(.6, r - i * .35), max(.6, r - i * .35), "mau", ke=False)
            ra.append(h)
    elif ten == "blood_pool":
        h = Hinh(48, 8); h.tron(24, 6, 21, 2.2, "mau"); h.tron(14, 5, 9, 2, "mau", ke=False); ra.append(h)
    elif ten == "smoke":
        cum = [(rnd.uniform(-7, 7), rnd.uniform(-6, 6), rnd.uniform(4, 8)) for _ in range(6)]
        for i in range(6):
            h = Hinh(48, 48)
            for x, y, r in cum:
                k = r * (.6, .9, 1.1, 1, .7, .35)[i]; h.tron(24 + x * (1 + i * .2), 32 - i * 4 + y, k, k, "khoi", ke=False)
            ra.append(h)
    elif ten == "fire":
        for i in range(6):
            h = Hinh(32, 48)
            for ten_m, r, cao in (("do", 10, 36), ("lua", 7, 26), ("mu_vang", 4, 15)):
                v = np.clip((47 - h.Y) / cao, 0, 1); lech = np.sin(v * 5 + i * math.pi / 3) * 4 * v; w = r * np.sqrt(np.clip(1 - v, 0, 1)) * (.8 + .5 * v)
                h.to((abs(h.X - 16 - lech) < w) & (47 - h.Y < cao), ten_m, 2 if ten_m == "mu_vang" else 1)
            ra.append(h)
    elif ten == "explosion":
        cum = [(rnd.uniform(0, 360), rnd.uniform(4, 15), rnd.uniform(6, 11)) for _ in range(11)]
        for i in range(7):
            h = Hinh(64, 64)
            for lop, k in (("khoi", 1.15), ("lua", 1), ("mu_vang", .6)):
                k *= {"khoi": (.0, .4, .8, 1, 1, .8, .45), "lua": (.5, .9, 1, .8, .4, 0, 0), "mu_vang": (.9, 1, .7, .3, 0, 0, 0)}[lop][i]
                for a, d, r in cum:
                    p = xoay(d * (.4 + i * .17), 0, a)
                    if r * k > 1:
                        h.tron(32 + p[0], 32 + p[1], r * k, r * k, lop, ke=False)
            ra.append(h)
    elif ten == "slash":
        for i in range(3):
            h = Hinh(48, 48); r = np.hypot(h.X - 10, h.Y - 24); a = np.degrees(np.arctan2(h.Y - 24, h.X - 10)); d = -65 + i * 35
            t = np.clip((a - d) / 60, 0, 1); h.to((a > d) & (a < d + 60) & (r < 32) & (r > 32 - 9 * t), "trang", 2); ra.append(h)
    elif ten == "bullet":
        h = Hinh(16, 8); h.que(3, 4, 11, 4, 1.4, "lua"); h.que(11, 4, 13, 4, 1.4, "trang", ke=False); ra.append(h)
    elif ten == "casing":
        h = Hinh(8, 8); h.que(2.5, 4, 5.5, 4, 1.4, "dong"); ra.append(h.vien())
    return ra


# thu muc, ten, khung, tuy chon: neo (x, y), lap (tile), vien9 (9-slice), fps/lap_lai (co animation)
DAY, GIUA = (.5, 0), (.5, .5)


def tat_ca():
    for k in ("pistol", "shotgun", "smg", "rifle", "knife", "axe", "bat"):
        yield "Weapons", f"weapon_{k}", sung_roi(k), dict(neo=(16 / 48, .5))
    yield "Building", "wall_wood", wall(False), dict(neo=DAY); yield "Building", "wall_metal", wall(True), dict(neo=DAY)
    yield "Building", "trap_spike", spike(), dict(neo=DAY); yield "Building", "trap_bear", bear(), dict(neo=DAY); yield "Building", "build_slot", o_xay(), dict(neo=DAY)
    for k in ("top", "road", "line"):
        yield "Town", f"ground_{k}", dat(k), dict(neo=GIUA, lap=1)
    for k in ("supermarket", "church", "hardware", "gas", "gun", "hospital", "police", "base"):
        yield "Town", "base_house" if k == "base" else f"front_{k}", nha(k), dict(neo=DAY)
    yield "Town", "left_barricade", rao_trai(), dict(neo=DAY); yield "Town", "street_lamp", den(), dict(neo=DAY)
    for k in ("trash", "hydrant", "bench", "barrel", "tree"):
        yield "Town", f"prop_{k}", nho(k), dict(neo=DAY)
    for b, t in (("ngay", "day"), ("dem", "night")):
        for l in ("sky", "far", "near"):
            yield "Background", f"bg_{t}_{l}", nen(l, b), dict(neo=GIUA if l == "sky" else DAY, lap=1)
    for k in ("floor", "wall_plaster", "wall_tile", "wall_brick"):
        yield "Interior", f"in_{k}", tuong_trong(k), dict(neo=GIUA, lap=1)
    yield "Interior", "in_ladder", thang(), dict(neo=DAY, lap=1); yield "Interior", "in_bed", giuong(), dict(neo=DAY); yield "Interior", "in_exit", cua_ra(), dict(neo=DAY)
    for k in ("shelf", "cabinet", "crate", "fridge", "counter", "safe", "corpse"):
        yield "Interior", f"container_{k}", hop_do(k), dict(neo=DAY)
    yield "Interior", "container_car", xe(), dict(neo=DAY)
    for k in ICON:
        yield "Icons", f"icon_{k}", icon(k), dict(neo=GIUA)
    for k, b in (("panel", 8), ("slot", 5), ("slot_selected", 5), ("button", 6), ("bar_frame", 4), ("bar_hp", 0), ("bar_wall", 0), ("bar_time", 0), ("ap", 0), ("bullet", 0), ("clock", 0), ("sun", 0), ("moon", 0), ("key_e", 0), ("crosshair", 0)):
        yield "UI", f"ui_{k}", ui(k), dict(neo=GIUA, vien9=b, phang=1)
    for k, f, l in (("muzzle", 24, 0), ("spark", 20, 0), ("blood", 16, 0), ("blood_pool", 0, 0), ("smoke", 10, 0), ("fire", 10, 1), ("explosion", 14, 0), ("slash", 20, 0), ("bullet", 0, 0), ("casing", 0, 0)):
        yield "FX", f"fx_{k}", hieu_ung(k), dict(neo=(.12, .5) if k in ("muzzle", "slash") else (.17, .56) if k == "blood" else DAY if k in ("fire", "blood_pool") else GIUA, fps=f, lap_lai=l)
