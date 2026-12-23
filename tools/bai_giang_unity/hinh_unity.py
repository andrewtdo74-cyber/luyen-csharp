#!/usr/bin/env python3
"""Hinh dung chung cho bai giang Unity: khoi 3D don gian (chieu truc giao) va khung cua so Unity Editor."""
from math import cos, radians, sin
from hinh_chung import *

SKY, GROUND = "#a9c7e8", "#7f9a78"
X_COL, Y_COL, Z_COL = "#d64533", "#4f9a2f", "#2f6fd0"  # mau truc giong Unity: X do, Y xanh la, Z xanh duong


class Cam:
    """May anh truc giao. He toa do Unity: X sang phai, Y len tren, Z di vao trong man hinh."""

    def __init__(self, cx, cy, scale=40, yaw=-28, pitch=24):
        self.cx, self.cy, self.k = cx, cy, scale
        a, b = radians(yaw), radians(pitch)
        self.f = (sin(a) * cos(b), -sin(b), cos(a) * cos(b))
        self.r = (cos(a), 0, -sin(a))
        fx, fy, fz = self.f
        rx, ry, rz = self.r
        self.u = (fy * rz - fz * ry, fz * rx - fx * rz, fx * ry - fy * rx)

    def p(self, v):
        d = lambda a: sum(i * j for i, j in zip(a, v))
        return round(self.cx + d(self.r) * self.k, 1), round(self.cy - d(self.u) * self.k, 1)

    def poly(self, pts, fill, stroke="rgb(0 0 0/.25)", sw=1):
        return f'<path d="M{"L".join(f"{x} {y}" for x, y in map(self.p, pts))}z" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>'

    def ground(self, s=3, fill=GROUND, grid=True):
        o = self.poly([(-s, 0, -s), (s, 0, -s), (s, 0, s), (-s, 0, s)], fill)
        if grid:
            for i in range(-s + 1, s):
                for a, b in (((i, 0, -s), (i, 0, s)), ((-s, 0, i), (s, 0, i))):
                    (x1, y1), (x2, y2) = self.p(a), self.p(b)
                    o += f'<path d="M{x1} {y1}L{x2} {y2}" stroke="rgb(255 255 255/.22)"/>'
        return o

    def cube(self, pos=(0, .5, 0), size=(1, 1, 1), ry=0, col=(235, 235, 235)):
        a = radians(ry)

        def w(x, y, z):
            x, y, z = x * size[0] / 2, y * size[1] / 2, z * size[2] / 2
            return pos[0] + x * cos(a) + z * sin(a), pos[1] + y, pos[2] - x * sin(a) + z * cos(a)
        faces = [((0, 1, 0), [(-1, 1, -1), (1, 1, -1), (1, 1, 1), (-1, 1, 1)], 1.0),
                 ((0, 0, -1), [(-1, -1, -1), (1, -1, -1), (1, 1, -1), (-1, 1, -1)], .82),
                 ((0, 0, 1), [(-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1)], .82),
                 ((1, 0, 0), [(1, -1, -1), (1, -1, 1), (1, 1, 1), (1, 1, -1)], .66),
                 ((-1, 0, 0), [(-1, -1, -1), (-1, -1, 1), (-1, 1, 1), (-1, 1, -1)], .66)]
        o = ""
        for n, pts, sh in faces:
            nw = (n[0] * cos(a) + n[2] * sin(a), n[1], -n[0] * sin(a) + n[2] * cos(a))
            if sum(i * j for i, j in zip(nw, self.f)) < -1e-6:
                o += self.poly([w(*q) for q in pts], "rgb(%d %d %d)" % tuple(int(c * sh) for c in col))
        return o

    def shadow(self, x, z, rx=.6, rz=.4):
        px, py = self.p((x, 0, z))
        return f'<ellipse cx="{px}" cy="{py}" rx="{rx * self.k}" ry="{rz * self.k * .6:.1f}" fill="rgb(0 0 0/.22)"/>'

    def ball(self, pos, r=.5, col="#e8803a"):
        x, y = self.p(pos)
        R = r * self.k
        return (f'<circle cx="{x}" cy="{y}" r="{R}" fill="{col}" stroke="rgb(0 0 0/.25)"/>'
                f'<circle cx="{x - R * .3:.1f}" cy="{y - R * .35:.1f}" r="{R * .28:.1f}" fill="rgb(255 255 255/.5)"/>')

    def axis(self, o, to, col, name, mid, size=16):
        (x1, y1), (x2, y2) = self.p(o), self.p(to)
        d = max(1, ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5)
        lx, ly = x2 + (x2 - x1) / d * 15, y2 + (y2 - y1) / d * 15 + 5
        return (f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{col}" stroke-width="3.5" marker-end="url(#{mid}{name})"/>'
                + t(round(lx, 1), round(ly, 1), name, size, col, weight=700))


def heads(mid):
    """Dau mui ten rieng mau cho 3 truc."""
    return "<defs>" + "".join(
        f'<marker id="{mid}{n}" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>'
        for n, c in (("X", X_COL), ("Y", Y_COL), ("Z", Z_COL))) + "</defs>"


def win(x, y, w, h, title, active=False):
    """Mot cua so con trong Unity."""
    return (rect(x, y, w, h, BG, LINE, rx=5, sw=1.2) + f'<path d="M{x} {y + 24}L{x + w} {y + 24}" stroke="{LINE}"/>'
            + f'<rect x="{x}" y="{y}" width="{min(w, len(title) * 7.4 + 22):.0f}" height="24" rx="5" fill="{PLANE}"/>'
            + t(x + 11, y + 17, title, 12, AC if active else INK, "start", 700))


def scene_view(cid, x, y, w, h, body):
    """Khung canh game, cat phan ve tran ra ngoai."""
    return (f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath>'
            f'<g clip-path="url(#{cid})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{SKY}"/>{body}</g>')


def field(x, y, w, label, val, col=INK, hl=False):
    """Mot dong trong Inspector: nhan + o gia tri."""
    lw = w * .48
    return (t(x, y + 14, label, 12, INK, "start", 500)
            + rect(x + lw, y, w - lw, 20, "var(--accent-soft)" if hl else PLANE, AC if hl else LINE, rx=4, sw=1.6 if hl else 1)
            + t(x + lw + 8, y + 14, val, 12, col, "start", 700 if hl else 500, True))


def xyz(x, y, w, label, vals, hl=()):
    """Dong Transform: nhan + 3 o X Y Z."""
    s, lw = t(x, y + 14, label, 12, INK, "start", 500), 62
    cw = (w - lw) / 3
    for i, (n, v, c) in enumerate(zip("XYZ", vals, (X_COL, Y_COL, Z_COL))):
        cx = x + lw + i * cw
        s += t(round(cx + 2, 1), y + 14, n, 11.5, c, "start", 700)
        s += rect(round(cx + 13, 1), y, round(cw - 17, 1), 20, "var(--accent-soft)" if i in hl else PLANE, AC if i in hl else LINE, rx=4, sw=1.6 if i in hl else 1)
        s += t(round(cx + 18, 1), y + 14, v, 11.5, INK, "start", 700 if i in hl else 500, True)
    return s


def tri(x, y, s, col):
    return f'<path d="M{x} {y}L{x} {y + s}L{x + s * .85:.1f} {y + s / 2}z" fill="{col}"/>'
