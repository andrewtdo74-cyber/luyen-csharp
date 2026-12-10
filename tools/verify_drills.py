#!/usr/bin/env python3
"""Kiem tra kho bai luyen ngau nhien: mo rong moi mau thanh tung bai cu the,
chay loi giai bang .NET va so voi EXPECT.
Gom tat ca loi giai vao MOT chuong trinh (moi bai la mot ham) de chi build 1 lan.
Can: dotnet SDK 8+. Chay: python3 tools/verify_drills.py [ma_mau ...]
"""
import json, os, re, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from build_lessons import expand_drill  # noqa: E402

data = json.load(open(os.path.join(ROOT, "data", "lessons.json"), encoding="utf-8"))
only = set(sys.argv[1:])

def split_expect(expect):
    inputs, out = [], []
    for line in expect.split("\n"):
        typed = re.findall(r"\[\[(.*?)\]\]", line)
        if typed:
            inputs += typed
            out.append(re.sub(r"\[\[.*?\]\]", "", line))
        else:
            out.append(line + "\n")
    return "\n".join(inputs) + ("\n" if inputs else ""), "".join(out)

def norm(s):
    return "\n".join(l.rstrip() for l in s.replace("\r", "").split("\n")).strip()

cases = []
for d in data.get("drills", []):
    if only and d["id"] not in only:
        continue
    for e in expand_drill(d):
        if "{{" in json.dumps(e):
            print(f"FAIL {e['id']} con bien {{{{...}}}} chua thay")
        cases.append(e)

env = dict(os.environ, DOTNET_CLI_TELEMETRY_OPTOUT="1", DOTNET_NOLOGO="1", DOTNET_SKIP_FIRST_TIME_EXPERIENCE="1")
work = tempfile.mkdtemp(prefix="drills_")
subprocess.run(["dotnet", "new", "console", "-o", work, "--force", "--no-restore", "-n", "app"], check=True, capture_output=True, env=env)
open(os.path.join(work, "nuget.config"), "w").write('<?xml version="1.0" encoding="utf-8"?><configuration><packageSources><clear /></packageSources></configuration>')
subprocess.run(["dotnet", "restore"], cwd=work, check=True, capture_output=True, env=env)

USING = re.compile(r"^using [\w.]+;\s*$", re.M)
TYPE_DECL = re.compile(r"^(?:(?:public|internal|static|abstract|sealed|partial)\s+)*(?:class|record|struct|enum|interface)\b", re.M)

def program(items):
    extra = sorted({u.strip() for e in items for u in USING.findall(e["solution"])})
    parts = ["using System;", "using System.IO;", "using System.Globalization;"] + [u for u in extra if u not in ("using System;", "using System.IO;")] + [
                 "CultureInfo.DefaultThreadCurrentCulture = CultureInfo.GetCultureInfo(\"en-US\");",
             "CultureInfo.CurrentCulture = CultureInfo.GetCultureInfo(\"en-US\");",
             "var realOut = Console.Out;"]
    for i, e in enumerate(items):
        stdin, _ = split_expect(e["expect"])
        parts.append(f"{{ var sw = new StringWriter(); Console.SetOut(sw); Console.SetIn(new StringReader({json.dumps(stdin)}));")
        call = f"N{i}.C.Run().GetAwaiter().GetResult();" if "await " in e["solution"] else f"N{i}.C.Run();"
        parts.append(f"  try {{ {call} }} catch (Exception ex) {{ Console.WriteLine(\"!!EXC \" + ex.GetType().Name + \": \" + ex.Message); }}")
        parts.append(f"  Console.SetOut(realOut); Console.Write(\"\\u0001{i}\\u0002\" + sw.ToString() + \"\\u0003\"); }}")
    for i, e in enumerate(items):
        body = USING.sub("", e["solution"])
        m = TYPE_DECL.search(body)
        main, types = (body[:m.start()], body[m.start():]) if m else (body, "")
        sig = "public static async System.Threading.Tasks.Task Run()" if "await " in e["solution"] else "public static void Run()"
        parts.append(f"namespace N{i} {{\nstatic class C {{ {sig} {{\n#line 1 \"{e['id']}\"\n{main}\n#line default\n}} }}\n{types}\n}}")
    return "\n".join(parts) + "\n"

def build(items):
    open(os.path.join(work, "Program.cs"), "w", encoding="utf-8").write(program(items))
    return subprocess.run(["dotnet", "build", "--no-restore", "-nologo", "-v", "q", "-clp:ErrorsOnly"], cwd=work, capture_output=True, text=True, env=env)

b = build(cases)
if b.returncode != 0:
    bad = sorted(set(re.findall(r"^(\S+?)\(\d+,\d+\): error", b.stdout, re.M)))
    print("Bien dich loi o:", ", ".join(bad) or "(khong xac dinh)")
    print(b.stdout[-3000:])
    sys.exit(1)
r = subprocess.run(["dotnet", "run", "--no-build", "--no-restore"], cwd=work, capture_output=True, text=True, env=env, timeout=300)
got = {int(m.group(1)): m.group(2) for m in re.finditer(r"\x01(\d+)\x02(.*?)\x03", r.stdout, re.S)}
ok = fail = 0
for i, e in enumerate(cases):
    _, expected = split_expect(e["expect"])
    act = got.get(i, "(khong co output)")
    if norm(act) == norm(expected):
        ok += 1
    else:
        fail += 1
        print(f"FAIL {e['id']}\n--- mong doi ---\n{norm(expected)}\n--- thuc te ---\n{norm(act)}\n")
    if e["type"] == "fix" and norm(e.get("starter", "")) == norm(e["solution"]):
        fail += 1; print(f"FAIL {e['id']}: STARTER giong het loi giai")
print(f"\nKet qua: {ok}/{len(cases)} bai dung, {fail} loi")
sys.exit(1 if fail else 0)
