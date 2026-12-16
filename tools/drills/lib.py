"""Thu vien sinh kho bai luyen ngau nhien -> content/drills-*.txt

Moi mau: T(id, type, needs, title, diff, task=..., expect=..., sol=..., starter=..., hints=[...],
          rows=[{...}, ...], derive=lambda r: {...})
- Trong task/expect/sol/starter/hints/title dung {{ten}} cho gia tri thay doi theo boi canh.
- rows: moi dict la mot boi canh; derive (khong bat buoc) tinh them gia tri (tong, khung ke...).
- needs: "t1a" hoac "t1b+t1c" (bai tong hop can nhieu bai hoc).
Kiem tra: python3 tools/build_lessons.py && python3 tools/verify_drills.py
"""
import re, textwrap
from mix_parts import MIX_PARTS

TEMPLATES = []

def T(id, type, needs, title, diff, task, expect, sol, rows, starter="", hints=(), derive=None, flags=""):
    TEMPLATES.append(dict(id=id, type=type, needs=needs, title=title, diff=diff, task=task, expect=expect,
                          sol=sol, starter=starter, hints=list(hints), rows=rows, derive=derive, flags=flags))

def ded(s):
    return textwrap.dedent(s).strip("\n")

PH = re.compile(r"\{\{(\w+)\}\}")

def render(t):
    rows = [dict(r, **(t["derive"](r) if t["derive"] else {})) for r in t["rows"]]
    texts = [t["title"], t["task"], t["expect"], t["sol"], t["starter"]] + t["hints"]
    names = []
    for s in texts:
        for n in PH.findall(s):
            if n not in names: names.append(n)
    for r in rows:
        for n in names:
            v = str(r[n])
            if " ;; " in v or "\n" in v or v.startswith(";; ") or v.endswith(" ;;"): raise ValueError(f"{t['id']}: gia tri {n} khong hop le: {v!r}")
        if names and str(r[names[-1]]) != str(r[names[-1]]).rstrip():
            raise ValueError(f"{t['id']}: gia tri cuoi dong ({names[-1]}) khong duoc ket thuc bang khoang trang")
    if "|" in t["title"]: raise ValueError(f"{t['id']}: tieu de khong duoc chua |")
    head = f"--- DRILL {t['id']} | {t['type']} | {t['needs']} | {t['title']} | {t['diff']}" + (f" | {t['flags']}" if t["flags"] else "")
    out = [head, "TASK:", ded(t["task"])]
    if t["starter"]: out += ["STARTER:", ded(t["starter"])]
    out += ["EXPECT:", ded(t["expect"])]
    for h in t["hints"]: out += ["HINT:", ded(h)]
    out += ["SOL:", ded(t["sol"])]
    if "+" in t["needs"]:
        if t["id"] not in MIX_PARTS: raise ValueError(f"{t['id']}: bai tong hop chua khai bao MIX_PARTS (mix_parts.py)")
        out.append("PARTS: " + MIX_PARTS[t["id"]])
    if names:
        out.append("VARS: " + " ;; ".join(names))
        for r in rows:
            out.append("VAL: " + " ;; ".join(str(r[n]) for n in names))
    return "\n".join(out)

def write(path, header):
    body = "".join(render(t) + "\n" for t in TEMPLATES)  # render het truoc, loi thi khong ghi file do dang
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(f"# {header}\n# FILE TU SINH tu tools/drills/*.py - dung sua tay.\n" + body)
    n = len(TEMPLATES); v = sum(len(t["rows"]) for t in TEMPLATES)
    TEMPLATES.clear()
    return n, v

def esc(s):
    """chuoi -> dang viet trong code C# (trong nhay kep)"""
    return s.replace("\\", "\\\\").replace('"', '\\"')

def frame(text, ch="-", corner="+", side="|"):
    mid = f"{side} {text} {side}"
    return corner + ch * (len(mid) - 2) + corner, mid
