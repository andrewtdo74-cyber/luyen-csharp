#!/usr/bin/env python3
"""Ghep huong dan + code mau + man hinh mau cua game zombie console thanh data/game-console.json.

    python3 tools/verify_game_console.py    # chay that code mau truoc (can .NET)
    python3 tools/build_game_console.py

Nguon trong tools/game_console/:
  huong_dan/NN.md   16 manh, moi manh hoc xong Level NN thi lam (cu phap: xem README, muc "Game zombie console")
  code/NN-K.cs      TOAN BO Program.cs sau buoc K cua manh NN; buoc sau viet tiep tu buoc truoc
  man_hinh/NN-K.txt man hinh khi chay buoc do, do verify_game_console.py sinh ra (khong sua tay)
"""
import difflib, json, re, sys
from pathlib import Path

GOC = Path(__file__).parent / 'game_console'
RA = Path(__file__).parent.parent / 'data' / 'game-console.json'

def doc_huong_dan():
    ds = []
    for f in sorted((GOC / 'huong_dan').glob('*.md')):
        phan = re.split(r'^=== ', f.read_text(), flags=re.M)
        dau, than = {}, []
        for l in phan[0].splitlines():
            m = re.match(r'(TEN|PHUT|DUNG|MOTA): (.*)', l)
            if m and not than: dau[m[1]] = m[2].strip()
            elif l.strip() or than: than.append(l)
        x = {'n': int(f.stem), 'ten': dau['TEN'], 'phut': int(dau['PHUT']), 'dung': dau['DUNG'], 'mota': dau['MOTA'], 'md': '\n'.join(than).strip(), 'buoc': [], 'them': ''}
        for p in phan[1:]:
            tua, _, md = p.partition('\n')
            if tua.strip() == 'THEM': x['them'] = md.strip(); continue
            assert tua.startswith('BUOC '), (f.name, tua)
            goi_y, lan, giu, sua = [], [], [], None
            for l in md.splitlines():
                if l.startswith('GOIY: '): goi_y.append(l[6:].strip())
                elif l.startswith('IN:'):
                    v = l[3:][1:] if l[3:4] == ' ' else l[3:]
                    if v.strip() == 'khong': lan = None
                    else: lan.append(v.split(' | ') if v.strip() else [])
                elif l.startswith('SUA: '): sua = json.loads(l[5:])
                else: giu.append(l)
            assert goi_y and lan != [], (f.name, tua, 'thieu GOIY hoac IN')
            assert not sua or lan and len(lan) == 2, (f.name, tua, 'SUA can dung hai dong IN')
            x['buoc'].append({'ten': tua[5:].strip(), 'md': '\n'.join(giu).strip(), 'goi_y': goi_y, 'lan': lan, 'sua': sua})
        ds.append(x)
    return ds

def khac(cu, moi):
    """Cac doan doi giua hai ban code: [dong bat dau, [[loai, chu], ...]], loai: ' ' giu, '+' them, '-' bo.
    Bo qua thut le: boc code cu vao if/while thi chi hien dong if/while."""
    a, b = cu.splitlines(), moi.splitlines(); ra = []
    for nhom in difflib.SequenceMatcher(None, [l.strip() for l in a], [l.strip() for l in b], autojunk=False).get_grouped_opcodes(1):
        d = []
        for op, i1, i2, j1, j2 in nhom:
            if op == 'equal': d += [[' ', l] for l in b[j1:j2]]
            else: d += [['-', l] for l in a[i1:i2]] + [['+', l] for l in b[j1:j2]]
        ra.append([nhom[0][3] + 1, d])
    return ra

def main():
    from verify_game_console import ma_bam
    ds, truoc, man_cu, loi = doc_huong_dan(), '', '', []
    for m in ds:
        for k, b in enumerate(m['buoc'], 1):
            ma = f"{m['n']:02}-{k}"; code = (GOC / 'code' / f'{ma}.cs').read_text().rstrip('\n')
            if '//' in re.sub(r'"[^"\n]*"', '', code): loi.append(f'{ma}: code mau co ghi chu')
            if re.search(r'[^\x00-\x7f]', code): loi.append(f'{ma}: code mau co dau tieng Viet')
            b['khac'] = khac(truoc, code)
            lan, sua = b.pop('lan'), b.pop('sua'); b['so'] = lan is not None and len(lan) == 1
            if lan is None: b['man'] = ''
            else:
                f = GOC / 'man_hinh' / f'{ma}.txt'; bam, _, man = f.read_text().partition('\n') if f.exists() else ('', '', '')
                if bam != '#' + ma_bam((GOC / 'code' / f'{ma}.cs').read_text(), lan, sua): loi.append(f'{ma}: man hinh mau cu, chay lai verify_game_console.py')
                b['man'] = man.rstrip('\n'); b['go'] = lan
                # dong moi so voi buoc truoc (ke ca manh truoc), de trang lam mo phan cu; giong = khong doi chu nao
                x, y = man_cu.splitlines(), b['man'].splitlines()
                b['moi'] = [j for op, _, _, j1, j2 in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes() if op != 'equal' for j in range(j1, j2) if y[j].strip()] if man_cu else []
                b['giong'] = man_cu == b['man']
                man_cu = b['man']
            truoc = code
        m['code'] = truoc
    if [m['n'] for m in ds] != list(range(1, len(ds) + 1)): loi.append('thieu manh')
    if loi: print('\n'.join(loi)); sys.exit(1)
    RA.write_text(json.dumps({'manh': ds}, ensure_ascii=False, separators=(',', ':')) + '\n')
    print(f"{RA.name}: {len(ds)} manh, {sum(len(m['buoc']) for m in ds)} buoc, {RA.stat().st_size // 1024} KB")

if __name__ == '__main__':
    main()
