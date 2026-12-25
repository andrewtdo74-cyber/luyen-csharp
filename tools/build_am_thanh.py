#!/usr/bin/env python3
"""Tong hop bo am thanh tam cho Town 1 va dong goi:
  unity/ZombieTown-AmThanhTam.unitypackage  goi de Import vao Unity (file .ogg)
  unity/am-thanh/*.mp3                      ban nghe thu tren trang Game cua toi
  data/am-thanh.json                        danh sach tieng cho trang do

Tieng dong o tools/am_thanh/tieng.py, nhac o nhac.py, canh nghe thu o nghe_thu.py. Khong sua tay file am thanh.
GUID tinh tu duong dan nen co dinh: nhap goi moi thi tieng da keo vao game tu doi. Can numpy va ffmpeg.
Chay: python3 tools/build_am_thanh.py [--wav THU_MUC]
  --wav: xuat them file WAV goc de nghe hoac sua bang phan mem khac.
"""
import argparse, glob, gzip, hashlib, io, json, os, subprocess, sys, tarfile, wave
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools", "am_thanh"))
import nghe_thu, nhac, tieng  # noqa: E402
from tong_hop import SR  # noqa: E402

GOC = "Assets/_Game/Audio/AmThanhTam"
OUT = os.path.join(ROOT, "unity", "ZombieTown-AmThanhTam.unitypackage")
WEB = os.path.join(ROOT, "unity", "am-thanh")
NHOM = {"Music": "Nhạc nền", "Weapons": "Vũ khí", "Player": "Player", "Zombies": "Zombie", "Building": "Wall và trap", "Loot": "Lúc đi loot", "Story": "Xe và radio", "UI": "Giao diện và báo hiệu"}
CANH = [("canh-ngay", nghe_thu.canh_ngay, 25, "Cảnh ban ngày", "Đi trên phố, vào nhà lục đồ, đánh một Walker bằng dao, còi hoàng hôn"),
        ("canh-dem", nghe_thu.canh_dem, 16, "Cảnh ban đêm", "Bắn Walker và Runner, Tank phá wall, qua đêm")]
DUOI = "  userData: \n  assetBundleName: \n  assetBundleVariant: \n"


def bam(s):
    return hashlib.md5(("am-thanh-tam:" + s).encode()).hexdigest()


def meta_am(guid, la_nhac):
    """Tieng ngan giai nen san (PCM) de bam la keu ngay; nhac doc dan tu dia (Streaming, Vorbis)."""
    return f"""fileFormatVersion: 2
guid: {guid}
AudioImporter:
  externalObjects: {{}}
  serializedVersion: 7
  defaultSettings:
    serializedVersion: 2
    loadType: {2 if la_nhac else 0}
    sampleRateSetting: 0
    sampleRateOverride: 44100
    compressionFormat: {1 if la_nhac else 0}
    quality: {.7 if la_nhac else 1}
    conversionMode: 0
    preloadAudioData: 1
  platformSettingOverrides: {{}}
  forceToMono: 0
  normalize: 1
  loadInBackground: 0
  ambisonic: 0
  3D: 1
{DUOI}"""


def wav(x):
    b = io.BytesIO()
    with wave.open(b, "wb") as w:
        w.setnchannels(1 if x.ndim == 1 else 2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x.clip(-1, 1) * 32767).round().astype("<i2").tobytes())
    return b.getvalue()


def nen(x, *lenh):
    return subprocess.run(["ffmpeg", "-v", "error", "-f", "wav", "-i", "-", "-map_metadata", "-1", "-fflags", "+bitexact", "-flags:a", "+bitexact", *lenh, "-"], input=wav(x), stdout=subprocess.PIPE, check=True).stdout


def lam_nhac(i):
    return nhac.BANG[i][2]()


def main():
    p = argparse.ArgumentParser(); p.add_argument("--wav"); a = p.parse_args()
    with ProcessPoolExecutor(2) as ex:
        viec = [ex.submit(lam_nhac, i) for i in range(len(nhac.BANG))]
        am = [(tm, k, x) for tm, k, _, x in tieng.tat_ca()]
        am = [(b[0], b[1], v.result()) for b, v in zip(nhac.BANG, viec)] + am
    theo_ten = {k: x for _, k, x in am}
    canh = [(k, nghe_thu.ghep(h, theo_ten, tu)) for k, h, tu, *_ in CANH]

    os.makedirs(WEB, exist_ok=True)
    for f in glob.glob(os.path.join(WEB, "*.mp3")):
        os.remove(f)
    with ThreadPoolExecutor() as ex:
        ogg = list(ex.map(lambda z: nen(z[2], "-c:a", "libvorbis", "-q:a", "4" if z[2].ndim > 1 else "6", "-f", "ogg"), am))
        mp3 = list(ex.map(lambda z: nen(z[-1], "-c:a", "libmp3lame", "-b:a", "112k" if z[-1].ndim > 1 else "80k", "-f", "mp3"), [*am, *canh]))
    for z, d in zip([*am, *canh], mp3):
        open(os.path.join(WEB, z[-2] + ".mp3"), "wb").write(d)
    if a.wav:
        os.makedirs(a.wav, exist_ok=True)
        for z in [*am, *canh]:
            open(os.path.join(a.wav, z[-2] + ".wav"), "wb").write(wav(z[-1]))

    giay = lambda k: round(len(theo_ten[k]) / SR, 1)
    bang = [(tm, k, 1, 1, nhan, khi) for tm, k, _, nhan, khi in nhac.BANG] + [(tm, k, n, lap, nhan, khi) for tm, k, n, _, lap, nhan, khi in tieng.BANG]
    json.dump(dict(canh=[dict(f=k, ten=t, mo=m) for k, _, _, t, m in CANH],
                   nhom=[dict(ten=NHOM[g], thu_muc=g, tieng=[dict(f=k, n=n, lap=lap, nhan=nhan, khi=khi, giay=giay(k if n == 1 else k + "_1")) for tm, k, n, lap, nhan, khi in bang if tm == g]) for g in NHOM]),
              open(os.path.join(ROOT, "data", "am-thanh.json"), "w"), ensure_ascii=False, indent=1)

    muc = {GOC: None}  # duong dan -> (du lieu, meta); None la thu muc
    for (tm, k, x), d in zip(am, ogg):
        duong = f"{GOC}/{tm}/{k}.ogg"; muc[f"{GOC}/{tm}"] = None; muc[duong] = (d, meta_am(bam(duong), x.ndim > 1))
    raw = io.BytesIO()
    with tarfile.open(fileobj=raw, mode="w", format=tarfile.USTAR_FORMAT) as tar:
        def them(ten, data=None):
            i = tarfile.TarInfo(ten)
            i.type, i.mode, i.size = (tarfile.DIRTYPE, 0o755, 0) if data is None else (tarfile.REGTYPE, 0o644, len(data))
            tar.addfile(i, None if data is None else io.BytesIO(data))
        for d in sorted(muc):
            g = bam(d); x = muc[d]; them(g)
            if x:
                them(g + "/asset", x[0])
            them(g + "/asset.meta", (x[1] if x else f"fileFormatVersion: 2\nguid: {g}\nfolderAsset: yes\nDefaultImporter:\n  externalObjects: {{}}\n{DUOI}").encode())
            them(g + "/pathname", d.encode())
    with open(OUT, "wb") as f, gzip.GzipFile("", "wb", fileobj=f, mtime=0) as g:
        g.write(raw.getvalue())
    kb = lambda *f: sum(map(os.path.getsize, f)) // 1024
    print(f"{len(am)} file am thanh -> {os.path.relpath(OUT)} ({kb(OUT)} KB), ban nghe thu {kb(*glob.glob(os.path.join(WEB, '*.mp3')))} KB")


if __name__ == "__main__":
    main()
