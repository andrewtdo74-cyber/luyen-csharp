#!/usr/bin/env python3
"""Chay that tung buoc cua game zombie console, ghi man hinh mau vao tools/game_console/man_hinh/NN-K.txt.

    python3 tools/verify_game_console.py            # chay nhung buoc da doi (code hoac IN:)
    python3 tools/verify_game_console.py 07 08-2    # chi chay vai manh / vai buoc
    python3 tools/verify_game_console.py --het      # chay lai tat ca

Can .NET SDK 8 tro len. Chay theo vung vi-VN nhu may Windows tieng Viet (so le dung dau phay).
Chu nguoi choi go duoc boc trong [[...]]. Nhieu dong IN: = tat game roi mo lai, cac file luu con nguyen.
Dong SUA: {json} (can dung hai dong IN:) = giua hai lan chay thi sua save.json, nhu nguoi choi tu sua bang tay.
"""
import hashlib, json, os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from build_game_console import GOC, doc_huong_dan

RA = GOC / 'man_hinh'
MOI_TRUONG = dict(os.environ, LANG='vi_VN.UTF-8', LC_ALL='vi_VN.UTF-8', DOTNET_CLI_TELEMETRY_OPTOUT='1', DOTNET_NOLOGO='1')
PROJ = '''<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup><OutputType>Exe</OutputType><TargetFramework>net{v}.0</TargetFramework>
<ImplicitUsings>enable</ImplicitUsings><Nullable>enable</Nullable><AssemblyName>p</AssemblyName></PropertyGroup></Project>'''
# Thay Console.ReadLine() bang ban in lai chu vua go; het chu thi dung chuong trinh (nhu bam nut Stop)
DOC_PHIM = '''
static class __K { public static string Doc() { var s = Console.In.ReadLine(); if (s == null) { Console.Out.Flush(); Environment.Exit(9); } Console.WriteLine("[[" + s + "]]"); return s!; } }
'''

def ma_bam(code, lan, sua=None):
    return hashlib.sha256((code + repr(lan) + (json.dumps(sua) if sua else '')).encode()).hexdigest()[:16]

def tron(cu, moi):
    for k, x in moi.items():
        assert k in cu, f'save.json khong co {k}'
        if isinstance(x, dict): tron(cu[k], x)
        else: cu[k] = x
    return cu

def chay(ma, code, lan, sua, v):
    with tempfile.TemporaryDirectory() as d:
        src = re.sub(r'const int Nhip(\w+) = \d+', r'const int Nhip\1 = 0', code.replace('Console.ReadLine()', '__K.Doc()')) + DOC_PHIM
        Path(d, 'p.csproj').write_text(PROJ.format(v=v)); Path(d, 'Program.cs').write_text(src)
        b = subprocess.run(['dotnet', 'build', '-nologo', '-v', 'q', '-o', d + '/ra'], cwd=d, capture_output=True, text=True, env=MOI_TRUONG)
        if b.returncode:
            return ma, None, '\n'.join(sorted({l.split(' [')[0] for l in b.stdout.splitlines() if 'error' in l}))
        canh_bao = len({l.split(' [')[0] for l in b.stdout.splitlines() if 'warning' in l})
        choi = Path(d, 'choi'); choi.mkdir(); man = []
        for i, x in enumerate(lan):
            if i and sua: f = choi / 'save.json'; f.write_text(json.dumps(tron(json.loads(f.read_text()), sua)))
            r = subprocess.run(['dotnet', d + '/ra/p.dll'], input='\n'.join(x) + ('\n' if x else ''), capture_output=True, text=True, cwd=choi, env=MOI_TRUONG, timeout=20)
            if 'Unhandled' in r.stderr or r.returncode not in (0, 9):
                return ma, None, f'thoat ma {r.returncode}: {r.stderr[:400]}'
            man.append(r.stdout.rstrip('\n'))
        return ma, man, f'{sum(len(m.splitlines()) for m in man)} dong, {canh_bao} canh bao'

def main():
    chon = [a for a in sys.argv[1:] if not a.startswith('--')]; het = '--het' in sys.argv
    v = subprocess.run(['dotnet', '--version'], capture_output=True, text=True).stdout.split('.')[0]
    RA.mkdir(exist_ok=True); viec = []
    for m in doc_huong_dan():
        for k, b in enumerate(m['buoc'], 1):
            ma = f"{m['n']:02}-{k}"
            if chon and not any(ma.startswith(c) for c in chon): continue
            code, f = (GOC / 'code' / f'{ma}.cs').read_text(), RA / f'{ma}.txt'
            if b['lan'] is None: f.unlink(missing_ok=True); continue
            bam = ma_bam(code, b['lan'], b['sua'])
            if not het and not chon and f.exists() and f.read_text().startswith(f'#{bam}\n'): continue
            viec.append((ma, code, b['lan'], b['sua'], bam))
    hong = 0
    with ThreadPoolExecutor(os.cpu_count()) as ex:
        for (ma, man, tin), x in zip(ex.map(lambda x: chay(*x[:4], v), viec), viec):
            print(ma, 'OK ' if man is not None else 'HONG', tin)
            if man is None: hong += 1; continue
            (RA / f'{ma}.txt').write_text(f'#{x[4]}\n' + (f"\n===TAT GAME, {'SUA save.json, ' if x[3] else 'ROI '}MO LAI===\n").join(man) + '\n')
    print(f'{len(viec)} buoc da chay, {hong} hong')
    sys.exit(1 if hong else 0)

if __name__ == '__main__':
    main()
