#!/usr/bin/env python3
"""Kiem tra bo am thanh tam: goi unitypackage doc duoc, tung file giai nen dung do dai, khong re, khong im lang dau file, file lap noi khit,
do to dung bang trong tieng.py, thoi gian nap dan khop GDD, trang nghe thu du file. Can numpy, PyYAML, ffmpeg. Khong thay duoc viec nghe bang tai va nhap thu trong Unity.
Chay: python3 tools/verify_am_thanh.py
"""
import json, os, subprocess, sys, tarfile
import numpy as np, yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools", "am_thanh"))
import nghe_thu, tieng  # noqa: E402
from tong_hop import SR, do_to  # noqa: E402

GDD = {"pistol_reload": 1.2, "shotgun_reload": 2.5}  # giay
NHIP = {"pistol_shoot": 3, "shotgun_shoot": 1, "knife_swing": 2, "axe_swing": 1}  # lan moi giay


def main():
    loi, muc, am = [], {}, {}
    with tarfile.open(os.path.join(ROOT, "unity", "ZombieTown-AmThanhTam.unitypackage")) as t:
        for m in t:
            if m.isfile():
                g, k = m.name.split("/"); muc.setdefault(g, {})[k] = t.extractfile(m).read()
    for g, x in muc.items():
        ten = x["pathname"].decode(); meta = yaml.safe_load(x["asset.meta"])
        if str(meta["guid"]) != g:
            loi.append(f"{ten}: guid lech")
        if not ten.startswith("Assets/_Game/Audio/AmThanhTam"):
            loi.append(f"{ten}: nam ngoai thu muc rieng")
        if ten.endswith(".ogg"):
            k = os.path.basename(ten)[:-4]; cot = 2 if k.startswith("music") else 1
            y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", "-", "-f", "s16le", "-ar", str(SR), "-ac", str(cot), "-"], input=x["asset"], stdout=subprocess.PIPE, check=True).stdout, "<i2") / 32768
            am[k] = y.reshape(-1, 2) if cot == 2 else y
            if (meta["AudioImporter"]["defaultSettings"]["loadType"] == 2) != (cot == 2):
                loi.append(f"{ten}: sai Load Type")
    trang = json.load(open(os.path.join(ROOT, "data", "am-thanh.json"))); co = set()
    for n in trang["nhom"]:
        for t in n["tieng"]:
            co |= {t["f"]} if t["n"] == 1 else {f"{t['f']}_{i + 1}" for i in range(t["n"])}
    if co != set(am):
        loi.append(f"trang va goi lech nhau: {co ^ set(am)}")
    mp3 = {f[:-4] for f in os.listdir(os.path.join(ROOT, "unity", "am-thanh"))}
    if mp3 != co | {c["f"] for c in trang["canh"]}:
        loi.append(f"file nghe thu lech: {mp3 ^ (co | {c['f'] for c in trang['canh']})}")

    muc_to = {b[1]: (b[3], b[4]) for b in tieng.BANG}
    for k, y in am.items():
        a = np.abs(y if y.ndim == 1 else y.max(1)); goc = k if k in muc_to or k.startswith("music") else k.rsplit("_", 1)[0]
        to, lap = muc_to.get(goc, (None, 1))
        if a.max() > .99:
            loi.append(f"{k}: cham tran ({a.max():.2f})")
        if to is not None and abs(do_to(y) - to) > 1:
            loi.append(f"{k}: do to {do_to(y):.1f}, dung ra {to}")
        if not lap and k != "dusk_warning" and np.argmax(a > a.max() * .02) > .1 * SR:  # coi hoang hon co y len tu tu
            loi.append(f"{k}: im lang qua lau o dau file")
        if lap:
            noi, thuong = np.abs(y[0] - y[-1]).max(), np.abs(np.diff(y, axis=0)).max()
            if noi > thuong:
                loi.append(f"{k}: cho noi khi lap bi vap ({noi:.3f} so voi {thuong:.3f})")
        elif max(np.abs(y[0]).max(), np.abs(y[-1]).max()) > .02:
            loi.append(f"{k}: bat dau hoac ket thuc khong o 0")
        if goc in GDD and abs(len(y) / SR - GDD[goc]) > .02:
            loi.append(f"{k}: dai {len(y) / SR:.2f} giay, GDD {GDD[goc]}")
        if goc in NHIP and goc != "pistol_shoot" and len(y) / SR > 1 / NHIP[goc] + .01:
            loi.append(f"{k}: dai hon nhip ban trong GDD")
    dinh = {ten: np.abs(nghe_thu.ghep(h, am, tu)).max() for ten, h, tu in (("ngay", nghe_thu.canh_ngay, 25), ("dem", nghe_thu.canh_dem, 16))}
    for ten, d in dinh.items():
        if d > 1:
            loi.append(f"canh {ten}: nhieu tieng cung luc bi vo tieng ({d:.2f})")
    print(f"{len(am)} file, tong {sum(len(y) for y in am.values()) / SR:.0f} giay, dinh khi tron canh ngay {dinh['ngay']:.2f}, dem {dinh['dem']:.2f}, {len(loi)} loi"); print("\n".join(loi))
    sys.exit(bool(loi))


if __name__ == "__main__":
    main()
