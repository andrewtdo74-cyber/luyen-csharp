#!/usr/bin/env python3
"""Kiem tra unity/ZombieTown-HinhTam.unitypackage: meta va animation doc duoc, khung cat khop anh, animation tro dung sprite,
nhan vat cham day khung va khong bi cat mep, hinh nen lap ngang khit. Can PyYAML. Khong thay duoc viec nhap thu trong Unity that.
Chay: python3 tools/verify_hinh_tam.py
"""
import io, os, sys, tarfile
import numpy as np, yaml
from PIL import Image

F = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "unity", "ZombieTown-HinhTam.unitypackage")


def main():
    loi, muc = [], {}
    with tarfile.open(F) as t:
        for m in t:
            if m.isfile():
                g, k = m.name.split("/"); muc.setdefault(g, {})[k] = t.extractfile(m).read()
    ids, so_khung = {}, 0
    for g, x in muc.items():
        ten = x["pathname"].decode(); meta = yaml.safe_load(x["asset.meta"])
        if str(meta["guid"]) != g:
            loi.append(f"{ten}: guid lech")
        if not ten.endswith(".png"):
            continue
        im = Image.open(io.BytesIO(x["asset"])); a = np.array(im.convert("RGBA")); T = meta["TextureImporter"]; sp = T["spriteSheet"]["sprites"]
        if (T["spritePixelsToUnits"], T["textureSettings"]["filterMode"], T["platformSettings"][0]["textureCompression"]) != (64, 0, 0):
            loi.append(f"{ten}: sai PPU, Filter Mode hoac Compression")
        if max(im.size) > 2048:
            loi.append(f"{ten}: lon hon 2048")
        for s in sp or [dict(name="", rect=dict(x=0, y=0, width=im.width, height=im.height))]:
            r = s["rect"]; k = a[:, r["x"]:r["x"] + r["width"], 3] > 0; so_khung += 1
            if k.shape != (r["height"], r["width"]) or not k.any():
                loi.append(f"{ten} {s['name']}: khung rong hoac lech"); continue
            if "/Characters/" in ten or "/Zombies/" in ten:
                if not k[-1].any():
                    loi.append(f"{ten} {s['name']}: chan khong cham day khung")
                if k[0].any() or k[:, 0].any() or k[:, -1].any():
                    loi.append(f"{ten} {s['name']}: cham mep khung")
            if sp:
                ids[(g, s["internalID"])] = s["name"]
        if sp and sum(s["rect"]["width"] for s in sp) != im.width:
            loi.append(f"{ten}: khung khong phu het anh")
        if T["textureSettings"]["wrapU"] == 0 and (a[:, 0, 3] > 0).sum() == 0 and "ladder" not in ten:
            loi.append(f"{ten}: hinh lap bi ho mep")
    n = 0
    for g, x in muc.items():
        ten = x["pathname"].decode()
        if ten.endswith(".anim"):
            n += 1; c = yaml.safe_load(x["asset"].decode().split("\n", 3)[3])["AnimationClip"]; k = c["m_PPtrCurves"][0]["curve"]
            if any((str(q["value"]["guid"]), q["value"]["fileID"]) not in ids for q in k) or [q["value"] for q in k] != c["m_ClipBindingConstant"]["pptrCurveMapping"]:
                loi.append(f"{ten}: tro toi sprite khong co")
    print(f"{sum(x['pathname'].endswith(b'.png') for x in muc.values())} file hinh, {so_khung} khung, {n} animation, {len(loi)} loi"); print("\n".join(loi))
    sys.exit(bool(loi))


if __name__ == "__main__":
    main()
