#!/usr/bin/env python3
"""Bien dich va chay moi doan code trong tools/bai_giang_unity/on_uNN.md (tab On C#) bang .NET 8.

- Khoi ```csharp thuong: phai bien dich duoc. Neu sau no (truoc khoi csharp ke tiep, trong cung mot muc) co khoi ```text thi ket qua chay phai trung
  (tru de bai LAM: code trong de la phan cho san).
- Khoi co 'using UnityEngine': chi bien dich, voi thu vien UnityEngine (goi NuGet UnityEngine.Modules).
- Cau hoi co code: hoi 'in ra' thi dap an dung phai trung ket qua chay (nhieu dong noi bang ' / '); hoi 'báo lỗi' thi code phai khong bien dich duoc.
Chay: python3 tools/verify_on.py [u03 ...]     (can dotnet 8, mang toi nuget.org)
"""
import concurrent.futures as cf, glob, os, re, subprocess, sys, tempfile
import build_unity as bu
from verify_unity import INPUT

ENV = dict(os.environ, LANG="vi_VN.UTF-8", LC_ALL="vi_VN.UTF-8", DOTNET_CLI_TELEMETRY_OPTOUT="1")
USING = "".join(f"global using System{x};" for x in ("", ".IO", ".Linq", ".Collections.Generic", ".Threading", ".Threading.Tasks"))
KHOI = re.compile(r"^```(csharp|text)\n(.*?)^```", re.S | re.M)


def viec(uid, o):
    for ten, src in [(y["ten"], y["md"]) for y in o["y"]] + [("LAM", o["lam"]["md"]), ("LAM giai", o["lam"]["giai"])]:
        ks = KHOI.findall(src)
        for i, (loai, code) in enumerate(ks):
            if loai == "csharp":
                yield f"{uid} {ten} #{i + 1}", code, ks[i + 1][1].strip() if ks[i + 1:] and ks[i + 1][0] == "text" and ten != "LAM" else None, False
    for i, h in enumerate(o["hoi"]):
        ks = KHOI.findall(h["md"])
        if ks:
            dung = h["chon"][h["dung"]].replace("`", "")
            yield f"{uid} cau {i + 1}", ks[0][1], dung.replace(" / ", "\n") if "in ra" in h["md"] else None, "báo lỗi" in h["md"]


def lenh(*a, **k):
    return subprocess.run(a, capture_output=True, text=True, env=ENV, **k)


def main():
    ds = sys.argv[1:] or [os.path.basename(p)[3:-3] for p in sorted(glob.glob(os.path.join(bu.DIR, "on_u*.md")))]
    jobs = [j for u in ds for j in viec(u, bu.on_tap(os.path.join(bu.DIR, f"on_{u}.md")))]
    goc = os.path.dirname(os.path.realpath(subprocess.check_output(["which", "dotnet"], text=True).strip()))
    csc = sorted(glob.glob(f"{goc}/sdk/8.*/Roslyn/bincore/csc.dll"))[-1]
    net = glob.glob(f"{sorted(glob.glob(f'{goc}/shared/Microsoft.NETCore.App/8.*'))[-1]}/*.dll")
    ban = os.path.basename(os.path.dirname(net[0]))
    with tempfile.TemporaryDirectory(prefix="on_") as wd:
        w = lambda n, t: open(os.path.join(wd, n), "w", encoding="utf-8").write(t)
        w("U.cs", USING); w("I.cs", INPUT)
        w("rc.json", '{"runtimeOptions":{"tfm":"net8.0","framework":{"name":"Microsoft.NETCore.App","version":"%s"}}}' % ban)
        unity = []
        if any("using UnityEngine" in c for _, c, _, _ in jobs):
            w("p.csproj", '<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup><TargetFramework>netstandard2.1</TargetFramework></PropertyGroup><ItemGroup><PackageReference Include="UnityEngine.Modules" Version="2021.3.33"/></ItemGroup></Project>')
            r = lenh("dotnet", "restore", cwd=wd)
            if r.returncode: sys.exit(r.stdout[-1500:])
            unity = glob.glob(os.path.expanduser("~/.nuget/packages/unityengine.modules/2021.3.33/lib/netstandard2.0/*.dll"))
        hop_le = [f for f in net if not os.path.basename(f).startswith(("lib", "mscordbi", "mscordaccore", "coreclr", "clr", "hostpolicy", "Microsoft.DiaSym"))]
        w("net.rsp", "\n".join(f'-r:"{f}"' for f in hop_le)); w("unity.rsp", "\n".join(f'-r:"{f}"' for f in unity))

        def chay(k):
            i, (ten, code, kq, phai_loi) = k
            laU = "using UnityEngine" in code
            w(f"a{i}.cs", code)
            r = lenh("dotnet", csc, "-nologo", "-noconfig", "-warn:0", f"-langversion:{'9' if laU else '12'}", f"-t:{'library' if laU else 'exe'}", f"-out:a{i}.dll",
                     "@net.rsp", *(["@unity.rsp", "I.cs"] if laU else ["U.cs"]), f"a{i}.cs", cwd=wd)
            loi = re.findall(r"error \w+: .+", r.stdout + r.stderr)
            if phai_loi: return None if loi else f"{ten}: dang le phai bao loi"
            if r.returncode: return f"{ten}: khong bien dich duoc {loi[:3] or r.stdout[-300:]}"
            if kq is None or laU: return None
            r = lenh("dotnet", "exec", "--runtimeconfig", "rc.json", f"a{i}.dll", cwd=wd, timeout=20)
            ra = "\n".join(l.rstrip() for l in r.stdout.strip().split("\n"))
            return None if ra == kq.strip() else f"{ten}: ket qua khac\n  can: {kq!r}\n  co : {ra!r} {r.stderr[:200]}"

        with cf.ThreadPoolExecutor(os.cpu_count()) as ex:
            loi = [x for x in ex.map(chay, enumerate(jobs)) if x]
    print("\n".join(loi + [f"{len(jobs)} doan, {len(loi)} loi"]))
    sys.exit(bool(loi))


if __name__ == "__main__":
    main()
