#!/usr/bin/env python3
"""Bien dich va chay thu moi cau hoi ngan (tools/cau_nhanh) bang .NET 8, tat ca trong mot tien trinh nen chi mat vai giay.

- DOAN: ket qua chay phai trung dap an dung ('Báo lỗi...' = phai khong bien dich duoc). HOI 'mấy dòng': dem dong ket qua.
- LOI: code phai bao loi dung o dong DONG, thay SUA thi chay duoc. Co RA: code chay duoc nhung ra sai, thay SUA thi ra dung RA.
- DIEN: dien dap an dung thi ra RA, dien dap an sai thi khong.
Chay: python3 tools/verify_nhanh.py     (can dotnet SDK 8)
"""
import glob, json, os, re, subprocess, sys, tempfile
from build_nhanh import tat_ca

RUNNER = r"""
using System.Globalization; using System.Reflection; using System.Text.Json;
using Microsoft.CodeAnalysis; using Microsoft.CodeAnalysis.CSharp;
CultureInfo.DefaultThreadCurrentCulture = CultureInfo.CurrentCulture = CultureInfo.InvariantCulture;
var refs = ((string)AppContext.GetData("TRUSTED_PLATFORM_ASSEMBLIES")!).Split(':').Where(p => Path.GetFileName(p).StartsWith("System.") || p.EndsWith("mscorlib.dll")).Select(p => (MetadataReference)MetadataReference.CreateFromFile(p)).ToList();
var usings = CSharpSyntaxTree.ParseText("global using System; global using System.Linq; global using System.Collections.Generic; global using System.IO;");
var stdout = Console.Out; var res = new List<object>();
foreach (var j in JsonDocument.Parse(File.ReadAllText(args[0])).RootElement.EnumerateArray()) {
  var tree = CSharpSyntaxTree.ParseText(j.GetProperty("code").GetString()!);
  var c = CSharpCompilation.Create("a" + res.Count, new[] { usings, tree }, refs, new CSharpCompilationOptions(OutputKind.ConsoleApplication));
  using var ms = new MemoryStream(); var r = c.Emit(ms);
  var e = r.Diagnostics.Where(d => d.Severity == DiagnosticSeverity.Error).ToList();
  if (e.Count > 0) { res.Add(new { ok = false, dong = e.Select(d => d.Location.GetLineSpan().StartLinePosition.Line).ToArray(), ra = e[0].GetMessage() }); continue; }
  var w = new StringWriter { NewLine = "\n" }; Console.SetOut(w); Console.SetIn(new StringReader(j.GetProperty("go").GetString()!));
  var main = Assembly.Load(ms.ToArray()).EntryPoint!;
  try { main.Invoke(null, main.GetParameters().Length == 0 ? null : new object[] { Array.Empty<string>() }); } catch (TargetInvocationException x) { w.Write("CRASH " + x.InnerException!.Message); }
  res.Add(new { ok = true, dong = Array.Empty<int>(), ra = w.ToString() });
}
Console.SetOut(stdout); Console.WriteLine(JsonSerializer.Serialize(res));
"""


def chay(jobs):
    env = dict(os.environ, DOTNET_CLI_TELEMETRY_OPTOUT="1", DOTNET_NOLOGO="1")
    goc = os.path.dirname(os.path.realpath(subprocess.check_output(["which", "dotnet"], text=True).strip()))
    ros = sorted(glob.glob(f"{goc}/sdk/8.*/Roslyn/bincore"))[-1]
    with tempfile.TemporaryDirectory(prefix="nhanh_") as w:
        dll = "".join(f'<Reference Include="{ros}/{n}.dll" />' for n in ("Microsoft.CodeAnalysis", "Microsoft.CodeAnalysis.CSharp"))
        files = {
            "r.csproj": f'<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup><OutputType>Exe</OutputType><TargetFramework>net8.0</TargetFramework><Nullable>enable</Nullable><ImplicitUsings>enable</ImplicitUsings></PropertyGroup><ItemGroup>{dll}</ItemGroup></Project>',
            "nuget.config": "<configuration><packageSources><clear /></packageSources></configuration>",
            "Program.cs": RUNNER,
            "jobs.json": json.dumps([{"code": c, "go": g} for c, g in jobs]),
        }
        for n, t in files.items():
            open(os.path.join(w, n), "w", encoding="utf-8").write(t)
        r = subprocess.run(["dotnet", "run", "--", "jobs.json"], cwd=w, capture_output=True, text=True, env=env)
        if r.returncode:
            sys.exit(r.stdout[-3000:] + r.stderr[-3000:])
        return json.loads(r.stdout)


def main():
    jobs, xet = [], []  # xet: (ma cau, vi tri job, ham kiem -> loi hoac None)

    def them(q, code, kiem):
        xet.append((q["id"], len(jobs), kiem)); jobs.append((code, q.get("go", "")))

    gon = lambda s: s.rstrip("\n")
    for q in tat_ca():
        code = q.get("code")
        if q["k"] == "doan":
            d = q["chon"][q["dung"]]
            if d.startswith("Báo lỗi"):
                them(q, code, lambda r: r["ok"] and "phai bao loi")
            else:
                them(q, code, lambda r, d=q.get("ra", d): (not r["ok"] or gon(r["ra"]) != d) and f"can {d!r}")
        elif q["k"] == "hoi" and code:
            n = re.match(r"(\d+) dòng", q["chon"][q["dung"]])
            them(q, code, lambda r, n=n: not r["ok"] and "khong bien dich duoc" or n and len(gon(r["ra"]).split("\n")) != int(n[1]) and "sai so dong")
        elif q["k"] == "loi":
            ln = code.split("\n"); ln[q["dong"]] = q["sua"]
            if "ra" in q:
                them(q, code, lambda r, q=q: (not r["ok"] or gon(r["ra"]) == q["ra"]) and "code goc phai chay va ra sai")
                them(q, "\n".join(ln), lambda r, q=q: (not r["ok"] or gon(r["ra"]) != q["ra"]) and "sua roi van sai")
            else:
                them(q, code, lambda r, q=q: (r["ok"] or q["dong"] not in r["dong"]) and f"phai bao loi o dong {q['dong'] + 1}, thay {r['dong']}")
                them(q, "\n".join(ln), lambda r: not r["ok"] and "sua roi van loi")
        elif q["k"] == "dien":
            for i, c in enumerate(q["chon"]):
                dung = i == q["dung"]
                them(q, code.replace("___", c), lambda r, q=q, dung=dung, c=c: (r["ok"] and gon(r["ra"]) == q["ra"]) != dung and f"dien {c!r}: dung={dung}")
    kq = chay(jobs)
    hong = [f"FAIL {i}: {l} | {kq[j]}" for i, j, k in xet if (l := k(kq[j]))]
    print("\n".join(hong) or "", f"{len(jobs)} lan chay, {len(hong)} loi", sep="\n")
    sys.exit(bool(hong))


main()
