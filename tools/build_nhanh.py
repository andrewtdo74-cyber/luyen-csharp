#!/usr/bin/env python3
"""tools/cau_nhanh/*.txt -> data/nhanh.json (cau hoi ngan cho trang "10 phut", #nhanh)

Dinh dang:
  === t1a                       bai hoc ma cac cau ben duoi thuoc ve (chi hoi khi da hoc xong bai do)
  --- 01 DOAN thieu-dong        <so cau trong bai> <loai> <loai loi trong LOAI_LOI cua ke-hoach.js>
  code (0..n dong)
  ? cau hoi                     bo trong thi dung cau mac dinh cua loai
  + dap an dung / - dap an sai  ky tu ⏎ = xuong dong
  DONG: 2 / SUA: dong da sua    chi loai LOI (cham vao dong sai)
  RA: ket qua dung              DIEN: ket qua khi dien dung. LOI: loi logic (code van chay nhung ra sai)
  GO: 5                         nguoi dung go gi khi chay (chi de verify_nhanh.py chay thu)
  VISAO: giai thich
Loai: DOAN (doan ket qua), LOI (tim dong sai), DIEN (dien vao ___), HOI (cau hoi thuong).
Ma cau "<bai>-<so>" la khoa luu tien do (S.lt.nhanh.q), dung doi hay dung lai so da co.
Chay: python3 tools/build_nhanh.py, roi python3 tools/verify_nhanh.py
"""
import glob, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOAI_LOI = {"hoa-thuong", "khoang-trang", "dau-cau", "co-dau", "con-so", "thieu-dong", "thua-dong", "noi-dung"}
MAC_DINH = {
    "DOAN": "Chương trình in ra gì?",
    "LOI": "Một dòng bị lỗi nên chương trình không chạy. Bạn chạm vào dòng đó.",
    "DIEN": "Chọn phần còn thiếu ở chỗ ___",
}
KHOA = {"DONG": "dong", "SUA": "sua", "RA": "ra", "GO": "go", "VISAO": "vi"}


def doc_cau(bai, dau, than):
    m = re.fullmatch(r"(\d\d) (DOAN|LOI|DIEN|HOI) (\S+)", dau.strip())
    if not m or m[3] not in LOAI_LOI:
        sys.exit(f"{bai}: dau cau sai: {dau}")
    q, code, chon = {"id": f"{bai}-{m[1]}", "bai": bai, "k": m[2].lower(), "loi": m[3]}, [], []
    for ln in than.rstrip("\n").split("\n"):
        k = re.match(r"(DONG|SUA|RA|GO|VISAO): ?(.*)", ln)
        if k:
            q[KHOA[k[1]]] = k[2].replace("⏎", "\n")
        elif ln.startswith("? "):
            q["hoi"] = ln[2:]
        elif ln[:2] in ("+ ", "- "):
            chon.append((ln[0] == "+", ln[2:].replace("⏎", "\n")))
        elif ln.strip():
            code.append(ln)
    q.setdefault("hoi", MAC_DINH.get(m[2]))
    if code:
        q["code"] = "\n".join(code)
    if m[2] == "LOI":
        q["dong"] = int(q.get("dong", 0)) - 1
        if not (0 <= q["dong"] < len(code) and q.get("sua")) or chon:
            sys.exit(f"{q['id']}: cau LOI can DONG hop le va SUA, khong co lua chon")
    else:
        if [d for d, _ in chon].count(True) != 1 or not 3 <= len(chon) <= 4 or len({c for _, c in chon}) != len(chon):
            sys.exit(f"{q['id']}: can 3-4 lua chon khac nhau va dung 1 dap an")
        q["chon"] = [c for _, c in chon]
        q["dung"] = [d for d, _ in chon].index(True)
    if m[2] == "DIEN" and ("___" not in q.get("code", "") or "ra" not in q):
        sys.exit(f"{q['id']}: cau DIEN can ___ va RA")
    if not q.get("vi") or not q["hoi"]:
        sys.exit(f"{q['id']}: thieu VISAO hoac cau hoi")
    return q


def tat_ca():
    bai_co = {l["id"] for l in json.load(open(os.path.join(ROOT, "data", "lessons.json"), encoding="utf-8"))["lessons"]}
    out = []
    for p in sorted(glob.glob(os.path.join(ROOT, "tools", "cau_nhanh", "*.txt"))):
        for phan in re.split(r"^=== ", open(p, encoding="utf-8").read(), flags=re.M)[1:]:
            bai, _, than = phan.partition("\n")
            if bai.strip() not in bai_co:
                sys.exit(f"Khong co bai hoc {bai}")
            for c in re.split(r"^--- ", than, flags=re.M)[1:]:
                dau, _, t = c.partition("\n")
                out.append(doc_cau(bai.strip(), dau, t))
    if len({q["id"] for q in out}) != len(out):
        sys.exit("Trung ma cau")
    return out


if __name__ == "__main__":
    cau = tat_ca()
    web = [{k: v for k, v in q.items() if k not in ("ra", "go")} for q in cau]  # ra, go chi de chay thu
    with open(os.path.join(ROOT, "data", "nhanh.json"), "w", encoding="utf-8") as f:
        f.write('{"cau":[\n' + ",\n".join(json.dumps(q, ensure_ascii=False) for q in web) + "\n]}\n")
    print(f"data/nhanh.json: {len(cau)} cau, {len({q['bai'] for q in cau})} bai hoc")
