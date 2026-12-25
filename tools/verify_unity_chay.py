#!/usr/bin/env python3
"""CHAY code bai giang Unity tren Unity gia (tools/unity_gia/Engine.cs) roi so ket qua, de dap an khong chi dung cu phap ma con chay dung.

Moi buoi co mot kich ban tools/unity_gia/uNN.cs: dung canh bang May.Vat, bam phim bang May.Bam / May.Giu, cho bang May.Chay,
roi Mong(dieu kien, "cau mo ta"). Class duoc lay tu cac khoi ```csharp trong md: ban MOI NHAT tinh toi het buoi do.
Muon dung ban cu hon trong cung mot buoi thi ghi o dau file kich ban: '// BAN: Health 1' (lan viet thu 1 trong buoi).
Unity gia chi mo phong gan dung: khong co vat ly, khong ve hinh. Can dotnet 8. Chay: python3 tools/verify_unity_chay.py [u03 ...]
"""
import concurrent.futures as cf, glob, os, re, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GIA, MD = os.path.join(ROOT, "tools", "unity_gia"), os.path.join(ROOT, "tools", "bai_giang_unity")
PHIM = "a b d e h j k p r s w space escape leftShift digit1 digit2 digit3 digit4 leftArrow rightArrow upArrow downArrow".split()
CSPROJ = """<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup><OutputType>Exe</OutputType><TargetFramework>net8.0</TargetFramework><NoWarn>$(NoWarn);CS0660;CS0661;CS8632;CS0649;CS0414</NoWarn>
<InvariantGlobalization>true</InvariantGlobalization></PropertyGroup></Project>"""
CHINH = """using System; using UnityEngine;
public static partial class KichBan { static int sai; public static void Mong(bool d, string s) { if (!d) { sai++; Console.WriteLine("  SAI: " + s + "\\n    Console: " + string.Join(" | ", May.log.TakeLast(8))); } }
public static void MongLog(params string[] want) { string g = string.Join("\\n", May.log), w = string.Join("\\n", want); Mong(g == w, "Console phai la: " + string.Join(" | ", want)); May.log.Clear(); }
static int Main() { foreach (var m in typeof(KichBan).GetMethods(System.Reflection.BindingFlags.Static | System.Reflection.BindingFlags.NonPublic)) if (m.Name.StartsWith("Thu_")) { May.Moi(); m.Invoke(null, null); Console.WriteLine("  " + m.Name[4..]); } return sai; } }"""


def chay(uid):
    kb = open(os.path.join(GIA, f"{uid}.cs"), encoding="utf-8").read()
    ban, cls = {t: int(n) for t, n in re.findall(r"^// BAN: (\w+) (\d+)", kb, re.M)}, {}
    for p in sorted(glob.glob(os.path.join(MD, "u[0-9][0-9].md"))):
        u = os.path.basename(p)[:-3]
        if u > uid:
            break
        lan = {}
        for c in re.findall(r"^```csharp\n(.*?)^```", open(p, encoding="utf-8").read(), re.S | re.M):
            for t in re.findall(r"^(?:public )?(?:abstract )?class (\w+)", c, re.M):
                lan[t] = lan.get(t, 0) + 1
                if u < uid or t not in ban or lan[t] == ban[t]:
                    cls[t] = c
    with tempfile.TemporaryDirectory(prefix="chay_") as wd:
        phim = "namespace UnityEngine.InputSystem { public partial class Keyboard { " + " ".join(f'public ButtonControl {p}Key = new("{p}");' for p in PHIM) + " } }"
        dau = "using System.Linq;\n"
        for f, s in {"p.csproj": CSPROJ, "Engine.cs": open(os.path.join(GIA, "Engine.cs"), encoding="utf-8").read(), "Phim.cs": phim, "Chinh.cs": dau + CHINH, "KichBan.cs": kb,
                     **{f"C{i}.cs": c for i, c in enumerate(dict.fromkeys(cls.values()))}}.items():
            open(os.path.join(wd, f), "w", encoding="utf-8").write(s)
        r = subprocess.run(["dotnet", "run", "--project", wd], capture_output=True, text=True)
        out = r.stdout if r.returncode < 100 and "error CS" not in r.stdout else "\n".join(sorted(set(re.findall(r"\w+\.cs\(.*?error .+?(?= \[)", r.stdout)))) or r.stdout[-800:] + r.stderr[-1500:]
        return uid, r.returncode, out


if __name__ == "__main__":
    ids = sys.argv[1:] or sorted(os.path.basename(p)[:-3] for p in glob.glob(os.path.join(GIA, "u[0-9][0-9].cs")))
    with cf.ThreadPoolExecutor(3) as ex:
        kq = list(ex.map(chay, ids))
    for uid, ma, out in kq:
        print(uid, "OK" if ma == 0 else "CO LOI"); print(out.rstrip())
    sys.exit(any(ma for _, ma, _ in kq))
