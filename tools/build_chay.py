#!/usr/bin/env python3
"""Tao du lieu cho khung "Chay tung dong" (:::chay) trong tools/bai_giang/*.md.

Trong bai giang viet:
  :::chay Chu thich
  @@IN: An                 (moi dong @@IN la mot lan nguoi dung go)
  @@CHON: Thu voi score =  (nhan cua cac nut chon, dung khi co ⟦a|b|c⟧)
  int score = ⟦75|90|40⟧;  (moi lua chon thanh mot lan chay rieng; dung duoc ca trong @@IN)
  score++;   //? cau giai thich THEM vao sau loi giai thich tu dong
  score--;   //! cau giai thich THAY cho loi giai thich tu dong
  :::
Code duoc CHAY THAT bang .NET (tools/chay), ghi lai tung buoc, roi script nay dat loi giai thich tieng Viet.
Ket qua luu o tools/bai_giang/chay.json; build_bai_giang.py lay tu do nen soan bai khac khong can .NET.
Chay: python3 tools/build_chay.py   (can .NET SDK 8+), roi build_bai_giang.py va build_lessons.py
      them --xem <id> de doc cac buoc cua mot bai
"""
import glob, hashlib, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, "tools", "bai_giang")
KHO = os.path.join(DIR, "chay.json")
ALT = re.compile(r"⟦(.*?)⟧")
BLOCK = re.compile(r"^:::chay ?(.*)\n([\s\S]*?)\n:::$", re.M)


def key(body):
    return hashlib.sha1(body.encode()).hexdigest()[:12]


def variants(body):
    """-> [(ten lua chon, code hien thi, code chay, dong nhap, them{dong: chu}, thay{dong: chu})], nhan"""
    nhan = ""
    alts = [a.split("|") for a in ALT.findall(body)]
    n = len(alts[0]) if alts else 1
    assert all(len(a) == n for a in alts), f"so lua chon khong deu: {alts}"
    out = []
    for k in range(n):
        code, inp, them, thay = [], [], {}, {}
        for l in ALT.sub(lambda m: m[1].split("|")[k], body).split("\n"):
            if l.startswith("@@CHON:"): nhan = l[7:].strip(); continue
            if l.startswith("@@IN:"): inp.append(l[5:].strip()); continue
            m = re.match(r"^(.*?)\s*//([?!])\s*(.*)$", l)
            if m: l = m[1]; (them if m[2] == "?" else thay)[len(code)] = m[3]
            code.append(l)
        out.append((alts[0][k] if alts else "", "\n".join(code), inp, them, thay))
    return out, nhan


# ---------- loi giai thich ----------
def q(s): return f"`{s}`"


def the(e, v):
    """thay ten bien bang gia tri: 'a + b' -> '17 + 5'"""
    s = e["s"]
    for off, n in sorted(e["ids"], reverse=True):
        if n in v: s = s[:off] + v[n] + s[off + len(n):]
    return s


def tinh(e, v, ra):
    """'Tính `a + b`: `17 + 5` ra `22`'"""
    t = the(e, v)
    if e["k"] == "id": return f"Mở hộp {q(e['s'])} thấy {q(ra)}"
    return f"Tính {q(e['s'])}" + (f": {q(t)}" if t != e["s"] else "") + f" ra {q(ra)}"


def in_ra(val, t):
    """gia tri nhu khi hien tren man hinh may dat vung Viet Nam"""
    return val.strip('"') if t == "string" else val.capitalize() if t == "bool" else val.replace(".", ",") if t in ("double", "decimal", "float") else val


def lap_day(e, holes, v):
    ds = []
    for h, val in zip(e["holes"], holes):
        x = h["e"]; t = the(x, v)
        ds.append(f"{q(h['src'])} thành {q(in_ra(val, x['t']))}" + (f" (vì {q(t)})" if x["k"] == "tinh" and t != x["s"] else ""))
    return "Điền giá trị vào chỗ trống: " + ", ".join(ds)


def doc_phim(e, ra, go):
    """gia tri lay tu ban phim"""
    s = e["s"]
    if s == "Console.ReadLine()": return f"Bạn gõ {q(go)} rồi nhấn **Enter**. {q('ReadLine')} trả về chuỗi {q(ra)}"
    m = re.match(r"^(int|double|decimal)\.Parse\(Console\.ReadLine\(\)\)$", s)
    if m: return f"Bạn gõ {q(go)} rồi nhấn **Enter**. {q('ReadLine')} trả về chuỗi {q(chr(34) + go + chr(34))}, rồi {q(m[1] + '.Parse')} đổi chuỗi đó thành số {q(ra)}"


def thu_doi(e, ra, v2):
    m = re.match(r"^\w+\.TryParse\((.*), out \w+ (\w+)\)$", e["s"])
    if not m: return None
    return (f"Đổi được sang số, nên hộp {q(m[2])} nhận {q(v2[m[2]])} và {q('TryParse')} trả về {q('true')}" if ra == "true"
            else f"Không đổi được sang số, nhưng chương trình **không dừng**: hộp {q(m[2])} nhận {q(v2[m[2]])} và {q('TryParse')} trả về {q('false')}")


def giai_thich(nd, ev, v, st):
    k, i, v2 = nd["k"], nd["info"], dict(map(tuple, ev["vars"] or []))
    if k == "tao":
        o = []
        for it in i["items"]:
            hop = f"hộp {q(it['n'])} kiểu {q(it['t'])}"; e = it["e"]; ra = v2.get(it["n"])
            if not e: o.append(f"Tạo {hop}. Hộp **chưa có giá trị** bên trong."); continue
            if st["go"] is not None and doc_phim(e, ra, st["go"]): o.append(f"{doc_phim(e, ra, st['go'])}. Cất vào {hop}."); continue
            if thu_doi(e, ra, v2): o.append(f"{thu_doi(e, ra, v2)}. Kết quả {q(ra)} cất vào {hop}."); continue
            doan = " (máy tự đoán kiểu)" if i["isVar"] else ""
            if e["k"] == "lit": o.append(f"Tạo {hop}{doan}, cất {q(ra)} vào." + (" Có `const` nên hộp bị **khóa**, không đổi được nữa." if i["isConst"] else ""))
            elif e["k"] == "id": o.append(f"Mở hộp {q(e['s'])} thấy {q(ra)}, **chép** {q(ra)} sang {hop}.")
            elif e["k"] == "mau": o.append(f"{lap_day(e, ev['h'], v)}. Cất {q(ra)} vào {hop}{doan}.")
            else: o.append(f"{tinh(e, v, ra)}. Tạo {hop}{doan}, cất {q(ra)} vào.")
            v = {**v, it["n"]: ra}
        return " ".join(o)
    if k == "gan":
        n, e, ra, cu = i["n"], i["e"], v2.get(i["n"]), v.get(i["n"])
        mat = f" Giá trị cũ {q(cu)} bị thay mất." if cu is not None and cu != ra else ""
        if i["op"] != "=":
            ph = i["op"][0]; r = e["s"] if e["k"] in ("lit", "id") else f"({e['s']})"; r2 = the(e, v) if e["k"] in ("lit", "id") else f"({the(e, v)})"
            return f"Dòng này nghĩa là {q(f'{n} = {n} {ph} {r}')}. Máy tính {q(f'{cu} {ph} {r2}')} ra {q(ra)}, cất lại vào hộp {q(n)}."
        if st["go"] is not None and doc_phim(e, ra, st["go"]): return f"{doc_phim(e, ra, st['go'])}. Cất vào hộp {q(n)}.{mat}"
        if e["k"] == "lit": return f"Cất {q(ra)} vào hộp {q(n)}.{mat}"
        if e["k"] == "id": return f"Mở hộp {q(e['s'])} thấy {q(ra)}, **chép** vào hộp {q(n)}.{mat}"
        if e["k"] == "mau": return f"{lap_day(e, ev['h'], v)}. Cất vào hộp {q(n)}.{mat}"
        return f"Tính vế phải trước: {tinh(e, v, ra)[5:]}. Rồi cất {q(ra)} vào hộp {q(n)}.{mat}"
    if k == "tang":
        return f"{'Tăng' if i['op'] == '++' else 'Giảm'} hộp {q(i['n'])} {'thêm' if i['op'] == '++' else 'đi'} 1: từ {q(v[i['n']])} thành {q(v2[i['n']])}."
    if k == "in":
        e = i["e"]; dau_dong = st["out"] == "" or st["out"].endswith("\n")
        if not e: return "Trong ngoặc không có gì để in, máy chỉ **xuống dòng**" + (", nên hiện ra một dòng trống." if dau_dong else ".")
        sau = ", rồi **xuống dòng**." if i["ln"] else ". Vị trí viết **đứng lại** ngay sau đó, cùng dòng."
        noi = "" if dau_dong else " nối tiếp vào dòng đang viết"
        ra = ev["o"][:-1] if i["ln"] else ev["o"]
        if e["k"] == "lit": return ("In chữ trong nháy kép" if e["s"].endswith('"') else f"In {q(e['s'])}") + noi + sau
        if e["k"] == "mau": return f"{lap_day(e, ev['h'], v)}. In cả câu{noi}{sau}" if e["holes"] else f"In câu{noi}{sau}"
        if e["k"] == "id": return f"Mở hộp {q(e['s'])}, thấy {q(v.get(e['s']))}. In ra{noi}{sau}"
        if "\n" in ra or not ra.strip(): return f"Tính {q(e['s'])}, in kết quả{noi}{sau}"
        return f"{tinh(e, v, chr(34) + ra + chr(34) if e['t'] == 'string' else ra)}. In ra{noi}{sau}"
    if k == "dk":
        e, dung = i["e"], ev["r"] == "1"; t = the(e, v)
        hoi = f"Hỏi: {q(e['s'])}? " + (f"Thay số vào: {q(t)} là " if t != e["s"] else "Câu trả lời là ") + ("**đúng**" if dung else "**sai**")
        if i["of"] == "if":
            return hoi + (f", nên làm lệnh đi kèm {q(i['lenh'])}." if dung and i["lenh"] else ", nên đi vào khối `{ }` ngay bên dưới." if dung else {"": f", nên **bỏ qua** lệnh đi kèm {q(i['lenh'])}." if i["lenh"] else ", nên **bỏ qua** khối `{ }` ngay bên dưới.", "else": ", nên bỏ qua khối này và đi vào `else`.", "if": ", nên bỏ qua khối này, hỏi tiếp `else if`."}[i["el"]])
        if i["of"] == "do": return hoi + (", nên quay lên `do` làm thêm lần nữa." if dung else ", nên **thoát** vòng lặp.")
        if dung: return hoi + f", nên làm thân vòng lặp, lần thứ {st['lan']}."
        dem = i.get("dem") or []
        return hoi + ", nên **thoát** vòng lặp." + (f" Hộp {q(dem[0])} chỉ dùng trong vòng lặp nên sẽ biến mất ở bước sau." if dem else "")
    if k == "moi": return f"Lấy phần tử tiếp theo là {q(v2[i['n']])}, cất vào hộp {q(i['n'])}. Đây là lần lặp thứ {st['lan']}."
    if k == "moihet": return f"Đã lấy hết phần tử của {q(i['e']['s'])}, **thoát** vòng lặp."
    if k == "switch": return f"Lấy giá trị của {q(i['e']['s'])} là {q(ev['r'])}, đem so với từng `case` từ trên xuống."
    if k == "case":
        x = the(i["e"], v)
        return f"{q(x)} khớp với {q('case ' + st['nhan_case'])}, nên đi vào đây." if st["nhan_case"] else f"{q(x)} không khớp `case` nào, nên đi vào `default`."
    if k == "break": return "`break`: xong việc, ra khỏi `switch`." if i["of"] == "switch" else "Gặp `break`: **thoát hẳn** vòng lặp, dù điều kiện vẫn còn đúng."
    if k == "continue": return "Gặp `continue`: **bỏ phần còn lại** của lần này, sang lần kế tiếp."
    return f"Máy chạy lệnh {q(i['e']['s'])}."


def dung_buoc(code, r, them, thay):
    L = code.split("\n"); v, out, lan, go, steps, da_them = {}, "", {}, None, [], set()
    kieu = {}
    for nd in r["nodes"].values():
        for it in (nd["info"] or {}).get("items", []): kieu[it["n"]] = it["t"]
        if nd["k"] == "moi": kieu[nd["info"]["n"]] = nd["info"]["t"]
    for m in re.finditer(r"out (\w+) (\w+)", code): kieu[m[2]] = m[1]
    trong = []  # hop da tao nhung chua co gia tri
    for ev in r["ev"]:
        nd = r["nodes"][str(ev["id"])]; k = nd["k"]; me = nd["loops"][-1] if nd["loops"] else None
        if ev["t"] == "L": lan[me] = int(k == "dk" and nd["info"]["of"] == "do"); continue
        if (m := re.search("\x01(.*)\x02", ev["o"] or "")): go = m[1]
        l0, l1, c0, c1 = nd["l0"], nd["l1"], nd["c0"], nd["c1"]
        st = dict(out=out, go=go, lan=0, nhan_case=None)
        s = {}
        if ev["t"] == "W":
            s = dict(n="Máy **dừng lại chờ** bạn gõ chữ và nhấn **Enter**. Chưa có gì xảy ra cho tới lúc đó.", w=1); vs = v
        elif ev["t"] == "X":
            s = dict(n=f"Chương trình **dừng giữa chừng** vì lỗi: {q(ev['r'])}. Các dòng phía sau không chạy nữa.", x=1); vs = v
        else:
            if k == "dk" and nd["info"]["of"] in ("while", "for"):
                if ev["r"] == "1": lan[me] += 1
            elif k == "moi": lan[me] += 1
            st["lan"] = lan.get(me, 0)
            if k == "case":
                gt = the(nd["info"]["e"], v)
                hit = next((b for b in nd["info"]["labs"] if b["s"] == gt), None) or next(b for b in nd["info"]["labs"] if b["s"] is None)
                st["nhan_case"] = hit["s"]; l0 = l1 = hit["l"]; c0, c1 = hit["c0"], hit["c1"]
            vs = dict(map(tuple, ev["vars"] or []))
            vs.update({n: v[n] for n in trong if n not in vs and n in v})  # Roslyn chua chac bien da co gia tri (trong vong lap), nhung hop van giu gia tri cu
            s = dict(n=thay.get(l0) or giai_thich(nd, ev, v, st))
            if k == "tao" and L[l0].strip().startswith("for"): s["n"] = "Bắt đầu vòng lặp, việc này chỉ làm **một lần**. " + s["n"]
            if k == "dk": s["d"] = int(ev["r"])
            if k == "tao": trong += [it["n"] for it in nd["info"]["items"] if not it["e"]]
            if l0 in them and l0 not in da_them and k not in ("tang",) : s["n"] += " " + them[l0]; da_them.add(l0)
        if ev["o"]:
            s["o"] = ev["o"]; out += ev["o"]
        vong = [lan.get(x, 0) for x in nd["loops"]]
        s["l"] = [l0, l1]
        if L[l0][:c0].strip() or L[l1][c1:].split("//")[0].strip(): s["c"] = [c0, c1]
        s["v"] = [[n, kieu.get(n, ""), x] for n, x in vs.items()] + [[n, kieu.get(n, ""), None] for n in trong if n not in vs]
        if any(vong): s["g"] = [x for x in vong if x]
        if k == "dk" and nd["info"]["of"] == "do" and ev["r"] == "1": lan[me] += 1
        steps.append(s); v = vs if ev["t"] in "AC" else v
    return steps


def main():
    xem = sys.argv[2:] if sys.argv[1:2] == ["--xem"] else []
    jobs, meta = [], []
    for p in sorted(glob.glob(os.path.join(DIR, "*.md"))):
        lid = os.path.basename(p)[:-3]
        for cap, body in BLOCK.findall(open(p, encoding="utf-8").read()):
            vs, nhan = variants(body)
            for ten, code, inp, them, thay in vs:
                jobs.append(dict(code=code, inp=inp)); meta.append((lid, cap, key(body), nhan, ten, code, them, thay))
    prj = os.path.join(ROOT, "tools", "chay")
    b = subprocess.run(["dotnet", "build", "-nologo", "-v", "q"], cwd=prj, capture_output=True, text=True)
    if b.returncode: sys.exit(b.stdout)
    r = subprocess.run(["dotnet", os.path.join(prj, "bin/Debug/net8.0/chay.dll")], input=json.dumps(jobs), capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr)
    kho, loi = {}, 0
    for (lid, cap, k, nhan, ten, code, them, thay), kq in zip(meta, json.loads(r.stdout)):
        if kq["err"]: loi += 1; print(f"SAI {lid} «{cap}» {ten}: {kq['err']}"); continue
        st = dung_buoc(code, kq, them, thay)
        o = kho.setdefault(k, dict(nhan=nhan, ban=[]))
        o["ban"].append(dict(t=ten, c=code, s=st))
        if lid in xem:
            print(f"\n## {lid} «{cap}» {ten}")
            for i, s in enumerate(st, 1): print(f"{i:3} d{s['l'][0] + 1}{s.get('c', '')} {s['n']}  | {' '.join(f'{a}={c}' for a, _, c in s['v'])} | {s.get('o', '')!r} {s.get('g', '')}")
    print(f"{len(jobs)} lan chay, {loi} loi")
    if loi: sys.exit(1)
    with open(KHO, "w", encoding="utf-8") as f:
        f.write("{\n" + ",\n".join(f"{json.dumps(k)}: {json.dumps(v, ensure_ascii=False, separators=(',', ':'))}" for k, v in sorted(kho.items())) + "\n}\n")


if __name__ == "__main__":
    main()
