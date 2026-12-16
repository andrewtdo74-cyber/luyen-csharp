#!/usr/bin/env python3
"""content/*.txt -> data/lessons.json

Dinh dang file noi dung:
  === LEVEL n | Ten | Muc tieu
  --- LESSON id | Tieu de        (THEORY cung duoc chap nhan)
  VIDEO: <link YouTube>         (khong bat buoc, dong ngay duoi tieu de bai: hien video o dau bai)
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


W3R = "https://www.w3resource.com/csharp-exercises/"
LINKS = {
    0: [("Microsoft Learn: Viết dòng code C# đầu tiên", "https://learn.microsoft.com/training/modules/csharp-write-first", "Bài nhập môn chính thức, có trình soạn code chạy ngay trên web")],
    1: [("W3Schools: C# Exercises (Syntax, Output, Comments)", "https://www.w3schools.com/cs/cs_exercises.php", "Câu điền từ ngắn, kiểm tra cú pháp"),
        ("Microsoft Learn: Tạo lời chào cá nhân", "https://microsoftlearning.github.io/mslearn-csharp-programming/Instructions/Exercises/01a-create-a-greeting.html", "In chữ và string interpolation")],
    2: [("W3Schools: Variables, Data Types, Constants", "https://www.w3schools.com/cs/cs_exercises.php", "Phần Variables / Data Types / Constant Variables"),
        ("Microsoft Learn: Literal và biến", "https://microsoftlearning.github.io/mslearn-csharp-programming/Instructions/Exercises/02-work-with-literals-and-variables.html", "Khai báo biến, var, giá trị literal"),
        ("w3resource: Data Types", W3R + "data-types/index.php", "11 bài về kiểu dữ liệu")],
    3: [("w3resource: Basic Exercises", W3R + "basic/index.php", "Hơn 100 bài cơ bản về biểu thức, phép tính"),
        ("w3resource: Math", W3R + "math/index.php", "Bài tập dùng thư viện Math"),
        ("Microsoft Learn: Đổi độ F sang độ C", "https://microsoftlearning.github.io/mslearn-csharp-programming/Instructions/Exercises/03b-convert-temperatures.html", "Phép tính số thực, định dạng kết quả")],
    4: [("Microsoft Learn: Máy tính tiền tip", "https://microsoftlearning.github.io/mslearn-csharp-programming/Instructions/Exercises/03a-create-a-tip-calculator.html", "Nhập liệu và chuyển kiểu"),
        ("Microsoft Learn: Tương tác với người dùng", "https://microsoftlearning.github.io/mslearn-csharp-programming/Instructions/Exercises/01b-build-user-interaction.html", "Nhập nhiều thông tin, ghép thành câu"),
        ("W3Schools: User Input, Type Casting", "https://www.w3schools.com/cs/cs_exercises.php", "Phần User Input / Type Casting")],
    5: [("w3resource: Conditional Statement", W3R + "conditional-statement/index.php", "25 bài if/else, switch"),
        ("Microsoft Learn: Trò chơi xúc xắc", "https://microsoftlearning.github.io/mslearn-csharp-programming/Instructions/Exercises/04a-create-dice-game.html", "if / else if / else và toán tử logic"),
        ("Microsoft Learn: Thông báo gia hạn", "https://microsoftlearning.github.io/mslearn-csharp-programming/Instructions/Exercises/04b-subscription-renewal.html", "Rẽ nhánh theo nhiều điều kiện")],
    6: [("w3resource: For Loop", W3R + "for-loop/index.php", "83 bài vòng lặp, rất nhiều bài vẽ hình"),
        ("Microsoft Learn: Đoán số", "https://microsoftlearning.github.io/mslearn-csharp-programming/Instructions/Exercises/06-create-guess-the-number-game.html", "while, điều kiện và break"),
        ("Microsoft Learn: Challenge vòng lặp và rẽ nhánh", "https://learn.microsoft.com/training/modules/challenge-project-develop-branching-looping-structures-c-sharp", "Dự án nhỏ tổng hợp")],
    7: [("w3resource: Array", W3R + "array/index.php", "41 bài về mảng"),
        ("w3resource: Searching and Sorting", W3R + "searching-and-sorting-algorithm/index.php", "Thuật toán tìm kiếm, sắp xếp"),
        ("Microsoft Learn: Challenge mảng + foreach + if", "https://learn.microsoft.com/training/modules/challenge-project-arrays-iteration-selection", "Báo cáo điểm cho giáo viên")],
    8: [("w3resource: String", W3R + "string/index.php", "68 bài xử lý chuỗi"),
        ("w3resource: Basic Algorithm", W3R + "basic-algo/index.php", "150 bài thuật toán ngắn, phần lớn về chuỗi")],
    9: [("w3resource: Function", W3R + "function/index.php", "Bài tập viết hàm"),
        ("w3resource: Recursion", W3R + "recursion/index.php", "15 bài đệ quy"),
        ("Microsoft Learn: Máy tính hóa đơn", "https://microsoftlearning.github.io/mslearn-csharp-programming/Instructions/Exercises/08-create-a-billing-calculator.html", "Tham số mặc định, đặt tên tham số")],
    10: [("w3resource: Stack", W3R + "stack/index.php", "27 bài về Stack"),
         ("Microsoft Learn: Bảng xếp hạng Top 5", "https://microsoftlearning.github.io/mslearn-csharp-programming/Instructions/Exercises/07-create-a-leaderboard.html", "List và mảng")],
    11: [("W3Schools: Classes, Constructors, Properties", "https://www.w3schools.com/cs/cs_exercises.php", "Phần OOP / Classes / Constructors / Properties"),
         ("Exercism C# track", "https://exercism.org/tracks/csharp", "Bài có test tự động và người hướng dẫn, miễn phí")],
    12: [("W3Schools: Inheritance, Polymorphism, Interface", "https://www.w3schools.com/cs/cs_exercises.php", "Phần Inheritance / Polymorphism / Abstraction / Interface"),
         ("Exercism C# track", "https://exercism.org/tracks/csharp", "Bài về class, kế thừa, interface")],
    13: [("w3resource: Exception Handling", W3R + "exception-handling/index.php", "Bài tập try/catch"),
         ("w3resource: File Handling", W3R + "file-handling/index.php", "15 bài đọc ghi file"),
         ("Microsoft Learn: Xem file log", "https://microsoftlearning.github.io/mslearn-csharp-programming/Instructions/Exercises/09-create-a-log-file-viewer.html", "Ghi thêm và đọc lại file"),
         ("Microsoft Learn: Challenge gỡ lỗi ứng dụng", "https://learn.microsoft.com/training/modules/challenge-project-debug-c-sharp-console-application", "Debug và try/catch")],
    14: [("w3resource: LINQ", W3R + "linq/index.php", "30 bài LINQ"),
         ("Exercism C# track", "https://exercism.org/tracks/csharp", "Nhiều bài giải gọn bằng LINQ")],
    15: [("w3resource: Structure", W3R + "structure/index.php", "Bài tập về struct"),
         ("W3Schools: Enums", "https://www.w3schools.com/cs/cs_exercises.php", "Phần Enums")],
    16: [("Microsoft Learn: Challenge tạo mini-game", "https://learn.microsoft.com/training/modules/challenge-project-create-mini-game", "Dự án console tổng hợp"),
         ("Exercism C# track", "https://exercism.org/tracks/csharp", "167 bài, có người hướng dẫn chấm")],
}

DRILLS = []  # bai luyen ngau nhien (mau + boi canh)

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
        m = re.match(r"^--- DRILL (\S+) \| (.+)$", line)
        if m:
            f = [p.strip() for p in m.group(2).split("|")]
            needs = [x.strip() for x in f[1].split("+") if x.strip()]
            cur = {"kind": "drill", "id": m.group(1), "type": f[0], "needs": needs, "lesson": needs[-1],
                   "mix": len(needs) > 1, "title": f[2], "difficulty": int(f[3]),
                   "flags": [x.strip() for x in (f[4].split(",") if len(f) > 4 else []) if x.strip()],
                   "hints": [], "vars": [], "vals": [], "_b": {}, "_src": f"{src}:{ln_no}"}
            DRILLS.append(cur); sect = None; continue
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
            m = re.match(r"^VIDEO:\s*(\S+)\s*$", line)
            if m:
                cur["video"] = m.group(1); continue
            cur["md"].append(line); continue
        if cur["kind"] == "drill":
            m = re.match(r"^PARTS:\s*(.*)$", line)
            if m:
                cur["_parts"] = m.group(1).strip(); sect = None; continue
            m = re.match(r"^(VARS|VAL):\s?(.*)$", line)
            if m:
                cells = m.group(2).rstrip("\r").split(" ;; ")  # khong strip: giu khoang trang co nghia
                if m.group(1) == "VARS": cur["vars"] = cells
                else: cur["vals"].append(cells)
                sect = None; continue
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
            core = [e for e in exs if "x" not in e["flags"]]
            explicit = any(("g" in e["flags"] or "h" in e["flags"]) for e in core)
            for e in exs:
                if "x" in e["flags"]:
                    e["part"] = "homework"
                elif explicit:
                    e["part"] = "guided" if "g" in e["flags"] else "homework"
                else:
                    i = core.index(e)
                    e["part"] = "guided" if ((i == 0 or (i == 1 and len(core) >= 4)) and "key" not in e["flags"]) else "homework"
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
            if "x" in e["flags"]: e["extra"] = True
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

PH = re.compile(r"\{\{(\w+)\}\}")

def fill(s, vars_, vals):
    return PH.sub(lambda m: vals[vars_.index(m.group(1))] if m.group(1) in vars_ else m.group(0), s or "")

def finalize_drills(lids):
    out, errs, seen = [], [], set()
    for d in DRILLS:
        b = d.pop("_b"); src = d.pop("_src"); flags = d.pop("flags"); d.pop("kind")
        d["task"] = clean(b.get("TASK", [])); d["starter"] = clean(b.get("STARTER", []))
        d["solution"] = clean(b.get("SOL", [])); d["expect"] = clean(b.get("EXPECT", []))
        d["hints"] = [clean(h) for h in d["hints"]]
        d["pasteCheck"] = bool(d["expect"]) and "Random" not in d["solution"] and "nopaste" not in flags
        tag = f"{d['id']} ({src})"
        if d["id"] in seen: errs.append(f"trung ma mau {tag}")
        seen.add(d["id"])
        if "-" in d["id"]: errs.append(f"{tag}: ma khong duoc chua dau -")
        if d["type"] not in ("code", "fix"): errs.append(f"{tag}: mau chi nhan code/fix")
        for l in d["needs"]:
            if l not in lids: errs.append(f"{tag}: khong co bai hoc {l}")
        if not d["solution"] or not d["expect"]: errs.append(f"{tag}: thieu SOL/EXPECT")
        if d["type"] == "fix" and not d["starter"]: errs.append(f"{tag}: bai sua loi can STARTER")
        if len(d["vals"]) < 2: errs.append(f"{tag}: can it nhat 2 dong VAL")
        used = set()
        for k in ("title", "task", "starter", "solution", "expect"): used |= set(PH.findall(d[k]))
        for h in d["hints"]: used |= set(PH.findall(h))
        for u in used - set(d["vars"]): errs.append(f"{tag}: bien {{{{{u}}}}} chua khai bao trong VARS")
        pr = d.pop("_parts", None)
        if d["mix"] and not pr: errs.append(f"{tag}: bai tong hop thieu PARTS")
        if pr:
            n_exp = len(d["expect"].split("\n")); parts = [None] * n_exp
            for it in [x.strip() for x in pr.split(",") if x.strip()]:
                mm = re.match(r"^(\d+)(?:-(\d+))?\s+(\S+)$", it)
                if not mm: errs.append(f"{tag}: PARTS sai dang: {it}"); continue
                a, b2, l = int(mm.group(1)), int(mm.group(2) or mm.group(1)), mm.group(3)
                if l not in d["needs"]: errs.append(f"{tag}: PARTS {it}: {l} khong nam trong needs")
                for k in range(a, b2 + 1):
                    if not 1 <= k <= n_exp: errs.append(f"{tag}: PARTS {it}: dong {k} vuot qua {n_exp} dong EXPECT")
                    elif parts[k - 1]: errs.append(f"{tag}: PARTS dong {k} bi khai bao hai lan")
                    else: parts[k - 1] = l
            if None in parts: errs.append(f"{tag}: PARTS chua phu dong {parts.index(None) + 1}")
            d["parts"] = parts
        for i, v in enumerate(d["vals"]):
            if len(v) != len(d["vars"]): errs.append(f"{tag}: VAL dong {i+1} co {len(v)} gia tri, can {len(d['vars'])}")
        for k in [k for k, v in list(d.items()) if v in ("", [], None) and k not in ("hints",)]:
            d.pop(k)
        out.append(d)
    return out, errs

def expand_drill(d):
    """Tra ve cac bai cu the (id mau.k) - dung cho verify; dashboard tu mo rong o trinh duyet."""
    res = []
    for k, v in enumerate(d["vals"], 1):
        e = {"id": f"{d['id']}.{k}", "type": d["type"]}
        for f in ("title", "task", "starter", "solution", "expect"):
            if d.get(f): e[f] = fill(d[f], d["vars"], v)
        e["pasteCheck"] = d.get("pasteCheck", False)
        res.append(e)
    return res

def main():
    files = sorted(glob.glob(os.path.join(ROOT, "content", "*.txt")))
    all_lv, errs = [], []
    for f in files:
        lv, er = parse(open(f, encoding="utf-8").read(), os.path.basename(f))
        all_lv += lv; errs += er
    merged = {}
    for lv in all_lv:
        if lv["n"] in merged:
            m = merged[lv["n"]]
            m["lessons"] += lv["lessons"]; m["exercises"] += lv["exercises"]
            if not m["goal"]: m["goal"] = lv["goal"]
        else:
            merged[lv["n"]] = lv
    all_lv = sorted(merged.values(), key=lambda l: l["n"])
    levels, lessons, exs = finalize(all_lv)
    errs += validate(levels, lessons, exs)
    drills, derr = finalize_drills({l["id"] for l in lessons})
    errs += derr
    if errs:
        print("\n".join(errs)); sys.exit(1)
    upcoming = []
    for lv in levels:
        lv["links"] = [{"title": t, "url": u, "note": n} for t, u, n in LINKS.get(lv["n"], [])]
    data = {"version": "2026-12-11", "levels": levels + upcoming, "lessons": lessons, "exercises": exs, "drills": drills}
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    out = os.path.join(ROOT, "data", "lessons.json")
    json.dump(data, open(out, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
    g = sum(1 for e in exs if e["part"] == "guided")
    nv = sum(len(d["vals"]) for d in drills)
    print(f"OK: {len(levels)} level, {len(lessons)} bai hoc, {len(exs)} bai ({g} co huong dan, {len(exs)-g} ve nha), "
          f"{len(drills)} mau luyen ngau nhien ({nv} bai cu the) -> {out}")

if __name__ == "__main__":
    main()
