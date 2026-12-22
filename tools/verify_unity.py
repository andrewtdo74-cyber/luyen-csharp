#!/usr/bin/env python3
"""Bien dich thu moi doan code trong tools/bai_giang_unity/*.md voi thu vien UnityEngine that (goi NuGet UnityEngine.Modules, C# 9 nhu Unity).

- Khoi ```csharp co 'using UnityEngine': phai bien dich duoc.
- Khung :::doi (cu phap @@ nhu verify_doi.py): ben co LOI: phai bao dung loi do; ben khong co LOI: phai bien dich duoc.
Khong chay duoc code (can Unity that), nen dong KQ: khong duoc kiem tra. Can dotnet 8 va mang toi nuget.org.
Chay: python3 tools/verify_unity.py
"""
import glob, os, re, subprocess, sys, tempfile
import verify_doi as vd

vd.DIR = os.path.join(vd.ROOT, "tools", "bai_giang_unity")
CSPROJ = """<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup><TargetFramework>netstandard2.1</TargetFramework><LangVersion>9</LangVersion>
<EnableDefaultCompileItems>false</EnableDefaultCompileItems></PropertyGroup><ItemGroup><Compile Include="A.cs"/><Compile Include="InputSystem.cs"/>
<PackageReference Include="UnityEngine.Modules" Version="2021.3.33"/></ItemGroup></Project>"""


# Goi Input System khong co tren NuGet: khai bao gia dung nhung ten bai giang dang dung (Keyboard.current.<phim>Key.isPressed)
INPUT = """namespace UnityEngine.InputSystem { public class KeyControl { public bool isPressed => false; public bool wasPressedThisFrame => false; }
public class Keyboard { public static Keyboard current => null; public KeyControl aKey => null; public KeyControl dKey => null; } }"""


def main():
    jobs = []
    for p in sorted(glob.glob(os.path.join(vd.DIR, "u[0-9][0-9].md"))):
        uid = os.path.basename(p)[:-3]
        for c in re.findall(r"^```csharp\n(.*?)^```", open(p, encoding="utf-8").read(), re.S | re.M):
            jobs.append((f"{uid} {re.search(r'class (.+)', c)[1] if 'class ' in c else c[:40]}", c, []))
        for cap, sides in vd.blocks(uid):
            for i, s in enumerate(sides):
                d = vd.parse([l for l in s if not l.startswith("NHANKQ:")])
                jobs.append((f"{uid} «{cap}» ben {'Sai' if i == 0 else 'Dung'}", "\n".join(d["pre"] + d["code"] + d["post"]), d["loi"]))
    bad = 0
    with tempfile.TemporaryDirectory(prefix="unity_") as wd:
        open(os.path.join(wd, "p.csproj"), "w").write(CSPROJ)
        open(os.path.join(wd, "InputSystem.cs"), "w").write(INPUT)
        r = subprocess.run(["dotnet", "restore"], cwd=wd, capture_output=True, text=True)
        if r.returncode:
            sys.exit(r.stdout[-1500:])
        for tag, src, loi in jobs:
            open(os.path.join(wd, "A.cs"), "w", encoding="utf-8").write(src + "\n")
            r = subprocess.run(["dotnet", "build", "--no-restore", "-nologo", "-v", "q", "-clp:NoSummary"], cwd=wd, capture_output=True, text=True)
            errs = sorted(set(re.findall(r"error (\w+: .+?) \[", r.stdout)))
            ok = all(any(t in e for e in errs) for t in loi) if loi else r.returncode == 0
            if not ok:
                bad += 1; print("SAI", tag, "\n  can:", loi or "bien dich duoc", "\n  co:", errs or r.stdout[-300:])
    print(f"{len(jobs)} doan, {bad} loi")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
