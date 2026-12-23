"""Sinh data/game-unity.json cho trang "Game cua toi" (#u-game).
Dung: python3 tools/build_game.py <file GDD .docx>   (can pandoc)
- Danh sach viec lay tu tools/game_unity/viec.txt (viet tay, gan voi buoi hoc).
- So lieu va noi dung thiet ke, danh sach asset lay thang tu GDD. Khong co file GDD thi chi sinh danh sach viec.
Ma viec / ma asset la khoa luu tien do (S.lt.ugame.done): doi ten viec duoc, dung doi ma."""
import json, os, re, subprocess, sys, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def slug(s):
    s = unicodedata.normalize("NFD", s.replace("đ", "d").replace("Đ", "D"))
    return re.sub(r"[^a-z0-9]+", "-", "".join(c for c in s if not unicodedata.combining(c)).lower()).strip("-")


def viec():
    out = []
    for l in open(os.path.join(ROOT, "tools/game_unity/viec.txt"), encoding="utf-8"):
        l = l.strip()
        if not l or l.startswith("#"):
            continue
        if l.startswith("=="):
            i, ten, y = [x.strip() for x in l[2:].split("|")]
            out.append({"id": i, "ten": ten, "y": y, "viec": []})
        else:
            i, b, ten, xong = [x.strip() for x in l.split("|")]
            out[-1]["viec"].append({"id": i, "buoi": None if b == "-" else int(b), "ten": ten, "xong": xong})
    ids = [v["id"] for m in out for v in m["viec"]]
    assert len(ids) == len(set(ids)), "trung ma viec"
    return out


def gdd(path):
    s = subprocess.run(["pandoc", path, "-t", "gfm", "--wrap=none"], capture_output=True, text=True, check=True).stdout
    s = re.sub(r"\\([\[\]_*<>#|])", r"\1", s).replace("<!-- -->\n", "")
    s = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"\1", s)  # md() cua trang khong co chu nghieng
    ten = re.search(r"^# (.*?)( - GDD)?$", s, re.M).group(1)
    ngay = re.search(r"cập nhật (.*)$", s, re.M)
    phan, asset = [], []
    for p in re.split(r"^## ", s, flags=re.M)[1:]:
        t, _, b = p.partition("\n")
        t = t.strip()
        if t == "Lộ trình":
            continue
        for m in re.finditer(r"^- \[ \] (.*)$", b, re.M):
            k = re.match(r"\*\*(.*?):?\*\*:?\s*(.*)", m.group(1))
            asset.append({"id": "as-" + slug(k.group(1))[:40], "ten": k.group(1), "md": m.group(1)})
        b = re.sub(r"^- \[ \] .*\n?", "", b, flags=re.M)
        b = re.sub(r"^\|.*$", lambda m: re.sub(r"-{4,}", "---", re.sub(r" {2,}", " ", m.group(0))), b, flags=re.M)
        # khoi xuong dong cung (so do map, cay thu muc) -> khoi code
        b = re.sub(r"(?:^.+  \n)+^.+$", lambda m: "```text\n" + re.sub(r"  $", "", m.group(0), flags=re.M) + "\n```", b, flags=re.M)
        b = re.sub(r"^(\d+\.|-) +", r"\1 ", b, flags=re.M)
        while True:  # danh sach thua dong trong -> lien mach
            c = re.sub(r"^((?:-|\d+\.) .*)\n\n+(?=(?:-|\d+\.) )", r"\1\n", b, flags=re.M)
            if c == b:
                break
            b = c
        phan.append({"id": slug(t), "ten": t, "md": re.sub(r"\n{3,}", "\n\n", b).strip()})
    return {"ten": ten, "cap_nhat": ngay.group(1) if ngay else "", "tai_lieu": phan, "asset": asset}


if __name__ == "__main__":
    o = {"ten": "Zombie Town Survival", **(gdd(sys.argv[1]) if len(sys.argv) > 1 else {}), "moc": viec()}
    with open(os.path.join(ROOT, "data", "game-unity.json"), "w", encoding="utf-8") as f:
        json.dump(o, f, ensure_ascii=False, indent=1)
    print(len(o["moc"]), "moc,", sum(len(m["viec"]) for m in o["moc"]), "viec,", len(o.get("asset", [])), "asset,", len(o.get("tai_lieu", [])), "phan tai lieu")
