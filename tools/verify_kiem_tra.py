#!/usr/bin/env python3
"""Bien dich va chay moi cau hoi trong tools/kiem_tra/*.txt bang .NET 8, xem dap an dung co dung that khong (loai cau: xem build_kiem_tra.py).
Chay: python3 tools/verify_kiem_tra.py [ma_cau ...]     (can dotnet SDK 8, khong can mang)
"""
import concurrent.futures as cf, glob, os, re, subprocess, sys, tempfile
from build_kiem_tra import doc

ENV = dict(os.environ, DOTNET_CLI_TELEMETRY_OPTOUT="1", DOTNET_NOLOGO="1")
USING = "#nullable enable\n" + "".join(f"global using System{x};" for x in ("", ".IO", ".Linq", ".Collections.Generic", ".Threading", ".Threading.Tasks"))
# "in 1 2 3 roi dung vi loi": phan in truoc khi sap cung phai khop
SAP_IN = re.compile(r"^In (.+?),? rồi dừng")


def main():
    chi = set(sys.argv[1:])
    ds, loi = doc()
    if loi: sys.exit("\n".join(loi))
    ds = [c for c in ds if not chi or c["id"] in chi]
    goc = os.path.dirname(os.path.realpath(subprocess.check_output(["which", "dotnet"], text=True).strip()))
    csc = sorted(glob.glob(f"{goc}/sdk/8.*/Roslyn/bincore/csc.dll"))[-1]
    net = sorted(glob.glob(f"{goc}/shared/Microsoft.NETCore.App/8.*"))[-1]
    with tempfile.TemporaryDirectory(prefix="kt_") as wd:
        def w(n, t):
            with open(os.path.join(wd, n), "w", encoding="utf-8") as f: f.write(t)
        w("U.cs", USING)
        w("rc.json", '{"runtimeOptions":{"tfm":"net8.0","framework":{"name":"Microsoft.NETCore.App","version":"%s"},"configProperties":{"System.Globalization.Invariant":true}}}' % os.path.basename(net))
        w("net.rsp", "\n".join(f'-r:"{f}"' for f in glob.glob(f"{net}/*.dll") if os.path.basename(f).startswith(("System", "netstandard", "mscorlib", "Microsoft.CSharp"))
                               and not os.path.basename(f).endswith("Native.dll")))

        def chay(k):
            i, c = k
            ten, _, them = c["loai"].partition(" ")
            if not c["code"]: return None
            cho = os.path.join(wd, str(i)); os.mkdir(cho)
            w(f"{i}/a.cs", c["code"] + "\n")
            r = subprocess.run(["dotnet", csc, "-nologo", "-noconfig", "-warn:0", "-nullable:enable", "-langversion:12", "-t:exe", f"-out:{cho}/a.dll", f"@{wd}/net.rsp", f"{wd}/U.cs", f"{cho}/a.cs"],
                               capture_output=True, text=True, env=ENV)
            bao = re.findall(r"a\.cs\((\d+),\d+\): error (\w+: .+)", r.stdout)
            if ten == "loi":
                if not r.returncode: return f"{c['id']}: dang le phai bao loi"
                return None if not them or bao[0][0] == them else f"{c['id']}: loi o dong {bao[0]}, khong phai dong {them}"
            if r.returncode: return f"{c['id']}: khong bien dich duoc {bao[:3] or r.stdout[-400:]}"
            if ten == "ly": return None
            r = subprocess.run(["dotnet", "exec", "--runtimeconfig", f"{wd}/rc.json", "a.dll"], cwd=cho, capture_output=True, text=True, env=ENV, timeout=30, input="".join(x + "\n" for x in c["vao"]))
            ra = " / ".join(l.rstrip() or "(dòng trống)" for l in r.stdout.rstrip().split("\n"))
            if ten == "sap":
                if f"Unhandled exception. System.{them}" not in r.stderr and f"{them}:" not in r.stderr: return f"{c['id']}: khong sap vi {them}: {r.stderr[:200]!r}"
                can = SAP_IN.match(c["chon"][0])
                return None if (can.group(1) if can else "") == r.stdout.strip() else f"{c['id']}: truoc khi sap in ra {ra!r}"
            return None if ra == c["chon"][0] and not r.returncode else f"{c['id']}: dap an {c['chon'][0]!r}, chay ra {ra!r} {r.stderr[:200]}"

        with cf.ThreadPoolExecutor(os.cpu_count()) as ex:
            loi = [x for x in ex.map(chay, enumerate(ds)) if x]
    print("\n".join(loi + [f"{len(ds)} cau, {len(loi)} loi"]))
    sys.exit(bool(loi))


if __name__ == "__main__":
    main()
