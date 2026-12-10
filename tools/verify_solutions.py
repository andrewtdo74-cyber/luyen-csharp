#!/usr/bin/env python3
"""Bien dich va chay tung loi giai bang .NET, so voi output mau trong lessons.json.
Can: dotnet SDK 8+. Chay: python3 tools/verify_solutions.py [ma_bai ...]
"""
import json, os, re, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data = json.load(open(os.path.join(ROOT, "data", "lessons.json"), encoding="utf-8"))
only = set(sys.argv[1:])

def split_expect(expect):
    """-> (stdin, stdout mong doi). Phan [[...]] la nguoi dung go: khong nam trong stdout."""
    inputs, out = [], []
    for line in expect.split("\n"):
        typed = re.findall(r"\[\[(.*?)\]\]", line)
        if typed:
            inputs += typed
            out.append(re.sub(r"\[\[.*?\]\]", "", line))  # khong co xuong dong sau phan go
        else:
            out.append(line + "\n")
    return "\n".join(inputs) + ("\n" if inputs else ""), "".join(out)

def norm(s):
    return "\n".join(l.rstrip() for l in s.replace("\r", "").split("\n")).strip()

work = tempfile.mkdtemp(prefix="verify_")
env = dict(os.environ, DOTNET_CLI_TELEMETRY_OPTOUT="1", DOTNET_NOLOGO="1", DOTNET_SKIP_FIRST_TIME_EXPERIENCE="1")
subprocess.run(["dotnet", "new", "console", "-o", work, "--force", "--no-restore", "-n", "app"], check=True, capture_output=True, env=env)
open(os.path.join(work, "nuget.config"), "w").write('<?xml version="1.0" encoding="utf-8"?><configuration><packageSources><clear /></packageSources></configuration>')
subprocess.run(["dotnet", "restore"], cwd=work, check=True, capture_output=True, env=env)
ok = fail = skip = 0
for e in data["exercises"]:
    if e["type"] not in ("code", "fix", "project") or (only and e["id"] not in only):
        continue
    if not e.get("pasteCheck"):
        # van bien dich de chac chan khong loi cu phap
        mode = "compile"
    else:
        mode = "run"
    for f in os.listdir(work):  # xoa file du lieu cua bai truoc (txt, csv, json)
        if f.endswith((".txt", ".csv", ".json")) and f != "app.csproj":
            os.remove(os.path.join(work, f))
    for d in ("bin",):
        for root, _, files in os.walk(os.path.join(work, d)):
            for f in files:
                if f.endswith((".txt", ".csv")) or f in ("contacts.json",):
                    os.remove(os.path.join(root, f))
    open(os.path.join(work, "Program.cs"), "w", encoding="utf-8").write(e["solution"] + "\n")
    b = subprocess.run(["dotnet", "build", "--no-restore", "-nologo", "-v", "q", "-clp:ErrorsOnly"], cwd=work, capture_output=True, text=True, env=env)
    if b.returncode != 0:
        fail += 1
        print(f"FAIL {e['id']} bien dich loi:\n{b.stdout[-800:]}")
        continue
    if mode == "compile":
        skip += 1; print(f"SKIP {e['id']} (chi bien dich, khong so output)"); continue
    stdin, expected = split_expect(e["expect"])
    r = subprocess.run(["dotnet", "run", "--no-build", "--no-restore"], cwd=work, input=stdin, capture_output=True, text=True, env=env, timeout=60)
    if norm(r.stdout) == norm(expected):
        ok += 1; print(f"OK   {e['id']}")
    else:
        fail += 1
        print(f"FAIL {e['id']}\n--- mong doi ---\n{norm(expected)}\n--- thuc te ---\n{norm(r.stdout)}\n{r.stderr[-400:]}")
print(f"\nKet qua: {ok} dung, {fail} sai, {skip} chi bien dich")
sys.exit(1 if fail else 0)
