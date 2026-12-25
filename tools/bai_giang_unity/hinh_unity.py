#!/usr/bin/env python3
"""Hinh dung chung cho bai giang Unity: khoi 3D don gian (chieu truc giao) va khung cua so Unity Editor."""
from math import cos, radians, sin, tan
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


class PCam:
    """May anh phoi canh that (FOV doc nhu Unity). pos: cho dung, nhin: diem nhin toi. Ve khoi hop, bong do va qua cau."""

    def __init__(self, pos, nhin, fov, w, h, x0=0, y0=0):
        self.pos, self.c, self.k = pos, (x0 + w / 2, y0 + h / 2), h / 2 / tan(radians(fov / 2))
        self.f = _dv([b - a for a, b in zip(pos, nhin)])
        self.r = _dv((self.f[2], 0, -self.f[0]))
        self.u = _cheo(self.f, self.r)

    def sau(self, v):
        return sum((a - b) * c for a, b, c in zip(v, self.pos, self.f))

    def p(self, v):
        d, z = [a - b for a, b in zip(v, self.pos)], max(.05, self.sau(v))
        return (round(self.c[0] + sum(a * b for a, b in zip(d, self.r)) * self.k / z, 1), round(self.c[1] - sum(a * b for a, b in zip(d, self.u)) * self.k / z, 1))

    def poly(self, pts, fill, extra=""):
        return f'<path d="M{"L".join(f"{x} {y}" for x, y in map(self.p, pts))}z" fill="{fill}" {extra}/>'

    def dat(self, a, b, z1, z2, fill):
        """Mat dat chu nhat x tu a toi b, z tu z1 toi z2; phan sau lung may anh bi cat."""
        z1 = max(z1, self.pos[2] + .3)
        return self.poly([(a, 0, z1), (b, 0, z1), (b, 0, z2), (a, 0, z2)], fill)

    def hop(self, pos, size, col, den=(-.45, -.8, .4), phang=False):
        """Khoi hop thang truc, pos la tam. den: huong chieu; phang: khong do bong khoi."""
        o, den = "", _dv(den)
        for i in range(3):
            s = 1 if self.pos[i] > pos[i] else -1
            j, k = [a for a in range(3) if a != i]
            pts = []
            for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                v = list(pos)
                v[i] += s * size[i] / 2
                v[j] += a * size[j] / 2
                v[k] += b * size[k] / 2
                pts.append(v)
            if abs(self.pos[i] - pos[i]) > size[i] / 2:
                sang = (.92, .86, .8)[i] if phang else .5 + .55 * max(0, -s * den[i])
                o += self.poly(pts, "rgb(%d %d %d)" % tuple(min(255, round(c * sang)) for c in col))
        return o

    def bong(self, pos, size, den=(-.45, -.8, .4)):
        """Bong cua khoi hop tren mat dat y = 0."""
        q = []
        for a in (-1, 1):
            for b in (-1, 1):
                for c in (-1, 1):
                    x, y, z = pos[0] + a * size[0] / 2, max(0, pos[1] + b * size[1] / 2), pos[2] + c * size[2] / 2
                    q.append((x - den[0] / den[1] * y, z - den[2] / den[1] * y))
        return self.poly([(x, 0, z) for x, z in _bao(q)], "#000")

    def cau(self, pos, r, col, phang=False):
        x, y = self.p(pos)
        R = r * self.k / max(.05, self.sau(pos))
        m = "rgb(%d %d %d)" % tuple(col)
        o = f'<circle cx="{x}" cy="{y}" r="{R:.1f}" fill="{m}"/>'
        return o if phang else o + f'<circle cx="{x + R * .28:.1f}" cy="{y - R * .3:.1f}" r="{R * .55:.1f}" fill="rgb(255 255 255/.18)"/>'


def _dv(v):
    m = sum(a * a for a in v) ** .5
    return tuple(a / m for a in v)


def _cheo(a, b):
    return a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]


def _bao(q):
    """Bao loi cua cac diem 2D."""
    q = sorted(set(q))
    if len(q) < 3:
        return q
    ra = []
    for ds in (q, q[::-1]):
        o = []
        for p in ds:
            while len(o) > 1 and (o[-1][0] - o[-2][0]) * (p[1] - o[-2][1]) - (o[-1][1] - o[-2][1]) * (p[0] - o[-2][0]) <= 0:
                o.pop()
            o.append(p)
        ra += o[:-1]
    return ra
