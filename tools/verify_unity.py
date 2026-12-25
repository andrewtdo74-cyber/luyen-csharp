#!/usr/bin/env python3
"""Bien dich thu moi doan code trong tools/bai_giang_unity/*.md voi thu vien UnityEngine that (goi NuGet UnityEngine.Modules, C# 9 nhu Unity).

- Khoi ```csharp: phai bien dich duoc. Khoi dung toi class viet o khoi khac (vd DamageTester dung Health) thi duoc ghep them
  ban GAN NHAT truoc do cua class ay (buoi truoc hoac cung buoi), nen bai sau sua lai script cua bai truoc van thu dung ban moi.
- Khung :::doi (cu phap @@ nhu verify_doi.py): ben co LOI: phai bao dung loi do; ben khong co LOI: phai bien dich duoc; VANG: phai co canh bao do.
Khong chay duoc code (can Unity that), nen dong KQ: khong duoc kiem tra. Can dotnet 8 va mang toi nuget.org.
Chay: python3 tools/verify_unity.py [u03 u04 ...]
"""
import concurrent.futures as cf, glob, os, re, subprocess, sys, tempfile
import verify_doi as vd

vd.DIR = os.path.join(vd.ROOT, "tools", "bai_giang_unity")
CSPROJ = """<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup><TargetFramework>netstandard2.1</TargetFramework><LangVersion>9</LangVersion>
<EnableDefaultCompileItems>false</EnableDefaultCompileItems></PropertyGroup><ItemGroup><Compile Include="F*.cs"/>
<PackageReference Include="UnityEngine.Modules" Version="2021.3.33"/></ItemGroup></Project>"""


# Goi Input System va URP khong co tren NuGet: khai bao gia dung nhung ten bai giang dang dung
PHIM = "a b d e h j k p r s w space escape leftShift digit1 digit2 digit3 digit4 leftArrow rightArrow upArrow downArrow".split()
INPUT = """namespace UnityEngine.InputSystem.Controls { public class ButtonControl { public bool isPressed => false; public bool wasPressedThisFrame => false; public bool wasReleasedThisFrame => false; }
public class KeyControl : ButtonControl { } public class Vector2Control { public UnityEngine.Vector2 ReadValue() => default; } }
namespace UnityEngine.InputSystem { using Controls;
public class Keyboard { public static Keyboard current => null; %s }
public class Mouse { public static Mouse current => null; public ButtonControl leftButton => null; public ButtonControl rightButton => null; public Vector2Control position => null; } }
namespace UnityEngine.Rendering.Universal { public class Light2D : UnityEngine.Behaviour { public float intensity { get; set; } public UnityEngine.Color color { get; set; } } }
""" % " ".join(f"public KeyControl {p}Key => null;" for p in PHIM)


def ghep(i, khoi):
    """Cac khoi khac can them de khoi thu i bien dich duoc (chi tinh class khoi i chua tu viet)."""
    co, them, cho = set(khoi[i][1]), [], [khoi[i][2]]
    while cho:
        ma = cho.pop()
        for ten in sorted({c for k in khoi for c in k[1]} - co):
            if re.search(rf"\b{ten}\b", ma):
                j = max((j for j in range(len(khoi)) if ten in khoi[j][1] and j < i), default=None)
                if j is None:
                    j = next(j for j in range(i, len(khoi)) if ten in khoi[j][1])
                co |= set(khoi[j][1]); them.append(khoi[j][2]); cho.append(khoi[j][2])
    return them


def main():
    chi = sys.argv[1:]
    jobs, khoi = [], []
    for p in sorted(glob.glob(os.path.join(vd.DIR, "u[0-9][0-9].md"))):
        uid = os.path.basename(p)[:-3]
        for c in re.findall(r"^```csharp\n(.*?)^```", open(p, encoding="utf-8").read(), re.S | re.M):
            khoi.append((uid, re.findall(r"^(?:public )?(?:abstract )?class (\w+)", c, re.M), c))
        for cap, sides in vd.blocks(uid):
            for i, s in enumerate(sides):
                d = vd.parse([l for l in s if not l.startswith("NHANKQ:")])
                jobs.append((uid, f"{uid} «{cap}» ben {'Sai' if i == 0 else 'Dung'}", ["\n".join(d["pre"] + d["code"] + d["post"])], d["loi"], d["vang"]))
    jobs += [(uid, f"{uid} {', '.join(ten) or c[:40]}", [c] + ghep(i, khoi), [], []) for i, (uid, ten, c) in enumerate(khoi)]
    jobs = [j for j in jobs if not chi or j[0] in chi]
    n = min(4, os.cpu_count() or 2)

    def chay(k):
        out = []
        with tempfile.TemporaryDirectory(prefix="unity_") as wd:
            open(os.path.join(wd, "p.csproj"), "w").write(CSPROJ)
            r = subprocess.run(["dotnet", "restore"], cwd=wd, capture_output=True, text=True)
            if r.returncode:
                return [("restore", [], [r.stdout[-1500:]])]
            for _, tag, files, loi, vang in jobs[k::n]:
                for f in glob.glob(os.path.join(wd, "*.cs")):
                    os.remove(f)
                for i, src in enumerate([INPUT] + files):
                    open(os.path.join(wd, f"F{i}.cs"), "w", encoding="utf-8").write(src + "\n")
                r = subprocess.run(["dotnet", "build", "--no-restore", "-nologo", "-v", "q", "-clp:NoSummary"], cwd=wd, capture_output=True, text=True)
                errs = sorted(set(re.findall(r"error (\w+: .+?) \[", r.stdout)))
                if not (all(any(t in e for e in errs) for t in loi) if loi else r.returncode == 0):
                    out.append((tag, loi, errs or [r.stdout[-300:]]))
                if any(v not in r.stdout for v in vang):
                    out.append((tag, vang, [r.stdout[-300:]]))
        return out

    with cf.ThreadPoolExecutor(n) as ex:
        sai = [x for r in ex.map(chay, range(n)) for x in r]
    for tag, loi, errs in sai:
        print("SAI", tag, "\n  can:", loi or "bien dich duoc", "\n  co:", errs)
    print(f"{len(jobs)} doan, {len(sai)} loi")
    sys.exit(1 if sai else 0)


if __name__ == "__main__":
    main()
