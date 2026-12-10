#!/usr/bin/env python3
"""content/*.txt -> data/lessons.json

Dinh dang file noi dung:
  === LEVEL n | Ten | Muc tieu
  --- LESSON id | Tieu de        (THEORY cung duoc chap nhan)
  <markdown bai giang>
  --- EX id | type | lessonId | Tieu de | do kho(1-3) [| g/h,key,nopaste]
  TASK: / STARTER: / EXPECT: / HINT: / SOL: / Q: / CODE: / WHY: / STEPS:  (khoi nhieu dong)
  OPT: ... / ANS: n  (mot dong)
Trong EXPECT, phan nguoi dung go viet trong [[...]]; neu khong co, script tu suy ra
tu cac lenh Console.Write("...") trong loi giai.
"""
import json, re, sys, glob, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BLOCK = {"TASK", "STARTER", "EXPECT", "HINT", "SOL", "Q", "CODE", "WHY", "STEPS"}
TYPES = {"code", "quiz", "read", "fix", "task", "project"}

def parse(text, src):
    levels, cur_lv, cur, sect, errors = [], None, None, None, []
    lines = text.split("\n")
    def flush_sect():
        pass
    for ln_no, line in enumerate(lines, 1):
        if line.startswith("=== LEVEL "):
            parts = [p.strip() for p in line[len("=== LEVEL "):].split("|")]
            cur_lv = {"n": int(parts[0]), "name": parts[1], "goal": parts[2] if len(parts) > 2 else "",
                      "lessons": [], "exercises": []}
            levels.append(cur_lv); cur = None; continue
        m = re.match(r"^--- (LESSON|THEORY) (\S+) \| (.+)$", line)
        if m:
            cur = {"kind": "lesson", "id": m.group(2), "title": m.group(3).strip(), "md": []}
            cur_lv["lessons"].append(cur); sect = None; continue
        m = re.match(r"^--- EX (\S+) \| (.+)$", line)
        if m:
            f = [p.strip() for p in m.group(2).split("|")]
            flags = f[4].split(",") if len(f) > 4 else []
            ex = {"kind": "ex", "id": m.group(1), "type": f[0], "lesson": f[1], "title": f[2],
                  "difficulty": int(f[3]), "flags": [x.strip() for x in flags if x.strip()],
                  "hints": [], "options": [], "_b": {}}
            if ex["type"] not in TYPES: errors.append(f"{src}:{ln_no} loai bai la: {ex['type']}")
            cur_lv["exercises"].append(ex); cur = ex; sect = None; continue
        if cur is None:
            continue
        if cur["kind"] == "lesson":
            cur["md"].append(line); continue
        m = re.match(r"^(OPT|ANS):\s?(.*)$", line)
        if m:
            if m.group(1) == "OPT": cur["options"].append(m.group(2).strip())
            else: cur["answer"] = int(m.group(2)) - 1
            sect = None; continue
        m = re.match(r"^([A-Z]+):\s*$", line)
        if m and m.group(1) in BLOCK:
            sect = m.group(1)
            if sect == "HINT": cur["hints"].append([]);
            else: cur["_b"][sect] = []
            continue
        if sect == "HINT": cur["hints"][-1].append(line)
        elif sect: cur["_b"][sect].append(line)
    return levels, errors

def clean(block):
    return "\n".join(block).strip("\n").rstrip()

PROMPT_RE = re.compile(r'Console\.Write\(\s*"((?:[^"\\]|\\.)*)"\s*\)')

def mark_inputs(expect, sol):
    """Tra ve expect co danh dau [[...]] cho phan nguoi dung go."""
    if "[[" in expect or not sol or "ReadLine" not in sol:
        return expect
    found = set()
    for m in PROMPT_RE.finditer(sol):
        after = sol[m.end():]
        cut = after.find(";", after.find(";") + 1)  # het cau lenh ke tiep
        if "ReadLine" in after[: cut if cut > 0 else len(after)]:
            found.add(m.group(1).encode().decode("unicode_escape"))
    prompts = sorted(found, key=len, reverse=True)
    prompts = [p for p in prompts if re.search(r'[A-Za-z]', p)]
    out = []
    for line in expect.split("\n"):
        done = False
        for p in prompts:
            if p and line.startswith(p) and len(line) > len(p):
                out.append(p + "[[" + line[len(p):] + "]]"); done = True; break
        if not done: out.append(line)
    return "\n".join(out)

def finalize(levels):
    ex_all, lessons_all = [], []
    for lv in levels:
        by_lesson = {}
        for ex in lv["exercises"]:
            by_lesson.setdefault(ex["lesson"], []).append(ex)
        for l in lv["lessons"]:
            l["md"] = clean(l["md"]); l["level"] = lv["n"]
            l.pop("kind", None)
            lessons_all.append(l)
        for lid, exs in by_lesson.items():
            explicit = any(("g" in e["flags"] or "h" in e["flags"]) for e in exs)
            for i, e in enumerate(exs):
                if explicit:
                    e["part"] = "guided" if "g" in e["flags"] else "homework"
                else:
                    e["part"] = "guided" if ((i == 0 or (i == 1 and len(exs) >= 4)) and "key" not in e["flags"]) else "homework"
        # nhiem vu bat buoc
        if not any("key" in e["flags"] for e in lv["exercises"]) and lv["n"] > 0:
            cand = [e for e in lv["exercises"] if e["part"] == "homework" and e["type"] in ("code", "project", "fix")]
            if cand:
                best = max(cand, key=lambda e: (e["difficulty"], lv["exercises"].index(e)))
                best["flags"].append("key")
        for e in lv["exercises"]:
            b = e.pop("_b")
            e["level"] = lv["n"]
            e["task"] = clean(b.get("TASK", []))
            e["starter"] = clean(b.get("STARTER", []))
            e["solution"] = clean(b.get("SOL", []))
            e["question"] = clean(b.get("Q", []))
            e["code"] = clean(b.get("CODE", []))
            e["why"] = clean(b.get("WHY", []))
            e["steps"] = [s for s in clean(b.get("STEPS", [])).split("\n") if s.strip()]
            e["hints"] = [clean(h) for h in e["hints"]]
            exp = clean(b.get("EXPECT", []))
            exp = mark_inputs(exp, e["solution"])
            e["expect"] = exp
            e["key"] = "key" in e["flags"]
            sol = e["solution"]
            e["pasteCheck"] = bool(exp) and not any(l.strip() == "..." for l in exp.split("\n")) and "Random" not in sol and "nopaste" not in e["flags"]
            e.pop("flags"); e.pop("kind")
            for k in [k for k, v in list(e.items()) if v in ("", [], None) and k not in ("hints",)]:
                e.pop(k)
            ex_all.append(e)
        lv["lessons"] = [l["id"] for l in lv["lessons"]]
        lv["exercises"] = [e["id"] for e in lv["exercises"]]
    return levels, lessons_all, ex_all

def validate(levels, lessons, exs):
    errs = []
    lids = {l["id"] for l in lessons}
    seen = set()
    for e in exs:
        if e["id"] in seen: errs.append(f"trung ma bai {e['id']}")
        seen.add(e["id"])
        if e["lesson"] not in lids: errs.append(f"{e['id']}: khong co bai hoc {e['lesson']}")
        if e["type"] in ("quiz", "read"):
            if len(e.get("options", [])) < 2 or "answer" not in e: errs.append(f"{e['id']}: thieu OPT/ANS")
            elif not 0 <= e["answer"] < len(e["options"]): errs.append(f"{e['id']}: ANS ngoai pham vi")
        if e["type"] in ("code", "fix", "project") and (not e.get("solution") or not e.get("expect")):
            errs.append(f"{e['id']}: thieu SOL/EXPECT")
        if e["type"] == "task" and not e.get("steps"): errs.append(f"{e['id']}: thieu STEPS")
    return errs

def main():
    files = sorted(glob.glob(os.path.join(ROOT, "content", "*.txt")))
    all_lv, errs = [], []
    for f in files:
        lv, er = parse(open(f, encoding="utf-8").read(), os.path.basename(f))
        all_lv += lv; errs += er
    all_lv.sort(key=lambda l: l["n"])
    levels, lessons, exs = finalize(all_lv)
    errs += validate(levels, lessons, exs)
    if errs:
        print("\n".join(errs)); sys.exit(1)
    upcoming = []
    data = {"version": "2026-12-10", "levels": levels + upcoming, "lessons": lessons, "exercises": exs}
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    out = os.path.join(ROOT, "data", "lessons.json")
    json.dump(data, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    g = sum(1 for e in exs if e["part"] == "guided")
    print(f"OK: {len(levels)} level, {len(lessons)} bai hoc, {len(exs)} bai ({g} co huong dan, {len(exs)-g} ve nha) -> {out}")

if __name__ == "__main__":
    main()
