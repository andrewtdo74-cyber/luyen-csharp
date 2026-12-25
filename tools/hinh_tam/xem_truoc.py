#!/usr/bin/env python3
"""Ghep bo hinh thanh canh game de xem truoc: unity/hinh-tam-ngay.png, unity/hinh-tam-dem.png (trang Game cua toi dung hai anh nay).
Chay: python3 tools/hinh_tam/xem_truoc.py [phong cach] [thu muc ra]
"""
import os, sys
import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import do_vat as d, nhan_vat as n, ve  # noqa: E402

W, H, DAT = 1136, 640, 520  # camera Size 5; DAT: mat via he


def canh(dem):
    h = ve.Hinh(W, H); b = "dem" if dem else "ngay"
    neo = lambda k, x, y=DAT + 8, lat=False: h.dan(k.a[:, ::-1] if lat else k.a, x - k.w // 2, y - k.h)
    h.dan(d.nen("sky", b)[0], -100, -80)
    h.dan(d.nen("far", b)[0], -60, DAT - 370); h.dan(d.nen("near", b)[0], -30, DAT - 250)
    truoc = h.a.copy()
    if dem:
        neo(d.nha("base")[0], 150); neo(d.den()[0], 330); neo(d.nho("barrel")[0], 285); neo(d.nho("tree")[0], 1010)
    else:
        for i, t in enumerate(("church", "supermarket", "base", "gas")):
            neo(d.nha(t)[0], 60 + i * 340)
        neo(d.den()[0], 575); neo(d.nho("hydrant")[0], 232); neo(d.nho("trash")[0], 556); neo(d.nho("bench")[0], 230 + 680)
    for x in range(0, W, 64):
        h.dan(d.dat("top")[0], x, DAT); h.dan(d.dat("line")[0], x, DAT + 64)
    dong = {t: v for t, (_, _, v) in n.dong_tac_nguoi().items()}; Zt = {t: {k: v[2] for k, v in n.dong_tac_zombie(t).items()} for t in n.ZOMBIE}
    ng = lambda t, i=0, ai="player": n.ve(n.NGUOI[ai], dong[t][i]); z = lambda t, k, i: n.ve(n.ZOMBIE[t], Zt[t][k][i])
    sang = np.zeros((H, W), bool)
    if dem:
        neo(d.wall(False)[1], 470); neo(d.spike()[0], 575, DAT + 9); neo(d.bear()[0], 660, DAT + 9)
        p = ng("shotgun_shoot", 1); neo(p, 400, DAT + 10); neo(ng("pistol_idle", 0, "survivor_a"), 330, DAT + 10)
        for t, k, i, x in (("walker", "attack", 2, 518), ("walker_b", "walk", 2, 640), ("runner", "run", 2, 720), ("worker", "walk", 5, 790), ("tank", "walk", 2, 900), ("police", "walk", 0, 985), ("walker", "walk", 6, 1040), ("runner", "run", 6, 1095)):
            neo(z(t, k, i), x, DAT + 10, True)
        k = ~np.all(h.a == truoc, axis=2); h.a[k, :3] = (h.a[k, :3] * np.array([.46, .5, .74])).astype(np.uint8)
        r = np.hypot((h.X - 430) / 190, (h.Y - DAT + 30) / 120); m = k & (r < 1); h.a[m, :3] = np.minimum(255, h.a[m, :3] * (1 + .9 * (1 - r[m]))[:, None]).astype(np.uint8)
        neo(d.hieu_ung("muzzle")[1], 444, DAT - 5)
        for x in (555, 610, 690):
            h.dan(d.hieu_ung("bullet")[0], x, DAT - 26)
        h.dan(d.hieu_ung("blood")[2], 632, DAT - 38)
    else:
        neo(d.xe()[0], 860, DAT + 20); neo(ng("axe_walk", 2), 640, DAT + 10); neo(z("doctor", "walk", 2), 330, DAT + 10); neo(z("walker_b", "walk", 6), 1080, DAT + 10, True)
    # giao dien
    h.dan(d.ui("bar_frame")[0], 16, 16); h.dan(d.ui("bar_hp")[0].a[:, :84 if dem else 120], 20, 20)
    ap, dan = d.ui("ap"), d.ui("bullet")
    for i in range(12):
        h.dan(ap[0 if not dem and i < 8 else 1], 16 + i * 15, 38); h.dan(dan[0 if i < 7 else 1], 16 + i * 10, 68)
    h.dan(d.ui("moon" if dem else "sun")[0], W - 48, 14)
    for i, t in enumerate(("pistol", "shotgun", "knife", "axe", "medkit", "wood")):
        x = W // 2 - 126 + i * 42; h.dan(d.ui("slot_selected" if i == (1 if dem else 3) else "slot")[0], x, H - 48); h.dan(d.icon(t)[0], x + 4, H - 44)
    return h.anh().convert("RGB")


if __name__ == "__main__":
    ve.chon(sys.argv[1] if len(sys.argv) > 1 else None)
    ra = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "unity")
    for ten, dem in (("ngay", False), ("dem", True)):
        im = canh(dem); im.resize((W * 2, H * 2), Image.NEAREST).quantize(255).save(os.path.join(ra, f"hinh-tam-{ten}.png"), optimize=True)
