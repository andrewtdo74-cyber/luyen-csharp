#!/usr/bin/env python3
"""tools/kiem_tra/cau-hoi-*.txt -> data/kiem-tra.json (cau trac nghiem cua bai kiem tra cuoi level).

Cach viet mot cau:
  --- t5a.1 | loai        ma cau = <bai hoc>.<so>; la khoa luu ket qua, dung doi sau khi da dua len
  HOI: cau hoi            (khong bat buoc, mac dinh "Chương trình in ra gì?")
  IN: 5 | 7               (khong bat buoc) nhung dong nguoi dung go
  code C#...
  * dap an dung           nhieu dong in ra noi bang " / ", dong trong viet "(dòng trống)"
  - dap an sai            (dung 3 cau, trang web tu tron thu tu)
  WHY: giai thich, chi hien sau khi nop bai
Loai (de verify_kiem_tra.py chay thu): bo trong = in ra dung dap an; "loi N" = khong bien dich duoc, loi dau tien o dong N;
"sap TenLoi" = chay thi dung vi loi do; "ly" = cau ly thuyet, co code thi phai bien dich duoc.
Moi bai hoc can it nhat MOI_BAI cau, de lan lam lai co bo cau khac.
Chay: python3 tools/build_kiem_tra.py, sau do python3 tools/verify_kiem_tra.py
"""
import glob, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MOI_BAI = 4


def doc():
    ds, loi = [], []
    for f in sorted(glob.glob(os.path.join(ROOT, "tools", "kiem_tra", "*.txt"))):
        for khoi in re.split(r"^--- ", open(f, encoding="utf-8").read(), flags=re.M)[1:]:
            dau, *dong = khoi.rstrip("\n").split("\n")
            ma, _, loai = (x.strip() for x in dau.partition("|"))
            c = {"id": ma, "ls": ma.split(".")[0], "loai": loai, "hoi": "Chương trình in ra gì?", "vao": [], "code": [], "chon": [], "sao": ""}
            dung = 0
            for d in dong:
                if d.startswith("HOI: "): c["hoi"] = d[5:]
                elif d.startswith("IN: "): c["vao"] = d[4:].split(" | ")
                elif d.startswith("WHY: "): c["sao"] = d[5:]
                elif d.startswith("* "): c["chon"].insert(0, d[2:]); dung += 1
                elif d.startswith("- "): c["chon"].append(d[2:])
                else: c["code"].append(d)
            c["code"] = "\n".join(c["code"]).strip("\n")
            if dung != 1 or len(c["chon"]) != 4 or len(set(c["chon"])) != 4: loi.append(f"{ma}: can dung 1 dap an dung va 3 dap an sai khac nhau")
            if not c["sao"]: loi.append(f"{ma}: thieu WHY")
            if loai != "ly" and not c["code"]: loi.append(f"{ma}: thieu code")
            ds.append(c)
    ma = [c["id"] for c in ds]
    loi += [f"{m}: trung ma" for m in sorted({m for m in ma if ma.count(m) > 1})]
    bai = [l["id"] for l in json.load(open(os.path.join(ROOT, "data", "lessons.json"), encoding="utf-8"))["lessons"] if l["level"] > 0]
    loi += [f"{b}: moi co {sum(c['ls'] == b for c in ds)} cau, can {MOI_BAI}" for b in bai if sum(c["ls"] == b for c in ds) < MOI_BAI]
    loi += [f"{c['id']}: khong co bai hoc {c['ls']}" for c in ds if c["ls"] not in bai]
    return ds, loi


def main():
    ds, loi = doc()
    if loi: sys.exit("\n".join(loi))
    # dap an dung luon o vi tri 0
    ra = [{k: c[k] for k in ("id", "ls", "hoi", "code", "chon", "sao") if c[k]} for c in ds]
    out = os.path.join(ROOT, "data", "kiem-tra.json")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write("[\n" + ",\n".join(json.dumps(c, ensure_ascii=False) for c in ra) + "\n]\n")
    print(f"OK: {len(ra)} cau -> {out}")


if __name__ == "__main__":
    main()
