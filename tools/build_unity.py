#!/usr/bin/env python3
"""tools/bai_giang_unity/uNN.md + figs_uNN.py -> data/unity-lessons.json

Khoa Unity tach rieng khoi data/lessons.json, nen ke hoach hang ngay va thong ke C# khong bi anh huong.
Dau file uNN.md: cac dong 'KHOA: gia tri' (TOMTAT, NGUON, VIDEO). Sau do la cac phan:
  === HIEU | CODE | LOI | KIEMTRA     markdown giong bai giang C# (them khung ':::canh' keo so sanh canh truoc/sau)
  === LAM                             moi buoc: '--- BUOC <ma> | <ten>' roi markdown
  === TULAM | VENHA                   moi bai: '--- BAI <ma> | <ten> | <1-3 sao>' roi markdown, 'GOIY:' (nhieu lan), 'GIAI:'
                                      dong dau 'GAME: <ma viec>' = bai nay chinh la viec do trong tools/game_unity/viec.txt (danh dau chung)
                                      Bai tap lam thang trong project game ZombieTown cua Andrew, lay so lieu tu data/game-unity.json.
Ma buoc/bai la khoa luu tien do (S.lt.uNN.done), dung doi ma da co. Dong '{{ten}}' = hinh trong figs_uNN.py.
Hinh can anh PNG that thi ghi anh vao unity/hinh-bai/ (vi du anh_u06.py) roi nhung bang <image href=...> trong SVG.
Buoi chua co file uNN.md van co trang khung (chi phan C# nen on trong ON_CSHARP).
Tab 'On C#' (10-15 phut truoc buoi hoc) nam o file rieng on_uNN.md, co duoc ca khi chua co uNN.md:
  PHUT: 12, TOINAY: <toi nay dung vao viec gi>
  === Y <ten>       moi y mot muc, markdown. Khoi ```csharp dung ngay truoc ```text = chuong trinh va ket qua chay (verify_on.py kiem tra)
  === HOI           moi cau: '--- <cau hoi>', code (neu co), '- sai' / '+ dung', 'VISAO: <giai thich>'
  === LAM <ten>     bai lam nhanh trong Rider: markdown, 'GOIY:' (nhieu lan), 'GIAI:'
Chay: python3 tools/build_unity.py
"""
import glob, importlib.util, json, os, random, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, "tools", "bai_giang_unity")
sys.path[:0] = [os.path.join(ROOT, "tools", "bai_giang"), DIR]

# buoi -> bai C# nen on truoc (ma bai trong data/lessons.json)
ON_CSHARP = {
    1: ["t1a", "t1c", "t11a"], 2: ["t2a", "t3b", "t5a", "t9a"], 3: ["t2a", "t5a", "t6a", "t9a"],
    4: ["t11a", "t11b", "t12a"], 5: ["t5a", "t6a", "t10a"], 6: ["t2a", "t5a"], 7: ["t2a", "t5a"],
    8: ["t3a", "t3b"], 9: ["t9a", "t11a", "t12a"], 10: ["t5a", "t9a"], 11: ["t5a", "t9a"],
    12: ["t5a", "t9b"], 13: ["t13d", "t11b"], 14: ["t5a", "t6a", "t15a"], 15: ["t15a", "t5b", "t12b"],
    16: ["t7a", "t9a"], 17: ["t6a", "t10a"], 18: ["t5a", "t6a", "t11a"], 19: ["t9a", "t14a"],
    20: ["t5a"], 21: ["t8a"], 22: ["t7a", "t6a"], 23: ["t9a"], 24: ["t5a", "t9a"], 25: ["t5b", "t15a"],
    26: ["t14a", "t16b"], 27: ["t12b"], 28: ["t11b", "t12a"], 29: ["t10b", "t13d"], 30: ["t13c", "t13d"],
    31: ["t9a", "t12a"], 32: ["t10a", "t12b", "t16b"], 33: ["t11b", "t12b"], 34: ["t11b", "t12b"],
    35: ["t11b", "t12b"], 36: ["t16b"],
}
MD = {"HIEU": "hieu", "CODE": "code", "LOI": "loi", "KIEMTRA": "kiem_tra"}
SAO = re.compile(r"^[123]$")


def figs(uid):
    p = os.path.join(DIR, f"figs_{uid}.py")
    if not os.path.exists(p):
        return {}
    spec = importlib.util.spec_from_file_location(f"figs_{uid}", p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return {k: f() for k, f in mod.FIGS.items()}


def items(text, tag, uid):
    out = []
    for part in re.split(rf"^--- {tag} ", text, flags=re.M)[1:]:
        head, _, body = part.partition("\n")
        f = [x.strip() for x in head.split("|")]
        it = {"id": f[0], "ten": f[1]}
        if tag == "BAI":
            if len(f) < 3 or not SAO.match(f[2]):
                sys.exit(f"{uid}: bai {f[0]} thieu so sao 1-3")
            it["sao"] = int(f[2])
            g = re.match(r"\s*GAME: *(\S+)\n", body)
            if g:
                it["game"], body = g.group(1), body[g.end():]
            body, _, giai = body.partition("\nGIAI:\n")
            body, *goi_y = re.split(r"^GOIY:\s*", body, flags=re.M)
            it["goi_y"] = [g.strip() for g in goi_y]
            if giai.strip():
                it["giai"] = giai.strip()
        it["md"] = body.strip()
        out.append(it)
    return out


def build(path):
    uid = os.path.basename(path)[:-3]
    src, F = open(path, encoding="utf-8").read(), figs(uid)
    miss = [m for m in re.findall(r"^\{\{(\w+)\}\}$", src, re.M) if m not in F]
    if miss:
        sys.exit(f"{uid}: thieu hinh {miss}")
    src = re.sub(r"^\{\{(\w+)\}\}$", lambda m: F[m.group(1)], src, flags=re.M)
    head, *parts = re.split(r"^=== ", src, flags=re.M)
    o = {"soan": True}
    for k, v in re.findall(r"^([A-Z]+): *(.*)$", head, re.M):
        if v:
            o[k.lower()] = v
    for p in parts:
        name, _, body = p.partition("\n")
        name = name.strip()
        if name in MD: o[MD[name]] = body.strip()
        elif name == "LAM": o["buoc"] = items(body, "BUOC", uid)
        elif name == "TULAM": o["tu_lam"] = items(body, "BAI", uid)
        elif name == "VENHA": o["ve_nha"] = items(body, "BAI", uid)
        else: sys.exit(f"{uid}: phan la '{name}'")
    ids = [x["id"] for k in ("buoc", "tu_lam", "ve_nha") for x in o.get(k, [])]
    if len(ids) != len(set(ids)):
        sys.exit(f"{uid}: trung ma buoc/bai")
    return uid, o


def goi_y_giai(body):
    body, _, giai = body.partition("\nGIAI:\n")
    body, *goi_y = re.split(r"^GOIY:\s*", body, flags=re.M)
    return {"md": body.strip(), "goi_y": [g.strip() for g in goi_y], "giai": giai.strip()}


def on_tap(path):
    ten = os.path.basename(path)
    src = open(path, encoding="utf-8").read().replace("\n```\n```text\n", "\n```\nKết quả chạy:\n```text\n")
    head, *parts = re.split(r"^=== ", src, flags=re.M)
    kv = dict(re.findall(r"^([A-Z]+): *(.+)$", head, re.M))
    o = {"phut": int(kv["PHUT"]), "toinay": kv["TOINAY"], "y": [], "hoi": []}
    for p in parts:
        dau, _, body = p.partition("\n")
        if dau.startswith("Y "): o["y"].append({"ten": dau[2:].strip(), "md": body.strip()})
        elif dau.startswith("LAM "): o["lam"] = {"ten": dau[4:].strip(), **goi_y_giai(body)}
        elif dau.strip() == "HOI":
            for q in re.split(r"^--- ", body, flags=re.M)[1:]:
                q, _, why = q.partition("\nVISAO:")
                opts = re.findall(r"^([-+]) (.+)$", q, re.M)
                if [k for k, _ in opts].count("+") != 1 or not why.strip():
                    sys.exit(f"{ten}: cau hoi can dung 1 dap an '+' va co VISAO: {q[:50]}")
                random.Random(f"{ten}{len(o['hoi'])}").shuffle(opts)  # tron thu tu dap an, nen VISAO khong duoc viet kieu 'dong thu ba'
                o["hoi"].append({"md": re.split(r"^[-+] ", q, maxsplit=1, flags=re.M)[0].strip(), "chon": [t.strip() for _, t in opts],
                                 "dung": [k for k, _ in opts].index("+"), "vi_sao": why.strip()})
        else: sys.exit(f"{ten}: phan la '{dau}'")
    if not (o["y"] and o["hoi"] and "lam" in o):
        sys.exit(f"{ten}: can du ba phan Y, HOI, LAM")
    return o


if __name__ == "__main__":
    co = {l["id"] for l in json.load(open(os.path.join(ROOT, "data", "lessons.json"), encoding="utf-8"))["lessons"]}
    out = {f"u{n:02d}": {"on": ids} for n, ids in ON_CSHARP.items()}
    la = [i for v in out.values() for i in v["on"] if i not in co]
    if la:
        sys.exit(f"ON_CSHARP co ma bai khong ton tai: {la}")
    for p in sorted(glob.glob(os.path.join(DIR, "u[0-9][0-9].md"))):
        uid, o = build(p)
        out[uid].update(o)
        print(uid, len(o.get("buoc", [])), "buoc,", len(o.get("tu_lam", [])), "tu lam,", len(o.get("ve_nha", [])), "ve nha")
    for p in sorted(glob.glob(os.path.join(DIR, "on_u[0-9][0-9].md"))):
        uid = os.path.basename(p)[3:-3]
        out[uid]["onc"] = on_tap(p)
        print(uid, "on C#:", len(out[uid]["onc"]["y"]), "y,", len(out[uid]["onc"]["hoi"]), "cau hoi")
    viec = {v["id"] for m in json.load(open(os.path.join(ROOT, "data", "game-unity.json"), encoding="utf-8"))["moc"] for v in m["viec"]}
    noi = [x["game"] for o in out.values() for k in ("tu_lam", "ve_nha") for x in o.get(k, []) if "game" in x]
    if set(noi) - viec or len(noi) != len(set(noi)):
        sys.exit(f"GAME: ma viec khong co hoac bi trung: {noi}")
    with open(os.path.join(ROOT, "data", "unity-lessons.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
