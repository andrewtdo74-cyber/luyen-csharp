#!/usr/bin/env python3
"""Anh PNG cua buoi 7: Town_01 luc 12 AP va luc 0 AP (nhuom mau nhu Light2D trong bai, them den duong).
Can Pillow. Chay lai khi doi mau trong u07.md hoac doi phong cach bo hinh tam: python3 tools/bai_giang_unity/anh_u07.py
"""
import os
from PIL import Image, ImageChops, ImageDraw, ImageFilter
from anh_u06 import CAM, CAO, Canh, RA, RONG, bo_hinh_tam

TOI, DO_TOI, VANG = (0.45, 0.5, 0.85), 0.55, (255, 205, 120)
DEN = (-.55, 8.9)      # x cua hai cot den


def canh():
    H, c = bo_hinh_tam(), Canh("#000")
    c.dat(H["bg_day_sky"], CAM[0], CAM[1], (.5, .5))
    c.dat(H["bg_day_far"], CAM[0], 0)
    c.dat(H["bg_day_near"], CAM[0], 0)
    for n, x in (("front_hardware", 2), ("front_gas", 7), ("front_hospital", 12), ("base_house", -3)):
        c.dat(H[n], x, 0)
    c.dat(H["ground_top"], 3, -.5, (.5, .5), lap=(40, 1))
    c.dat(H["ground_road"], 3, -1.5, (.5, .5), lap=(40, 1))
    c.dat(H["wall_wood"], 0, 0, khung=(0, 64, 96))
    for x in DEN:
        c.dat(H["street_lamp"], x, 0)
    c.dat(H["player_idle"], -3, 0, khung=(0, 64, 64))
    return c


def dem(c):
    nhan = tuple(round(255 * k * DO_TOI) for k in TOI)
    sang = Image.new("RGB", (RONG // 4, CAO // 4), nhan)      # ban do anh sang, ve nho roi phong to cho min
    d = ImageDraw.Draw(sang)
    for x in DEN:
        X, Y = c.px(x + .28, 1.95)
        chan = c.px(0, -.3)[1]
        d.polygon([(X / 4 - 2, Y / 4), (X / 4 + 2, Y / 4), (X / 4 + 30, chan / 4), (X / 4 - 30, chan / 4)], fill=VANG)
    sang = sang.filter(ImageFilter.GaussianBlur(4)).resize((RONG, CAO), Image.Resampling.BICUBIC)
    return ImageChops.multiply(c.im, sang)


if __name__ == "__main__":
    c = canh()
    for ten, im in (("u07-ngay", c.im), ("u07-dem", dem(c))):
        im.quantize(128, dither=Image.Dither.NONE).save(os.path.join(RA, ten + ".png"), optimize=True)
        print(ten, os.path.getsize(os.path.join(RA, ten + ".png")))
