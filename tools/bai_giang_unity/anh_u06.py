#!/usr/bin/env python3
"""Anh PNG cua buoi 6, ghi vao unity/hinh-bai/:
  hinh-mau-buoi-6.png   tam hinh 64x32 de nguoi hoc tap nhap va cat (4 khung dong xu, cay, da, ruong, co)
  u06-khoi.png, u06-hinh.png   canh Town_01 dung bang khoi va bang bo hinh tam, theo dung toa do trong bai
Can Pillow. Chay lai khi doi hinh mau, doi toa do trong u06.md hoac doi phong cach bo hinh tam: python3 tools/bai_giang_unity/anh_u06.py
"""
import io, os, tarfile
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RA = os.path.join(ROOT, "unity", "hinh-bai")
PPU, RONG, CAO = 64, 1138, 640      # Size 5, ti le 16:9
CAM = (3.1, 3)


def hinh_mau():
    im = Image.new("RGBA", (64, 32))
    d = ImageDraw.Draw(im)
    vien, vang, sang, toi = "#5a3a10", "#f2b632", "#ffe48a", "#c4841d"
    for i, w in enumerate((14, 10, 4, 10)):     # dong xu quay: hep dan roi rong lai
        x = i * 16 + 8 - w // 2
        d.ellipse((x, 1, x + w - 1, 14), fill=vang, outline=vien)
        if w > 4:
            d.ellipse((x + 2, 3, x + w - 3, 12), outline=toi)
            d.line((x + 3, 4, x + 3, 8), fill=sang)
        else:
            d.line((x + 1, 3, x + 1, 12), fill=sang)
    d.rectangle((6, 25, 9, 31), fill="#7a4e2a", outline="#4a2d16")     # cay
    d.ellipse((1, 16, 14, 27), fill="#4c9a3f", outline="#245224")
    d.ellipse((4, 18, 8, 21), fill="#79c262")
    d.polygon([(17, 31), (19, 23), (24, 20), (29, 24), (31, 31)], fill="#9aa0a8", outline="#4b5058")     # da
    d.line((21, 24, 24, 22), fill="#ccd1d6")
    d.rectangle((33, 20, 46, 31), fill="#a5642f", outline="#4a2d16")     # ruong
    d.line((33, 24, 46, 24), fill="#4a2d16")
    d.rectangle((38, 23, 41, 26), fill=vang, outline=vien)
    d.rectangle((48, 16, 63, 31), fill="#8a5a34")     # dat co co
    d.rectangle((48, 16, 63, 20), fill="#5fae4b")
    for x in (49, 53, 58, 61):
        d.line((x, 21, x, 22), fill="#5fae4b")
    for x, y in ((51, 26), (57, 24), (60, 29), (54, 30)):
        d.point((x, y), fill="#5c3a1e")
    return im


def bo_hinh_tam():
    """Doc cac file png trong goi unitypackage (tar.gz: <guid>/pathname va <guid>/asset)."""
    ten, du = {}, {}
    with tarfile.open(os.path.join(ROOT, "unity", "ZombieTown-HinhTam.unitypackage")) as tf:
        for m in tf:
            g, _, loai = m.name.lstrip("./").partition("/")
            if loai == "pathname":
                ten[g] = os.path.basename(tf.extractfile(m).read().decode().split("\n")[0])
            elif loai == "asset":
                du[g] = tf.extractfile(m).read()
    return {n[:-4]: Image.open(io.BytesIO(du[g])).convert("RGBA") for g, n in ten.items() if n.endswith(".png") and g in du}


class Canh:
    def __init__(self, nen):
        self.im = Image.new("RGB", (RONG, CAO), nen)

    def px(self, x, y):
        return (x - CAM[0]) * PPU + RONG / 2, CAO / 2 - (y - CAM[1]) * PPU

    def dat(self, s, x, y, pivot=(.5, 0), khung=None, lat=False, lap=None):
        if khung:
            k, w, h = khung
            s = s.crop((k * w, 0, (k + 1) * w, h))
        if lap:
            o = Image.new("RGBA", (lap[0] * PPU, lap[1] * PPU))
            for a in range(0, o.width, s.width):
                for b in range(0, o.height, s.height):
                    o.paste(s, (a, b))
            s = o
        if lat:
            s, pivot = s.transpose(Image.Transpose.FLIP_LEFT_RIGHT), (1 - pivot[0], pivot[1])
        X, Y = self.px(x, y)
        self.im.paste(s, (round(X - s.width * pivot[0]), round(Y - s.height * (1 - pivot[1]))), s)

    def khoi(self, x, y, w, h, mau):
        a, b = self.px(x - w / 2, y + h / 2)
        ImageDraw.Draw(self.im).rectangle((round(a), round(b), round(a + w * PPU) - 1, round(b + h * PPU) - 1), fill=mau)


def town_hinh():
    H, c = bo_hinh_tam(), Canh("#000")
    c.dat(H["bg_day_sky"], CAM[0], CAM[1], (.5, .5))
    c.dat(H["bg_day_far"], CAM[0], 0)
    c.dat(H["bg_day_near"], CAM[0], 0)
    c.dat(H["base_house"], -3, 0)
    c.dat(H["ground_top"], 3, -.5, (.5, .5), lap=(40, 1))
    c.dat(H["ground_road"], 3, -1.5, (.5, .5), lap=(40, 1))
    c.dat(H["wall_wood"], 0, 0, khung=(0, 64, 96))
    c.dat(H["player_idle"], -3, 0, khung=(0, 64, 64))
    c.dat(H["weapon_pistol"], -2.9, .25, (1 / 3, .5))
    for i, x in enumerate((6, 8.4, 10.6)):
        c.dat(H["zombie_walker_walk"], x, 0, khung=(i * 2, 64, 64), lat=True)
    return c.im


def town_khoi():
    c = Canh("#314d79")
    c.khoi(-3, 1.5, 4, 3, "#8a6a4a")
    c.khoi(3, -1, 40, 2, "#4a4d55")
    c.khoi(0, .75, 1, 1.5, "#b98a55")
    c.khoi(-3, .5, .5, 1, "#5c96eb")
    for x in (6, 8.4, 10.6):
        c.khoi(x, .5, .5, 1, "#c9473c")
    return c.im


if __name__ == "__main__":
    os.makedirs(RA, exist_ok=True)
    hinh_mau().save(os.path.join(RA, "hinh-mau-buoi-6.png"))
    for ten, im in (("u06-khoi", town_khoi()), ("u06-hinh", town_hinh())):
        im.quantize(96, dither=Image.Dither.NONE).save(os.path.join(RA, ten + ".png"), optimize=True)
    for f in sorted(os.listdir(RA)):
        print(f, os.path.getsize(os.path.join(RA, f)))
