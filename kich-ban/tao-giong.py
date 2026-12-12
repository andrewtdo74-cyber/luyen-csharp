# Tao giong doc AI tieng Viet cho kich ban video (Edge TTS, mien phi, khong can tai khoan).
# Cach chay (trong thu muc E:\Hoc CSharp):
#   pip install edge-tts
#   python kich-ban/tao-giong.py kich-ban/bai-1-2-write-writeline.md kich-ban/bai-1-2/voice
# Tu moi rieng cua tung bai: bang '## Phát âm thêm' trong kich ban (| chu | doc la |).
# Tuy chon:
#   --giong nu|nam     giong nu HoaiMy (mac dinh) hoac giong nam NamMinh
#   --toc-do -10%      toc do doc (mac dinh -10%, tuc 0,9x)
#   --canh 3,7         chi tao lai cac canh nay
#   --xem-truoc        chi in ra cau se doc, khong tao file
# Can ffmpeg: lay tu PATH, hoac dat bien moi truong FFMPEG=duong-dan-toi-ffmpeg.

import argparse, asyncio, os, re, shutil, subprocess, sys, tempfile

PHAT_AM_THEM = []
GIONG = {"nu": "vi-VN-HoaiMyNeural", "nam": "vi-VN-NamMinhNeural"}
NGHI_GIUA_DOAN = 0.5  # giay

# Thay chu tieng Anh bang cach doc tieng Viet (sua o day neu giong doc van sai).
PHAT_AM = [
    (r"Process finished with exit code 0", "Prô xét phi nít quít éc xít cốt dê rô"),
    (r"\bexpected\b", "ích xpéc tịt"),
    (r"C#", "Xi sáp"),
    (r"\bWriteLine\b", "Rai lai"),
    (r"\bWrite\b", "Rai"),
    (r"\bLine\b", "Lai"),
    (r"(?i)\bconsole\b", "Con xôn"),
    (r"\bRider\b", "Rai đờ"),
    (r"\bRun\b", "Ran"),
    (r"\bShift\b", "Síp"),
    (r"\bF10\b", "ép mười"),
    (r"\bControl\b", "Con trôn"),
    (r"\bDelete\b", "Đi lít"),
    (r"\bEnter\b", "En tơ"),
    (r"\bEnd\b", "En"),
]

def doc_phat_am_them(path):
    """Doc bang '## Phát âm thêm' trong kich ban: | chu | doc la |"""
    them, trong = [], False
    for dong in open(path, encoding="utf-8").read().splitlines():
        if dong.startswith("## "):
            trong = dong.strip().lower().startswith("## phát âm thêm")
            continue
        if trong and dong.startswith("|") and not re.match(r"^\|\s*-", dong):
            cot = [c.strip().strip("`") for c in dong.strip().strip("|").split("|")]
            if len(cot) >= 2 and cot[0] and cot[0].lower() not in ("chữ", "chu"):
                them.append((r"(?<!\w)" + re.escape(cot[0]) + r"(?!\w)", cot[1]))
    them.sort(key=lambda x: -len(x[0]))
    return them

def doc_kich_ban(path):
    """Tra ve {so_canh: [doan, ...]} tu cac khoi '> ...' sau '**Lời thoại:**'."""
    canh, hien_tai, trong_loi = {}, None, False
    for dong in open(path, encoding="utf-8").read().splitlines():
        m = re.match(r"^###\s+Cảnh\s+(\d+)", dong)
        if m:
            hien_tai, trong_loi = int(m.group(1)), False
            canh[hien_tai] = [[]]
            continue
        if hien_tai is None:
            continue
        if dong.startswith("**Lời thoại:**"):
            trong_loi = True
            continue
        if trong_loi and dong.startswith("**"):
            trong_loi = False
        if trong_loi and dong.startswith(">"):
            noi_dung = dong[1:].strip()
            if noi_dung:
                canh[hien_tai][-1].append(noi_dung)
            elif canh[hien_tai][-1]:
                canh[hien_tai].append([])
    return {k: [" ".join(d) for d in v if d] for k, v in canh.items() if any(v)}

def chia_manh(doan):
    """Tach doan theo [dung N giay] -> list cac ('noi', text) / ('nghi', giay)."""
    ket_qua = []
    for phan in re.split(r"`?\[dừng\s+(\d+(?:[.,]\d+)?)\s+giây\]`?", doan):
        if re.fullmatch(r"\d+(?:[.,]\d+)?", phan or ""):
            ket_qua.append(("nghi", float(phan.replace(",", "."))))
        elif phan and phan.strip():
            text = phan.strip().replace("`", "")
            for mau, thay in PHAT_AM_THEM + PHAT_AM:
                text = re.sub(mau, thay, text)
            ket_qua.append(("noi", text))
    return ket_qua

def ffmpeg_path():
    p = os.environ.get("FFMPEG") or shutil.which("ffmpeg")
    if not p:
        sys.exit("Khong tim thay ffmpeg. Cai ffmpeg hoac dat FFMPEG=duong-dan.")
    return p

def tao_im_lang(ff, giay, out):
    subprocess.run([ff, "-y", "-loglevel", "error", "-f", "lavfi", "-i",
                    "anullsrc=r=24000:cl=mono", "-t", str(giay), "-q:a", "4", out], check=True)

SO_LAN_THU = 40  # dich vu Edge TTS hay ngat ket noi theo tung dot: thu lai tung doan, cho lau dan

async def doc_co_thu_lai(edge_tts, text, giong, toc_do, out, meta):
    for lan in range(1, SO_LAN_THU + 1):
        try:
            # gioi han thoi gian: co luc ket noi treo, khong bao loi
            await asyncio.wait_for(edge_tts.Communicate(text, giong, rate=toc_do, boundary="WordBoundary").save(out, meta), 45 + len(text) / 10)
            if os.path.getsize(out) > 0:
                return
        except Exception as e:
            if lan == SO_LAN_THU:
                raise
            print(f"  thu lai lan {lan} ({type(e).__name__})", flush=True)
        await asyncio.sleep(2 if lan < 15 else 15)  # loi ngau nhien: thu lai ngay la duoc

def do_dai(ff, f):
    """Do dai file am thanh (giay), doc tu dong 'Duration:' cua ffmpeg."""
    r = subprocess.run([ff, "-hide_banner", "-i", f], capture_output=True, text=True, errors="ignore")
    m = re.search(r"Duration:\s*(\d+):(\d+):([\d.]+)", r.stderr)
    return int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3)) if m else 0.0

async def tao_canh(so, doan_list, thu_muc, giong, toc_do, ff):
    import edge_tts, json
    with tempfile.TemporaryDirectory() as tmp:
        files, metas, i = [], [], 0
        for d_idx, doan in enumerate(doan_list):
            if d_idx > 0:
                f = os.path.join(tmp, f"{i:03d}.mp3"); tao_im_lang(ff, NGHI_GIUA_DOAN, f); files.append(f); metas.append(None); i += 1
            for loai, gia_tri in chia_manh(doan):
                f = os.path.join(tmp, f"{i:03d}.mp3"); i += 1
                if loai == "nghi":
                    tao_im_lang(ff, gia_tri, f); metas.append(None)
                else:
                    meta = f[:-4] + ".jsonl"
                    await doc_co_thu_lai(edge_tts, gia_tri, giong, toc_do, f, meta)
                    metas.append(meta)
                    await asyncio.sleep(1)
                files.append(f)
        danh_sach = os.path.join(tmp, "list.txt")
        with open(danh_sach, "w", encoding="utf-8") as fl:
            for f in files:
                fl.write(f"file '{f}'\n")
        out = os.path.join(thu_muc, f"canh-{so:02d}.mp3")
        subprocess.run([ff, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", danh_sach,
                        "-ar", "24000", "-ac", "1", "-c:a", "libmp3lame", "-q:a", "3", out], check=True)
        # Moc thoi gian tung tu (giay, tinh tu dau file canh) -> canh-NN.words.json
        words, t0 = [], 0.0
        for f, meta in zip(files, metas):
            if meta and os.path.exists(meta):
                for dong in open(meta, encoding="utf-8"):
                    dong = dong.strip()
                    if not dong:
                        continue
                    m = json.loads(dong)
                    if m.get("type") == "WordBoundary":
                        s = t0 + m["offset"] / 1e7
                        words.append({"text": m["text"], "start": round(s, 3), "end": round(s + m["duration"] / 1e7, 3)})
            t0 += do_dai(ff, f)
        with open(os.path.join(thu_muc, f"canh-{so:02d}.words.json"), "w", encoding="utf-8") as fw:
            json.dump(words, fw, ensure_ascii=False, indent=0)
        print("Xong", out, f"({len(words)} tu)", flush=True)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("kich_ban"); ap.add_argument("thu_muc")
    ap.add_argument("--giong", default="nu", choices=GIONG)
    ap.add_argument("--toc-do", default="-10%")
    ap.add_argument("--canh", default="")
    ap.add_argument("--xem-truoc", action="store_true")
    a = ap.parse_args()
    global PHAT_AM_THEM
    PHAT_AM_THEM = doc_phat_am_them(a.kich_ban)
    canh = doc_kich_ban(a.kich_ban)
    chon = {int(x) for x in a.canh.split(",") if x.strip()} or set(canh)
    if a.xem_truoc:
        for so in sorted(chon):
            print(f"--- Canh {so}")
            for d in canh[so]:
                for loai, v in chia_manh(d):
                    print(f"  [{loai}] {v}")
        return
    os.makedirs(a.thu_muc, exist_ok=True)
    ff = ffmpeg_path()
    for so in sorted(chon):
        asyncio.run(tao_canh(so, canh[so], a.thu_muc, GIONG[a.giong], a.toc_do, ff))

if __name__ == "__main__":
    main()
