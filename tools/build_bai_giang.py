#!/usr/bin/env python3
"""tools/bai_giang/<id>.md -> thay phan bai giang <id> trong content/*.txt

- <id>.md: toan bo khoi bai giang, bat dau bang dong '--- LESSON <id> | Tieu de' (hoac THEORY),
  co the co dong VIDEO:. Mot dong chi gom '{{ten}}' se duoc thay bang hinh SVG ten do.
- figs_<id>.py: khai bao FIGS = dict(ten=ham_ve, ...); moi ham tra ve mot chuoi <svg> mot dong.
  Ham ve dung chung nam o hinh_chung.py.
- khoi ':::chay' (khung chay tung dong): than khoi duoc thay bang cac buoc da ghi san trong chay.json (tao bang build_chay.py).
Chay: python3 tools/build_bai_giang.py [id ...]   (khong ghi id = tat ca), roi python3 tools/build_lessons.py
"""
import glob, importlib.util, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, "tools", "bai_giang")
sys.path.insert(0, DIR)


def load_figs(lid):
    p = os.path.join(DIR, f"figs_{lid}.py")
    if not os.path.exists(p):
        return {}
    spec = importlib.util.spec_from_file_location(f"figs_{lid}", p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return {k: f() for k, f in mod.FIGS.items()}


def chen_chay(lid, tpl):
    from build_chay import BLOCK, KHO, key
    if ":::chay" not in tpl:
        return tpl
    kho = json.load(open(KHO, encoding="utf-8"))

    def doi(m):
        k = key(m[2])
        if k not in kho:
            sys.exit(f"{lid}: khung chay «{m[1]}» moi hoac da sua, hay chay python3 tools/build_chay.py truoc (can .NET SDK)")
        return f":::chay {m[1]}\n{json.dumps(kho[k], ensure_ascii=False, separators=(',', ':'))}\n:::"
    return BLOCK.sub(doi, tpl)


def build(lid):
    figs = load_figs(lid)
    tpl = open(os.path.join(DIR, f"{lid}.md"), encoding="utf-8").read()
    tpl = chen_chay(lid, tpl)
    missing = [m for m in re.findall(r"^\{\{(\w+)\}\}$", tpl, re.M) if m not in figs]
    if missing:
        sys.exit(f"{lid}: thieu hinh {missing}")
    body = re.sub(r"^\{\{(\w+)\}\}$", lambda m: figs[m.group(1)], tpl, flags=re.M).rstrip("\n") + "\n"
    head = re.compile(rf"^--- (LESSON|THEORY) {re.escape(lid)} \|", re.M)
    for path in sorted(glob.glob(os.path.join(ROOT, "content", "*.txt"))):
        s = open(path, encoding="utf-8").read()
        m = head.search(s)
        if not m:
            continue
        a = m.start()
        nxt = re.compile(r"^(--- |=== )", re.M).search(s, a + 4)
        b = nxt.start() if nxt else len(s)
        open(path, "w", encoding="utf-8").write(s[:a] + body + ("\n" if nxt and s[b:b + 3] == "===" else "") + s[b:])
        return os.path.relpath(path, ROOT)
    sys.exit(f"{lid}: khong tim thay bai trong content/")


if __name__ == "__main__":
    ids = sys.argv[1:] or sorted(os.path.basename(p)[:-3] for p in glob.glob(os.path.join(DIR, "*.md")))
    for lid in ids:
        print(lid, "->", build(lid))
