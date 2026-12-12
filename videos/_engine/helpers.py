# -*- coding: utf-8 -*-
"""Small HTML pieces for slides scenes, and the usual first Rider step. `from helpers import *` in a spec."""
from build import hl, esc

def IN(t):
    """keyboard input inside a console line (green)"""
    return "\x01%s\x02" % t

def box(name, value="", kind="", id="", w=260, h=230, fs=70):
    """a variable drawn as a box: lid = type, inside = value (#id-v), label = name"""
    return ('<div id="%s" style="position:relative;width:%dpx;height:%dpx;flex:none">'
            '<div style="position:absolute;left:0;right:0;top:44px;bottom:0;background:#f5d98b;border:4px solid var(--ink);border-radius:0 0 14px 14px;box-shadow:8px 8px 0 var(--ink)"></div>'
            '<div style="position:absolute;left:-12px;right:-12px;top:0;height:50px;background:var(--accent);border:4px solid var(--ink);border-radius:10px;display:flex;align-items:center;justify-content:center;font:700 28px var(--mono)"><span>%s</span></div>'
            '<div id="%s-v" style="position:absolute;left:0;right:0;top:58px;bottom:56px;display:flex;align-items:center;justify-content:center;font:700 %dpx var(--mono)"><span>%s</span></div>'
            '<div style="position:absolute;left:18px;right:18px;bottom:12px;background:#fff;border:3px solid var(--ink);border-radius:8px;text-align:center;font:700 28px var(--mono)"><span>%s</span></div></div>') % (id, w, h, esc(kind), id, fs, esc(value), esc(name))

def term(lines, id="", fs=30, light=False):
    """plain text block (console look; light = paper)"""
    st = "font-size:%dpx;" % fs + ("background:var(--console);color:var(--ink);" if light else "")
    return '<div class="term" id="%s" style="%s">%s</div>' % (id, st, "".join('<div id="%s-%d"><span>%s</span></div>' % (id, i, esc(l) if l else " ") for i, l in enumerate(lines)))

def codeb(lines, id="", fs=30):
    """small dark code block, one div per line (#id-N)"""
    return '<div class="term" id="%s" style="font-size:%dpx;background:var(--ide-bg);color:var(--ide-text)">%s</div>' % (id, fs, "".join('<div id="%s-%d">%s</div>' % (id, i, hl(l) if l else "<span> </span>") for i, l in enumerate(lines)))

def card(title, body="", id="", style=""):
    return '<div class="card" id="%s" style="%s"><div class="mid"><span>%s</span></div>%s</div>' % (id, style, title, '<p class="sm" style="margin-top:10px;color:var(--ink)"><span>%s</span></p>' % body if body else "")

def grid(head, rows, widths, fs=32, id="r", mono=True):
    """table: head + rows (#id0, #id1...); cells are html"""
    def line(cells, i, hd):
        st = "display:flex;border-bottom:3px solid var(--ink);" + ("background:var(--ink);color:#fff;" if hd else "background:var(--paper);")
        return '<div%s style="%s">%s</div>' % ("" if hd else ' id="%s%d"' % (id, i), st, "".join(
            '<div style="width:%dpx;padding:%dpx 22px;font:%s %dpx/1.25 var(--%s)"><span>%s</span></div>' % (w, 10 if len(rows) > 6 else 15, "700" if hd else "600", fs - 4 if hd else fs, "sans" if hd or not mono else "mono", c) for c, w in zip(cells, widths)))
    return '<div style="display:inline-block;border:3px solid var(--ink);border-bottom:0;border-radius:12px;overflow:hidden">%s%s</div>' % (line(head, 0, True), "".join(line(r, i, False) for i, r in enumerate(rows)))

def center(*parts, gap=50):
    return '<div class="flex" style="height:100%%;justify-content:center;gap:%dpx">%s</div>' % (gap, "".join(parts))

def col(*parts, gap=26, style=""):
    return '<div class="col" style="gap:%dpx;%s">%s</div>' % (gap, style, "".join(parts))

def arrow(id="", t="→"):
    return '<div class="arrow" id="%s"><span>%s</span></div>' % (id, t)

def start(cue="bước một", clear="Delete", label="Mở Program.cs, Ctrl + A, Delete"):
    """Rider step 1: open Program.cs, select all, delete (variants[0] = old code, variants[1] = [''])"""
    return [{"cue": cue, "label": label, "mouse": "tree", "select_file": 0},
            {"cue": "Control cộng A", "keys": (["Ctrl", "A"], "Chọn hết"), "khold": 1.6},
            {"cue": clear, "keys": (["Delete"], "Xóa"), "v": 1, "khold": 1.6}]

def T(v, cue, span, label=None, frm=None, **kw):
    """type variant v from the previous one over `span` seconds"""
    d = {"cue": cue, "v": v, "type": True, "from_v": v - 1 if frm is None else frm, "span": span}
    if label:
        d["label"] = label
    d.update(kw)
    return d

def run(cue, k=0, **kw):
    """Shift + F10 then Run result k"""
    d = {"cue": cue, "keys": (["Shift", "F10"], "Chạy"), "run": k, "khold": 1.8}
    d.update(kw)
    return d

def cells(vals, id="c", w=150, fs=64, hl_=(), idx=True, h=None):
    """array drawn as a row of cells: #id0, #id1...; value span = #id0-v; index under each cell"""
    h = h or w
    return '<div class="flex" style="gap:0">%s</div>' % "".join(
        '<div id="%s%d" style="text-align:center"><div id="%s%d-v" style="width:%dpx;height:%dpx;border:4px solid var(--ink);margin-left:%dpx;background:%s;display:flex;align-items:center;justify-content:center;font:700 %dpx var(--mono)"><span>%s</span></div>%s</div>'
        % (id, i, id, i, w, h, 0 if i == 0 else -4, "var(--accent)" if i in hl_ else "var(--paper)", fs, v if str(v).startswith("<") else esc(str(v)),
           '<div style="font:700 30px var(--mono);margin-top:10px;color:var(--muted)"><span>%d</span></div>' % i if idx else "") for i, v in enumerate(vals))

def table2(m, id="m", w=130, fs=56, hl_=(), idx=True):
    """2D array drawn as a grid, cell id = #idRC; row/column numbers around"""
    out = []
    if idx:
        out.append('<div class="flex" id="%shd" style="gap:0">%s</div>' % (id, "".join('<div style="width:%dpx;text-align:center;font:700 30px var(--mono);color:var(--muted)"><span>%s</span></div>' % (60 if c < 0 else w, "" if c < 0 else c) for c in range(-1, len(m[0])))))
    for r, row in enumerate(m):
        out.append('<div class="flex" style="gap:0" id="%sr%d">%s%s</div>' % (id, r, '<div style="width:60px;font:700 30px var(--mono);color:var(--muted)"><span>%d</span></div>' % r if idx else "", "".join(
            '<div id="%s%d%d" style="width:%dpx;height:%dpx;border:4px solid var(--ink);margin:-2px;background:%s;display:flex;align-items:center;justify-content:center;font:700 %dpx var(--mono)"><span>%s</span></div>' % (id, r, c, w, int(w * .85), "var(--accent)" if (r, c) in hl_ else "var(--paper)", fs, v) for c, v in enumerate(row))))
    return '<div style="flex:none">%s</div>' % "".join(out)
