#!/usr/bin/env python3
"""Ham ve dung chung cho hinh SVG trong bai giang (tools/bai_giang/figs_<id>.py)."""
import re

INK, MUT, AC, TEAL, ORG, RED = "var(--ink)", "var(--muted)", "var(--accent)", "var(--c-teal)", "var(--c-orange)", "var(--c-red)"
BG, PLANE, LINE = "var(--bg)", "var(--plane)", "var(--line)"
MONO = 'font-family="var(--mono)"'
CW = 0.6  # be rong 1 ky tu mono / co chu


def svg(w, h, body, label, mid):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}" font-family="inherit" fill="currentColor" style="font-variant-ligatures:none">'
            f'<defs><marker id="{mid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0 0L10 5L0 10z" fill="{MUT}"/></marker></defs>{body}</svg>')


def t(x, y, s, size=15, color=INK, anchor="middle", weight=400, mono=False, extra=""):
    f = MONO if mono else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}" font-weight="{weight}" {f} {extra}>{s}</text>'


def box(cx, cy, name, val, vcol=INK, w=96, h=64, vsize=26):
    x, y = cx - w / 2, cy - h / 2
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{BG}" stroke="{INK}" stroke-width="1.6"/>'
    s += f'<rect x="{x + 8}" y="{y - 12}" width="{max(24, len(name) * 10 + 14)}" height="22" rx="6" fill="{INK}"/>'
    s += t(x + 8 + max(24, len(name) * 10 + 14) / 2, y + 4, name, 14, BG, weight=700, mono=True)
    s += t(cx, cy + vsize * 0.36 + 4, val, vsize, vcol, weight=700, mono=True)
    return s


def arrow(x1, y1, x2, y2, mid, color=MUT, dash=False):
    d = ' stroke-dasharray="5 5"' if dash else ""
    return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{color}" stroke-width="2" fill="none" marker-end="url(#{mid})"{d}/>'


CON_BG, CON_INK = "#14161b", "#e8eaed"  # cua so console luon toi, giong Rider


def console(x, y, w, h, title="Kết quả (khung Run)"):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{CON_BG}" stroke="{LINE}"/>'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="28" rx="10" fill="#262a33"/><rect x="{x}" y="{y + 18}" width="{w}" height="10" fill="#262a33"/>'
    s += t(x + 14, y + 19, title, 12.5, "#aab1bd", "start", 600)
    return s


def editor(x, y, w, h, title="Program.cs"):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{BG}" stroke="{INK}" stroke-width="1.4"/>'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="28" rx="10" fill="{PLANE}"/><rect x="{x}" y="{y + 18}" width="{w}" height="10" fill="{PLANE}"/>'
    s += f'<path d="M{x} {y + 28}L{x + w} {y + 28}" stroke="{LINE}"/>'
    s += t(x + 14, y + 19, title, 12.5, MUT, "start", 600)
    return s


def code_line(x, y, s, size=15):
    """To mau don gian: Console/WriteLine, chuoi, dau cau."""
    out, cx = "", x
    for tok in re.findall(r'"[^"]*"|\w+|\s+|.', s):
        col = TEAL if tok.startswith('"') else AC if tok in ("WriteLine", "Write") else INK
        out += t(cx, y, tok.replace(" ", "&#160;").replace("<", "&lt;"), size, col, "start", 500, True)
        cx += len(tok) * size * CW
    return out


def rect(x, y, w, h, fill=None, stroke=None, rx=10, sw=1.4, extra=""):
    fill = fill or BG
    stroke = stroke or LINE
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def lines(x, y, rows, size=14, color=INK, anchor="start", weight=400, mono=False, gap=None):
    """Nhieu dong chu, rows la list chuoi."""
    gap = gap or size * 1.45
    return "".join(t(x, y + i * gap, r, size, color, anchor, weight, mono) for i, r in enumerate(rows))


def num(cx, cy, n, color=None):
    """Vong tron danh so."""
    color = color or AC
    return f'<circle cx="{cx}" cy="{cy}" r="13" fill="{color}"/>' + t(cx, cy + 5, str(n), 14, BG, weight=700)


def terminal(x, y, w, h, rows, title="Terminal"):
    s = console(x, y, w, h, title)
    for i, r in enumerate(rows):
        col = "#7fd3c4" if r.startswith(">") else CON_INK
        s += t(x + 16, y + 52 + i * 22, r.replace(">", "&gt;").replace(" ", "&#160;"), 14, col, "start", 500, True)
    return s


def cursor_at(x, y):
    """Vach vang vi tri viet trong console (y = baseline dong chu)."""
    return f'<rect x="{x}" y="{y - 15}" width="3" height="19" fill="#ffd43b"/>'


def con_text(x, y, s, size=15, color=None):
    return t(x, y, s.replace(" ", "&#160;").replace("<", "&lt;"), size, color or CON_INK, "start", 500, True)


def diamond(cx, cy, w, h, text, color=None, fill=None, size=13.5):
    color = color or INK
    fill = fill or BG
    p = f"M{cx} {cy - h / 2}L{cx + w / 2} {cy}L{cx} {cy + h / 2}L{cx - w / 2} {cy}z"
    return f'<path d="{p}" fill="{fill}" stroke="{color}" stroke-width="1.8"/>' + t(cx, cy + 5, text, size, color, weight=700, mono=True)


def pill(cx, cy, w, h, text, color=None, fill=None, size=14, mono=True):
    color = color or INK
    fill = fill or BG
    return rect(cx - w / 2, cy - h / 2, w, h, fill, color, rx=h / 2, sw=1.8) + t(cx, cy + 5, text, size, color, weight=700, mono=mono)


def path(d, color=None, mid=None, w=2, dash=False):
    color = color or MUT
    mk = f' marker-end="url(#{mid})"' if mid else ""
    da = ' stroke-dasharray="5 4"' if dash else ""
    return f'<path d="{d}" stroke="{color}" stroke-width="{w}" fill="none"{mk}{da}/>'
