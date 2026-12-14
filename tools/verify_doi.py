#!/usr/bin/env python3
"""Chay thu moi khung keo so sanh (:::doi) trong tools/bai_giang/*.md bang .NET 8.

Moi ben (Sai / Dung) duoc bien dich rieng:
  - dong code (bo dau [[ ]]) + dong '@@ ...' (dat TRUOC code, khong hien tren web) + dong '@@> ...' (dat SAU code, vd khai bao class)
  - '@@IN: ...' : mot dong nhap tu ban phim (stdin)
  - '@@LAP'     : chuong trinh chay mai khong dung; KQ chi so phan dau. Dong KQ bat dau bang '...' chi de hien, khong so
Kiem tra: LOI: phai nam trong loi bien dich; khong co LOI thi phai bien dich duoc;
VANG: phai nam trong canh bao; KQ: dung tung dong ket qua; NGOAILE: phai co trong thong bao loi khi chay.
Ket qua chay theo vung Viet Nam (vi-VN) giong may Andrew: 3.5 in ra 3,5.
Chay: python3 tools/verify_doi.py [id ...]
"""
import glob, os, re, subprocess, sys, tempfile, concurrent.futures as cf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, "tools", "bai_giang")
ENV = dict(os.environ, LANG="vi_VN.UTF-8", LC_ALL="vi_VN.UTF-8", DOTNET_CLI_TELEMETRY_OPTOUT="1")  # chay nhu may Windows tieng Viet (so le dung dau phay)
CSPROJ = """<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup><OutputType>Exe</OutputType><TargetFramework>net8.0</TargetFramework>
<ImplicitUsings>enable</ImplicitUsings><Nullable>enable</Nullable><AssemblyName>p</AssemblyName></PropertyGroup></Project>"""


def blocks(lid):
    L = open(os.path.join(DIR, f"{lid}.md"), encoding="utf-8").read().split("\n")
    i = 0
    while i < len(L):
        if L[i].startswith(":::doi"):
            cap = L[i][6:].strip(); b = []; i += 1
            while L[i].strip() != ":::":
                b.append(L[i]); i += 1
            sides = [[], []]; k = 0
            for l in b:
                if l.strip() == "---": k = 1; continue
                if l.startswith("NHAN:"): continue
                sides[k].append(l)
            yield cap, sides
        i += 1


def parse(side):
    d = dict(pre=[], post=[], code=[], inp=[], loi=[], vang=[], kq=[], nl=[], lap=False)
    for l in side:
        m = re.match(r"^(LOI|VANG|KQ|NGOAILE):\s?(.*)$", l)
        if m: d[{"LOI": "loi", "VANG": "vang", "KQ": "kq", "NGOAILE": "nl"}[m[1]]].append(m[2]); continue
        if l.startswith("@@IN:"): d["inp"].append(l[5:].lstrip(" ")); continue
        if l.strip() == "@@LAP": d["lap"] = True; continue
        if l.startswith("@@>"): d["post"].append(l[3:].removeprefix(" ")); continue
        if l.startswith("@@"): d["pre"].append(l[2:].removeprefix(" ")); continue
        d["code"].append(l.replace("[[", "").replace("]]", "").replace("⟦", "").replace("⟧", ""))
    return d


def check(job):
    wd, (lid, cap, idx, d) = job
    src = "\n".join(d["pre"] + d["code"] + d["post"]) + "\n"
    open(os.path.join(wd, "Program.cs"), "w", encoding="utf-8").write(src)
    r = subprocess.run(["dotnet", "build", "-nologo", "-v", "q", "-clp:NoSummary"], cwd=wd, capture_output=True, text=True)
    errs = sorted(set(re.findall(r"error (CS\d+: .+?) \[/", r.stdout)))
    warns = sorted(set(re.findall(r"warning (CS\d+: .+?) \[/", r.stdout)))
    bad = []
    tag = f"{lid} «{cap}» ben {'Sai' if idx == 0 else 'Dung'}"
    if d["loi"]:
        for t in d["loi"]:
            if not any(t in e for e in errs): bad.append(f"thieu loi '{t}', co: {errs}")
        return tag, bad
    if errs: return tag, [f"khong bien dich duoc: {errs}"]
    for t in d["vang"]:
        if not any(t in w for w in warns): bad.append(f"thieu canh bao '{t}', co: {warns}")
    want = [x.rstrip() for x in d["kq"] if not x.startswith("...")]
    if d["lap"]:  # doc du so dong can so roi dung chuong trinh
        p = subprocess.Popen(["dotnet", os.path.join(wd, "bin/Debug/net8.0/p.dll")], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                             stderr=subprocess.DEVNULL, text=True, env=ENV, cwd=wd)
        p.stdin.write("\n".join(d["inp"]) + "\n"); p.stdin.flush()
        got = [p.stdout.readline().rstrip() for _ in want]
        try: p.wait(timeout=3); bad.append("mong doi chay mai nhung da dung")
        except subprocess.TimeoutExpired: p.kill()
        if got != want: bad.append(f"KQ khac:\n   mong doi {want}\n   thuc te  {got}")
        return tag, bad
    try:
        p = subprocess.run(["dotnet", os.path.join(wd, "bin/Debug/net8.0/p.dll")], input="\n".join(d["inp"]) + "\n",
                           capture_output=True, text=True, timeout=4, env=ENV, cwd=wd)
        out, err, timed = p.stdout, p.stderr, False
    except subprocess.TimeoutExpired as e:
        out = (e.stdout or b"").decode() if isinstance(e.stdout, bytes) else (e.stdout or ""); err = ""; timed = True
    if timed: bad.append("chay qua lau")
    got = [x.rstrip() for x in out.rstrip("\n").split("\n")] if out.strip() else []
    if got != want: bad.append(f"KQ khac:\n   mong doi {want}\n   thuc te  {got}")
    for t in d["nl"]:
        if t not in err: bad.append(f"thieu ngoai le '{t}', stderr: {err[:200]}")
    if not d["nl"] and err.strip() and not timed: bad.append(f"loi khi chay: {err[:200]}")
    return tag, bad


def main():
    ids = sys.argv[1:] or sorted(os.path.basename(p)[:-3] for p in glob.glob(os.path.join(DIR, "*.md")))
    jobs = [(lid, cap, i, parse(s)) for lid in ids for cap, sides in blocks(lid) for i, s in enumerate(sides)]
    n = min(6, os.cpu_count() or 2); wds = []
    for _ in range(n):
        wd = tempfile.mkdtemp(prefix="doi_"); open(os.path.join(wd, "p.csproj"), "w").write(CSPROJ); wds.append(wd)
    subprocess.run(["dotnet", "restore", wds[0]], capture_output=True)
    for wd in wds[1:]: subprocess.run(["dotnet", "restore", wd], capture_output=True)
    fails = 0
    with cf.ThreadPoolExecutor(n) as ex:
        groups = [jobs[k::n] for k in range(n)]
        def run(k): return [check((wds[k], j)) for j in groups[k]]
        for res in ex.map(run, range(n)):
            for tag, bad in res:
                if bad: fails += 1; print("SAI", tag); [print("  -", b) for b in bad]
    print(f"{len(jobs)} ben, {fails} loi")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
