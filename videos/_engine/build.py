# -*- coding: utf-8 -*-
"""Build a Luyện C# lesson video project (HyperFrames) from a compact spec.

usage: python build.py <spec.py>
The spec module defines SPEC (see README in this folder). Design = videos/bai-1-2-write-writeline.
Every cue is a phrase from the voiceover; its time comes from canh-NN.words.json.
"""
import html, json, os, re, shutil, subprocess, sys, unicodedata, importlib.util

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # .../videos
HOME = os.path.dirname(ROOT)
TEMPLATE = os.path.join(ROOT, "bai-1-3-ky-tu-dac-biet-trong-chuoi")
FFPROBE = os.environ.get("FFPROBE") or os.path.expanduser(r"~\.claude\skills\motion-studio\node_modules\@ffprobe-installer\win32-x64\ffprobe.exe")

# ---------------------------------------------------------------- utils
def esc(s):
    return html.escape(s, quote=False)

def plain(h):
    return html.unescape(re.sub(r"<[^>]+>", "", h))

def nb(h):
    """keep short <code> pieces on one line"""
    return re.sub(r"(<code[^>]*>)([^<]{1,24})(</code>)", lambda m: (m[1] if "style=" in m[1] else m[1][:-1] + ' style="white-space: nowrap">') + m[2].replace(" ", "\u00a0") + m[3], h)

def escin(s):
    """esc + keyboard input marked \x01...\x02 (helpers.IN) shown in green"""
    return esc(s).replace("\x01", '<span class="kin">').replace("\x02", "</span>")

def norm(w):
    w = unicodedata.normalize("NFC", w.lower())
    return re.sub(r"[^\w]", "", w)

class Voice:
    speak = None  # function text -> pronounced text (set per lesson by load_speak)

    def __init__(self, path):
        self.words = json.load(open(path, encoding="utf-8"))
        self.toks = [norm(w["text"]) for w in self.words]
        self.cursor = 0.0

    def at(self, phrase, after=None, required=True):
        """time of the first occurrence of phrase (word sequence) at/after `after`"""
        if isinstance(phrase, (int, float)):
            return float(phrase)
        after = self.cursor if after is None else after
        ws = [norm(x) for x in phrase.split() if norm(x)]
        n = len(ws)
        for i in range(len(self.toks) - n + 1):
            if self.words[i]["start"] + 1e-6 < after:
                continue
            if self.toks[i:i + n] == ws:
                t = round(self.words[i]["start"], 2)
                self.cursor = self.words[i]["start"]
                return t
        spoken = self.speak(phrase) if self.speak else phrase  # cue written as in the script -> as pronounced
        if spoken != phrase:
            return self.at(spoken, after, required)
        if required:
            raise SystemExit("CUE NOT FOUND: %r after %.1f in %s" % (phrase, after, " ".join(self.toks)[:4000]))
        return None

    def end(self):
        return self.words[-1]["end"]

    def gap(self, minlen=2.5):
        """start of the longest silence inside the voice (the [dừng N giây])"""
        best = None
        for a, b in zip(self.words, self.words[1:]):
            g = b["start"] - a["end"]
            if g >= minlen and (best is None or g > best[1]):
                best = (a["end"], g)
        return best

def load_speak(script_dir):
    """the pronunciation table of tao-giong.py + the lesson's own table"""
    sp = importlib.util.spec_from_file_location("tao_giong", os.path.join(HOME, "kich-ban", "tao-giong.py"))
    g = importlib.util.module_from_spec(sp); sp.loader.exec_module(g)
    g.PHAT_AM_THEM = g.doc_phat_am_them(os.path.join(HOME, "kich-ban", script_dir, "kich-ban.md"))
    Voice.speak = staticmethod(lambda t: " ".join(v for k, v in g.chia_manh(t) if k == "noi"))
    return g

def dur(path):
    out = subprocess.check_output([FFPROBE, "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path])
    return float(out.decode().strip())

# ---------------------------------------------------------------- C# highlighter
KW = set("""abstract as async await base bool break byte case catch char class const continue decimal default delegate do double
else enum event false finally float for foreach get if in init int interface internal is let long namespace new null object operator out
override params private protected public readonly record ref return sealed set short static string struct switch this throw true try
typeof uint ulong using var virtual void when where while yield value""".split())
TOK = re.compile(r'(?P<com>//.*$)|(?P<vstr>\$?@"(?:[^"]|"")*"?)|(?P<str>\$?"(?:\\.|[^"\\])*"?)|(?P<chr>\'(?:\\.|[^\'\\])*\'?)'
                 r'|(?P<num>\b\d+(?:\.\d+)?[fFmMdDL]?\b)|(?P<id>[A-Za-z_][A-Za-z_0-9]*)|(?P<ws>\s+)|(?P<op>.)')

def hl_string(s, verbatim):
    if verbatim:
        return '<span class="c-str">%s</span>' % esc(s)
    out, i = [], 0
    for m in re.finditer(r"\\.|\{[^}]*\}" if s.startswith("$") else r"\\.", s):
        if m.start() > i:
            out.append('<span class="c-str">%s</span>' % esc(s[i:m.start()]))
        cls = "c-kw" if m.group().startswith("\\") else "t"
        out.append('<span class="%s">%s</span>' % (cls, esc(m.group())))
        i = m.end()
    if i < len(s):
        out.append('<span class="c-str">%s</span>' % esc(s[i:]))
    return "".join(out)

def hl(line):
    """C# line -> spans (every run of text is inside a span)"""
    if line.startswith("!raw:"):
        return line[5:]
    out = []
    toks = list(TOK.finditer(line))
    for k, m in enumerate(toks):
        g = m.lastgroup
        s = m.group()
        if g == "com":
            out.append('<span class="c-com">%s</span>' % esc(s))
        elif g == "vstr":
            out.append(hl_string(s, True))
        elif g in ("str", "chr"):
            out.append(hl_string(s, False))
        elif g == "num":
            out.append('<span class="c-num">%s</span>' % esc(s))
        elif g == "id":
            nxt = next((t.group() for t in toks[k + 1:] if t.lastgroup != "ws"), "")
            if s in KW:
                out.append('<span class="c-kw">%s</span>' % s)
            elif nxt in ("(", "<") and s[0].isupper() or nxt == "(":
                out.append('<span class="c-fn">%s</span>' % s)
            else:
                out.append('<span class="t">%s</span>' % s)
        else:
            out.append('<span class="t">%s</span>' % esc(s))
    return "".join(out) or '<span class="t"> </span>'

def vis_len(line):
    return len(line[5:]) if line.startswith("!raw:") else len(line)

# ---------------------------------------------------------------- scene builder
class Scene:
    def __init__(self, sid, D, voice):
        self.sid, self.D, self.v = sid, D, voice
        self.css, self.body, self.js = [], [], []

    def fade(self, sel, t, frm="{ y: 20 }", d=0.45):
        self.js.append('fade(%s, %.2f, %s, %s);' % (json.dumps(sel), t, frm, d))

    def at(self, cue, after=None):
        return self.v.at(cue, after)

    def html(self):
        s = self.sid
        return """<!doctype html>
<html lang="vi">
  <head><meta charset="UTF-8" /></head>
  <body>
    <template id="%(s)s-template">
      <style>
        #%(s)s { position: absolute; inset: 0; }
%(css)s
      </style>
      <div id="%(s)s" class="scene" data-composition-id="%(s)s" data-width="1920" data-height="1080">
%(body)s
      </div>
      <script>
        (function () {
          const D = %(D).1f;
          const tl = gsap.timeline({ paused: true });
          const fade = (sel, t, from, d) => tl.fromTo(sel, Object.assign({ opacity: 0 }, from || {}), { opacity: 1, x: 0, y: 0, scale: 1, rotation: 0, rotationX: 0, duration: d || 0.45, ease: "power3.out" }, t);
          const hide = (sel) => tl.fromTo(sel, { opacity: 0 }, { opacity: 0, duration: 0.01 }, 0);
          const out = (sel, t, d) => tl.to(sel, { opacity: 0, duration: d || 0.3 }, t);
          const hl = (sel, t) => tl.fromTo(sel, { "--hl": 0 }, { "--hl": 1, duration: 0.5, ease: "power2.inOut" }, t);
          const ring = "0 0 0 6px #ffe600, 0 0 0 9px #141413";
          const noRing = "0 0 0 0px #ffe600, 0 0 0 0px #141413";
          const lit = (sel, t) => tl.fromTo(sel, { backgroundColor: "rgba(255,230,0,0)" }, { backgroundColor: "rgba(255,230,0,1)", color: "#141413", duration: 0.3 }, t);
          const typeW = (sel, n, cw, t, d) => tl.fromTo(sel, { maxWidth: 0 }, { maxWidth: n * cw + 2, duration: d, ease: "steps(" + Math.max(1, n) + ")" }, t);
          const zoom = (cam, s, ox, oy, t, d) => tl.to(cam, { scale: s, transformOrigin: ox + "px " + oy + "px", duration: d || 0.8, ease: "power3.inOut" }, t);
          const press = (sel, t) => tl.fromTo(sel + " .key", { y: 0 }, { y: 6, duration: 0.08, yoyo: true, repeat: 1, immediateRender: false }, t);
%(js)s
          tl.to("#%(s)s > *", { opacity: 0, duration: %(xd)s, ease: "power2.in" }, D - %(xo)s);
          window.__timelines["%(s)s"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
""" % dict(s=s, css="\n".join("        " + c for c in self.css), body="\n".join("        " + b for b in self.body),
           js="\n".join("          " + j for j in self.js), D=self.D,
           xd="1.2" if self.sid == "s12" else "0.4", xo="1.5" if self.sid == "s12" else "0.45")

# ---- shared pieces --------------------------------------------------------
BASE_CSS = """
#{s}, #{s} * {{ font-variant-ligatures: none !important; }}
#{s} .s-k {{ position: absolute; left: 150px; top: 160px; }}
#{s} .s-h {{ position: absolute; left: 150px; right: 110px; top: 196px; }}
#{s} .s-code {{ white-space: pre; }}
#{s} .s-code .ln {{ height: 1.55em; }}
#{s} .c-num {{ color: #2aacb8; }}
#{s} .s-tw {{ display: inline-block; overflow: hidden; white-space: pre; vertical-align: top; max-width: 3000px; }}
#{s} .s-row {{ display: flex; align-items: center; }}
#{s} .s-note {{ position: absolute; left: 150px; right: 110px; font: 600 34px/1.35 var(--sans); }}
#{s} .s-call {{ position: absolute; max-width: 820px; padding: 18px 24px; background: var(--paper); border: 3px solid var(--ink); border-radius: 16px; box-shadow: 10px 10px 0 var(--ink); font: 600 30px/1.3 var(--sans); color: var(--ink); }}
#{s} .s-keys {{ position: absolute; display: flex; align-items: center; gap: 14px; padding: 16px 22px; background: var(--paper); border: 3px solid var(--ink); border-radius: 16px; box-shadow: 10px 10px 0 var(--ink); white-space: nowrap; }}
#{s} .s-keys .plus {{ font: 700 30px var(--sans); }}
#{s} .s-keys .label {{ color: var(--ink); margin-left: 6px; }}
#{s} .s-out .row {{ height: auto; min-height: 76px; padding: 6px 0; }}
#{s} .s-out .tx {{ white-space: pre; }}
#{s} code, #{s} .m {{ font-family: var(--mono); font-weight: 700; }}
#{s} .kin {{ color: #2e9e4f; font-weight: 700; }}
#{s} .y {{ background: var(--accent); border-radius: 5px; padding: 0 4px; }}
"""

def code_block(sc, lines, idp, fs, width=None, numbered=True, typed=False):
    """dark window with lines; each line text inside span.s-tw (for typing)"""
    rows = []
    for i, ln in enumerate(lines):
        rows.append('<div class="ln" id="%s-l%d"><span class="bar"></span>%s<span class="s-tw" id="%s-t%d">%s</span></div>'
                    % (idp, i, '<span class="no">%d</span>' % (i + 1) if numbered else '<span class="no"></span>', idp, i, hl(ln)))
    return '<div class="code s-code" style="font-size: %dpx">%s</div>' % (fs, "".join(rows))

def fit_font(lines, width, maxfs=44, minfs=22):
    n = max([vis_len(l) for l in lines] + [1])
    fs = int(min(maxfs, (width - 140) / (n * 0.6 + 0.5)))
    return max(minfs, fs)

def console(lines, idp, fs=44, labels=True, title="Kết quả"):
    rows = []
    for i, ln in enumerate(lines):
        dn = '<span class="dn">Dòng %d</span>' % (i + 1) if labels else '<span class="dn" style="width: 40px"></span>'
        rows.append('<div class="row" id="%s-o%d">%s<span class="tx" style="font-size: %dpx"><span>%s</span></span></div>' % (idp, i, dn, fs, escin(ln) if ln else " "))
    bar = '<div class="console-bar"><span class="label">%s</span></div>' % title if title else ""
    return '<div class="console s-out" id="%s">%s<div class="console-rows">%s</div></div>' % (idp, bar, "".join(rows))

def out_font(lines, width, labels=True, maxfs=48):
    n = max([len(l) for l in lines] + [1])
    avail = width - (170 if labels else 80)
    return int(max(22, min(maxfs, avail / (n * 0.6 + 0.3))))

# ---------------------------------------------------------------- scene types
def t_title(sc, p, L):
    s = sc.sid
    sc.css.append("""#s01-left { position: absolute; left: 150px; top: 220px; width: 860px; }
#s01-title { font-size: %dpx; margin-top: 30px; }
#s01-right { position: absolute; left: 1040px; right: 110px; top: 300px; }
.s01-goal { position: relative; display: flex; gap: 28px; align-items: center; padding: 26px 0; }
.s01-goal .rule { position: absolute; left: 0; right: 0; top: 0; height: 3px; background: var(--ink); transform-origin: left center; }
.s01-goal code { font-family: var(--mono); font-size: 0.94em; }
.s01-goal p { font-weight: 600; font-size: 36px; line-height: 1.25; }
#s01-endrule { height: 3px; background: var(--ink); transform-origin: left center; }
#s01-logo { position: absolute; left: 0; right: 0; top: 330px; display: flex; justify-content: center; }
#s01-logo-row { display: flex; align-items: center; gap: 34px; font: 700 120px/1 var(--sans); }
#s01-logo-mark { width: 170px; height: 170px; border-radius: 34px; background: var(--ink); color: var(--paper); display: flex; align-items: center; justify-content: center; font: 700 72px var(--mono); }
#s01-extra { margin-top: 26px; }""" % min(116 if len(L["title"]) <= 26 else 92, int(850 / (0.5 * max(len(w) for w in L["title"].split())))))
    goals = "".join('<div class="s01-goal" id="s01-g%d"><i class="rule"></i><div class="num y" style="padding:0">%d</div><p>%s</p></div>' % (i, i + 1, g[0]) for i, g in enumerate(p["goals"]))
    extra = '<div id="s01-extra" class="chip light"><span>%s</span></div>' % p["extra"][0] if p.get("extra") else ""
    sc.body.append("""<div id="s01-logo"><div id="s01-logo-row"><div id="s01-logo-mark">C#</div><span data-var-text="course_name">Luyện C#</span></div></div>
<div id="s01-left"><div id="s01-kicker" class="kicker" data-var-text="lesson_label">%s</div><div id="s01-title" class="h-display" data-var-text="lesson_title">%s</div></div>
<div id="s01-right"><div class="label" id="s01-lbl" style="font-size: 30px; margin-bottom: 20px">Sau bài này, bạn sẽ</div>%s<div id="s01-endrule"></div>%s</div>""" % (L["label"], L["title"], goals, extra))
    js = sc.js
    js.append('tl.fromTo("#s01-logo-row", { opacity: 0, scale: 0.86 }, { opacity: 1, scale: 1, duration: 0.9, ease: "power3.out" }, 0.15);')
    js.append('tl.fromTo("#s01-logo-mark", { rotation: -12 }, { rotation: 0, duration: 1.1, ease: "back.out(2)" }, 0.15);')
    js.append('tl.to("#s01-logo-row", { x: -695, y: -339, scale: 0.3, duration: 0.7, ease: "power3.inOut" }, 3.9);')
    js.append('tl.to("#s01-logo-row", { opacity: 0, duration: 0.12 }, 4.55);')
    sc.fade("#s01-kicker", 4.8, "{ y: 16 }")
    sc.fade("#s01-title", 5.1, "{ y: 60 }", 0.7)
    times = [max(5.6, sc.at(g[1])) for g in p["goals"]]
    sc.fade("#s01-lbl", times[0] - 0.4, "{}")
    for i, t in enumerate(times):
        js.append('tl.fromTo("#s01-g%d .rule", { scaleX: 0 }, { scaleX: 1, duration: 0.5, ease: "power2.out" }, %.2f);' % (i, t))
        sc.fade("#s01-g%d .num" % i, t + 0.1, "{ scale: 0.4 }")
        sc.fade("#s01-g%d p" % i, t + 0.18, "{ x: 30 }")
    js.append('tl.fromTo("#s01-endrule", { scaleX: 0 }, { scaleX: 1, duration: 0.5 }, %.2f);' % (times[-1] + 0.6))
    if p.get("extra"):
        sc.fade("#s01-extra", sc.at(p["extra"][1]), "{ y: 14 }")

def t_code(sc, p, L):
    """code window (+ optional output console) with steps.
    p: kicker, variants: [[lines]...] (or code: lines), out: [[lines]...] (or output), steps: [{cue, line, out, v, ov, note, call, lit, keys}]
    """
    s = sc.sid
    variants = p.get("variants") or [p["code"]]
    outs = p.get("outs") or ([p["output"]] if p.get("output") else [])
    has_out = any(outs)
    labels = p.get("labels", True)
    side = p.get("layout", "side")  # side | stack
    W = 1660
    if has_out and side == "side":
        cw = int(W * p.get("split", 0.6)); ow = W - cw - 50
        cx, cy, ox, oy = 150, 230, 150 + cw + 50, 230
    else:
        cw, ow = W, W
        cx, cy, ox, oy = 150, 230, 150, None
    allcode = [l for v in variants for l in v]
    fs = fit_font(allcode, cw, p.get("maxfs", 44))
    sc.css.append(BASE_CSS.format(s=s))
    floor_y = 885 if any("note" in st or "call" in st for st in p.get("steps", [])) or p.get("ask") or sc.v.gap() else 960
    if p.get("type") == "guess":  # the question and the countdown sit under the code
        floor_y = 860 if has_out and side == "side" else 845
    top_y = 230 + (70 if p.get("heading") else 0)
    rowsmax = max([len(o) for o in outs] + [0])
    rowh = 76
    if has_out and side == "side" and 64 + rowsmax * 76 > floor_y - top_y:
        rowh = int((floor_y - top_y - 64) / rowsmax)
    elif has_out and side != "side" and rowsmax > 3:
        rowh = 60 if rowsmax <= 5 else 46
    elif has_out and side != "side" and rowsmax > 1 and (p.get("type") == "guess" or max(len(v) for v in variants) > 8):
        rowh = 60
    if rowh != 76:
        sc.css.append("#%s .s-out .row { min-height: %dpx; padding: 0; }" % (s, rowh))
    avail = floor_y - top_y - 114 - ((104 + rowsmax * (84 if rowh == 76 else rowh)) if has_out and side != "side" else 0)
    most = max(len(v) for v in variants)
    lh = 1.55 if fs * 1.55 * most <= avail else 1.4  # long code: tighter lines so the letters stay bigger
    if lh != 1.55:
        sc.css.append("#%s .s-code .ln { height: %sem; line-height: %s; }" % (s, lh, lh))
    want = min(fs, 28)  # smallest size that still reads well on a phone
    fs = min(fs, max(18, int(avail / (most * lh))))
    view = most  # number of lines on screen; a longer listing scrolls to the highlighted line
    if fs < want and p.get("type") != "guess":  # a guess needs the whole listing on screen
        fs = want
        view = min(most, int(avail / (fs * lh)))
    sc.body.append('<div class="kicker s-k" id="%s-k"><span>%s</span></div>' % (s, p.get("kicker", "")))
    if p.get("heading"):
        sc.css.append("#%s-cw, #%s-ow { margin-top: 60px; }" % (s, s))
    if p.get("heading"):
        sc.body.append('<div class="h2 s-h" id="%s-h"><span>%s</span></div>' % (s, p["heading"]))
        cy += 70
        oy = oy + 70 if oy else None
    vh = []
    for k, v in enumerate(variants):
        vh.append('<div class="s-var" id="%s-v%d" style="position: absolute; left: 0; right: 0; top: %dpx">%s</div>' % (s, k, 58 if p.get("tab", True) and view == most else 0, code_block(sc, v, "%s-v%d" % (s, k), fs)))
    code_h = int((58 if p.get("tab", True) else 0) + 56 + view * fs * lh)
    if view < most:
        vh = ['<div style="position: absolute; left: 0; right: 0; top: %dpx; bottom: 0; overflow: hidden" data-layout-allow-overflow>%s</div>' % (58 if p.get("tab", True) else 0, "".join(vh))]
    tops = {}
    tab = '<div class="win-tabs"><div class="win-tab"><span class="ico">C#</span><span>%s</span></div></div>' % p.get("file", "Program.cs") if p.get("tab", True) else ""
    sc.body.append('<div class="win" id="%s-cw" style="position: absolute; left: %dpx; top: %dpx; width: %dpx; height: %dpx">%s%s</div>' % (s, cx, cy, cw, code_h, tab, "".join(vh)))
    outfs = 0
    if has_out:
        alll = [l for o in outs for l in o]
        outfs = p.get("outfs") or out_font(alll, ow, labels)
        outfs = min(outfs, int(rowh / 1.5))
        if oy is None:
            oy = cy + code_h + 40
        oh = []
        for k, o in enumerate(outs):
            oh.append('<div id="%s-ov%d" style="position: absolute; left: 0; right: 0; top: 0">%s</div>' % (s, k, console(o, "%s-ob%d" % (s, k), outfs, labels, p.get("outtitle", "Kết quả"))))
        maxrows = max(len(o) for o in outs)
        oh_h = 64 + maxrows * (max(76, outfs * 1.5 + 12) if rowh == 76 else rowh)
        sc.body.append('<div id="%s-ow" style="position: absolute; left: %dpx; top: %dpx; width: %dpx; height: %dpx">%s</div>' % (s, ox, oy, ow, oh_h, "".join(oh)))
        if p.get("qmark", True):
            sc.body.append('<div id="%s-q" style="position: absolute; left: %dpx; top: %dpx; width: %dpx; height: %dpx; display: flex; align-items: center; justify-content: center; font: 700 %dpx/1 var(--sans); color: var(--plane2)"><span>?</span></div>' % (s, ox + 150, oy + 60, ow - 150, oh_h - 60, min(150, int(oh_h - 80))))
    bottom = max(cy + code_h, (oy + oh_h) if has_out else 0) + 40
    sc.bottom = bottom
    sc.side_out = has_out and side == "side"
    js = sc.js
    sc.fade("#%s-k" % s, 0.1, "{ y: 12 }")
    if p.get("heading"):
        sc.fade("#%s-h" % s, 0.3, "{ y: 16 }")
    sc.fade("#%s-cw" % s, p.get("code_at", 0.3) if not isinstance(p.get("code_at"), str) else sc.at(p["code_at"]), "{ x: -40 }")
    for k in range(1, len(variants)):
        js.append('hide("#%s-v%d");' % (s, k))
    if has_out:
        ow_at = p.get("out_at", 0.5)
        ow_at = sc.at(ow_at) if isinstance(ow_at, str) else ow_at
        sc.fade("#%s-ow" % s, ow_at, "{ x: 40 }")
        for k in range(len(outs)):
            if k > 0:
                js.append('hide("#%s-ov%d");' % (s, k))
            for i in range(len(outs[k])):
                js.append('hide("#%s-ob%d-o%d .tx");' % (s, k, i))
        if not p.get("qmark", True):
            pass
    # typing at start?
    if p.get("type_at") is not None:
        t0 = sc.at(p["type_at"]) if isinstance(p["type_at"], str) else p["type_at"]
        cwid = fs * 0.6
        for i, ln in enumerate(variants[0]):
            n = vis_len(ln)
            js.append('typeW("#%s-v0-t%d", %d, %.2f, %.2f, %.2f);' % (s, i, n, cwid, t0, min(3.0, n * 0.07)))
            t0 += min(3.0, n * 0.07) + 0.2
    cur_v, cur_ov, shown = 0, 0, 0
    note_i = 0
    prev_note = None
    for st in p.get("steps", []):
        t = sc.at(st["cue"]) if "cue" in st else st["t"]
        t += st.get("dt", 0)
        if "v" in st and st["v"] != cur_v:
            out_sel = "#%s-v%d" % (s, cur_v)
            js.append('out("%s", %.2f);' % (out_sel, t - 0.1))
            sc.fade("#%s-v%d" % (s, st["v"]), t + 0.15, "{ y: 14 }")
            cur_v = st["v"]
            if st.get("type"):
                cwid = fs * 0.6; tt = t + 0.2
                for i, ln in enumerate(variants[cur_v]):
                    n = vis_len(ln)
                    js.append('typeW("#%s-v%d-t%d", %d, %.2f, %.2f, %.2f);' % (s, cur_v, i, n, cwid, tt, min(3.0, n * 0.07)))
                    tt += min(3.0, n * 0.07) + 0.15
        if "line" in st:
            ln = st["line"]
            nv = len(variants[cur_v])
            hit = [ln] if isinstance(ln, int) else list(ln or [])
            if nv > view and hit and min(hit) >= 0:
                top = tops.get(cur_v, 0)
                if max(hit) + 2 > top + view:
                    top = min(nv - view, max(hit) + 2 - view)
                if min(hit) - 1 < top:
                    top = max(0, min(hit) - 1)
                if top != tops.get(cur_v, 0):
                    js.append('tl.to("#%s-v%d .s-code", { y: %.1f, duration: 0.5, ease: "power2.inOut" }, %.2f);' % (s, cur_v, -top * fs * lh, max(0.1, t - 0.2)))
                tops[cur_v] = top
            for i in range(nv):
                if ln is None or (isinstance(ln, int) and ln < 0):
                    js.append('tl.to("#%s-v%d-l%d", { opacity: 1, duration: 0.3 }, %.2f); tl.to("#%s-v%d-l%d .bar", { opacity: 0, duration: 0.3 }, %.2f);' % (s, cur_v, i, t, s, cur_v, i, t))
                else:
                    on = i == ln if isinstance(ln, int) else i in ln
                    js.append('tl.to("#%s-v%d-l%d", { opacity: %s, duration: 0.3 }, %.2f); tl.to("#%s-v%d-l%d .bar", { opacity: %s, duration: 0.3 }, %.2f);' % (s, cur_v, i, "1" if on else "0.35", t, s, cur_v, i, "1" if on else "0", t))
        if "ov" in st and st["ov"] != cur_ov:
            js.append('out("#%s-ov%d", %.2f);' % (s, cur_ov, t - 0.1))
            js.append('tl.to("#%s-ov%d", { opacity: 1, duration: 0.01 }, %.2f);' % (s, st["ov"], t))
            cur_ov = st["ov"]; shown = 0
            if not outs[cur_ov]:
                js.append('out("#%s-ow", %.2f);' % (s, t - 0.1))
        if "out" in st:
            n = st["out"] if st["out"] != "all" else len(outs[cur_ov])
            if shown == 0 and n > 0 and p.get("qmark", True):
                js.append('out("#%s-q", %.2f);' % (s, t - 0.1))
            for i in range(shown, n):
                js.append('tl.fromTo("#%s-ob%d-o%d .tx", { opacity: 0, x: -20 }, { opacity: 1, x: 0, duration: 0.35 }, %.2f);' % (s, cur_ov, i, t + (i - shown) * st.get("stagger", 0.35)))
            shown = max(shown, n)
        if st.get("lit"):
            for j, (vk, li, a, b) in enumerate(st["lit"]):
                pass
        if "note" in st or "call" in st:
            if prev_note:
                js.append('out("%s", %.2f);' % (prev_note, t - 0.3))
            if st.get("note") or st.get("call"):
                nid = "%s-n%d" % (s, note_i); note_i += 1
                txt = st.get("note") or st.get("call")
                if "call" in st:
                    sc.body.append('<div class="s-call" id="%s" style="right: 150px; top: %dpx"><span>%s</span></div>' % (nid, min(bottom, 820), txt))
                else:
                    sc.body.append('<div class="s-note" id="%s" style="top: %dpx"><p>%s</p></div>' % (nid, min(bottom, 925), txt))
                sc.fade("#" + nid, t, "{ y: 16 }")
                prev_note = "#" + nid
            else:
                prev_note = None
        if st.get("keys"):
            kid = "%s-kk%d" % (s, note_i); note_i += 1
            keys = st["keys"]
            parts = []
            for kx in keys[0]:
                if parts:
                    parts.append('<span class="plus">+</span>')
                parts.append('<span class="key">%s</span>' % esc(kx))
            sc.body.append('<div class="s-keys" id="%s" style="right: 150px; top: %dpx">%s<span class="label">%s</span></div>' % (kid, min(bottom, 820), "".join(parts), keys[1] if len(keys) > 1 else ""))
            sc.fade("#" + kid, t, "{ y: 16 }")
            js.append('press("#%s", %.2f);' % (kid, t + 0.3))
            js.append('out("#%s", %.2f);' % (kid, t + st.get("hold", 2.5)))
        if st.get("glow"):
            # highlight tokens by text inside current variant line: (line, text)
            for (li, text) in st["glow"]:
                gid = "%s-gl%d" % (s, note_i); note_i += 1
                js.append('(function(){ const L=document.querySelector("#%s-v%d-t%d"); if(!L) return; })();' % (s, cur_v, li))
        if st.get("x"):
            js.append('tl.fromTo("#%s-cw", { x: 0 }, { x: 8, duration: 0.06, yoyo: true, repeat: 5, immediateRender: false }, %.2f);' % (s, t))

def t_cards(sc, p, L):
    s = sc.sid
    n = len(p["cards"])
    sc.css.append(BASE_CSS.format(s=s))
    sc.css.append("""#%(s)s-cards { position: absolute; left: 150px; right: 110px; top: %(top)dpx; bottom: 140px; display: flex; gap: 40px; }
.%(s)s-card { flex: 1; padding: 30px 30px; display: flex; flex-direction: column; gap: 22px; }
.%(s)s-card .top { display: flex; align-items: center; gap: 18px; }
.%(s)s-card h3 { font: 700 %(hs)dpx/1.2 var(--sans); }
.%(s)s-card .ill { min-height: 120px; border-radius: 12px; display: flex; flex-direction: column; justify-content: center; padding: 14px 22px; }
.%(s)s-card .ill.dark { background: var(--ide-bg); color: var(--ide-text); font: 400 %(cs)dpx/1.4 var(--mono); white-space: pre; }
.%(s)s-card .ill.paper { background: var(--console); border: 3px solid var(--ink); font: 700 %(cs)dpx/1.4 var(--mono); white-space: pre; }
.%(s)s-card .body2 { margin-top: auto; }
.%(s)s-card .body2 .kicker { margin-bottom: 10px; }
.%(s)s-card .body2 p { font: 600 %(bs)dpx/1.35 var(--sans); }""" % dict(s=s, top=330 if p.get("heading") else 240, hs=36 if n <= 3 else 30, cs=26 if n <= 3 else 22, bs=30 if n <= 3 else 26))
    sc.body.append('<div class="kicker s-k" id="%s-k"><span>%s</span></div>' % (s, p.get("kicker", "")))
    if p.get("heading"):
        sc.body.append('<div class="h2 s-h" id="%s-h"><span>%s</span></div>' % (s, p["heading"]))
    cards = []
    inner = (1660 - 40 * (n - 1)) / n - 60 - 44 - 8  # room for one code line in a card
    for i, c in enumerate(p["cards"]):
        ill = ""
        longest = max([vis_len(l) for l in c.get("code") or c.get("paper") or [""]] + [1])
        cfs = max(17, min(26 if n <= 3 else 22, int(inner / (longest * 0.602))))
        if c.get("code"):
            ill = '<div class="ill dark" style="font-size: %dpx">%s</div>' % (cfs, "".join("<div>%s</div>" % hl(l) for l in c["code"]))
        elif c.get("paper"):
            ill = '<div class="ill paper" style="font-size: %dpx">%s</div>' % (cfs, "<br>".join('<span>%s</span>' % esc(l) for l in c["paper"]))
        elif c.get("ill"):
            ill = '<div class="ill paper" style="font-family: var(--sans)">%s</div>' % c["ill"]
        body = '<div class="body2" id="%s-b%d"><div class="kicker"><span>%s</span></div><p>%s</p></div>' % (s, i, c.get("bk", "Thực ra" if p.get("flip") else "Kiểm tra"), nb(c["body"])) if c.get("body") else ""
        num = '<span class="num">%d</span>' % (i + 1) if p.get("numbers", True) else ""
        cards.append('<div class="%s-card card" id="%s-c%d"><div class="top">%s<h3>%s</h3></div>%s%s</div>' % (s, s, i, num, c["title"], ill, body))
    sc.body.append('<div id="%s-cards">%s</div>' % (s, "".join(cards)))
    sc.fade("#%s-k" % s, 0.1, "{ y: 12 }")
    if p.get("heading"):
        sc.fade("#%s-h" % s, 0.3, "{ y: 20 }")
    times = []
    for i, c in enumerate(p["cards"]):
        t = sc.at(c["cue"]) if isinstance(c["cue"], str) else c["cue"]
        times.append(t)
        sc.fade("#%s-c%d" % (s, i), t, "{ y: 60, rotationX: -30 }")
        sc.js.append('tl.fromTo("#%s-c%d", { boxShadow: noRing }, { boxShadow: ring, duration: 0.3, immediateRender: %s }, %.2f);' % (s, i, "true" if i == 0 else "false", t + 0.3))
        if i > 0:
            sc.js.append('tl.to("#%s-c%d", { boxShadow: noRing, duration: 0.3 }, %.2f);' % (s, i - 1, t + 0.3))
        if c.get("body"):
            bt = sc.at(c["bcue"]) if c.get("bcue") else t + 1.2
            sc.fade("#%s-b%d" % (s, i), bt, "{ y: 10 }")
    sc.js.append('tl.to("#%s-c%d", { boxShadow: noRing, duration: 0.3 }, %.2f);' % (s, len(p["cards"]) - 1, sc.D - 1.6))

def t_rows(sc, p, L):
    """table-like rows: a (mono-ish cell) | b (text) [| c (small paper)]; one row per cue"""
    s = sc.sid
    n = len(p["rows"])
    ccw = max([380] + [int(len(r["c"]) * 18.1) + 46 for r in p["rows"] if r.get("c")])
    rh = min(110, int((640 if p.get("heading") else 720) / max(n, 1)) - 14)
    sc.css.append(BASE_CSS.format(s=s))
    sc.css.append("""#%(s)s-tbl { position: absolute; left: 150px; right: 110px; top: %(top)dpx; }
.%(s)s-row { display: flex; align-items: center; min-height: %(rh)dpx; margin-bottom: 14px; padding: 8px 30px; background: var(--paper); border: 3px solid var(--ink); border-radius: 14px; gap: 30px; }
.%(s)s-a { flex: none; width: %(aw)dpx; font: 700 %(af)dpx/1.25 var(--%(afam)s); white-space: pre-wrap; }
.%(s)s-b { flex: 1; font: 600 %(bf)dpx/1.3 var(--sans); }
.%(s)s-c { flex: none; width: %(ccw)dpx; min-height: 64px; background: var(--console); border: 2px solid var(--line); border-radius: 10px; display: flex; align-items: center; padding: 6px 18px; font: 700 30px var(--mono); white-space: pre; }
#%(s)s-hd { display: flex; padding: 0 30px 10px; gap: 30px; }
#%(s)s-hd div { font: 700 22px var(--mono); letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted); }""" % dict(
        s=s, ccw=ccw, top=300 if p.get("heading") else 220, rh=rh, aw=p.get("aw", 420), af=p.get("af", 40 if n <= 5 else 32),
        afam="mono" if p.get("mono", True) else "sans", bf=p.get("bf", 36 if n <= 5 else 30)))
    sc.body.append('<div class="kicker s-k" id="%s-k"><span>%s</span></div>' % (s, p.get("kicker", "")))
    if p.get("heading"):
        sc.body.append('<div class="h2 s-h" id="%s-h"><span>%s</span></div>' % (s, p["heading"]))
    rows = []
    if p.get("head"):
        hd = p["head"]
        rows.append('<div id="%s-hd"><div style="width: %dpx">%s</div><div style="flex: 1">%s</div>%s</div>' % (s, p.get("aw", 420), hd[0], hd[1], '<div style="width: %dpx">%s</div>' % (ccw, hd[2]) if len(hd) > 2 else ""))
    for i, r in enumerate(p["rows"]):
        c = '<div class="%s-c" id="%s-c%d"><span>%s</span></div>' % (s, s, i, esc(r["c"])) if r.get("c") is not None else ""
        a = r["a"] if r.get("a_html") else esc(r["a"])
        rows.append('<div class="%s-row" id="%s-r%d"><div class="%s-a"><span class="%s">%s</span></div><div class="%s-b"><span>%s</span></div>%s</div>'
                    % (s, s, i, s, "y" if p.get("ya", True) else "", a, s, r["b"], c))
    sc.body.append('<div id="%s-tbl">%s</div>' % (s, "".join(rows)))
    sc.fade("#%s-k" % s, 0.1, "{ y: 12 }")
    if p.get("heading"):
        sc.fade("#%s-h" % s, 0.3, "{ y: 20 }")
    if p.get("head"):
        sc.fade("#%s-hd" % s, sc.at(p["rows"][0]["cue"]) - 0.4, "{}")
    for i, r in enumerate(p["rows"]):
        t = sc.at(r["cue"]) if isinstance(r["cue"], str) else r["cue"]
        sc.fade("#%s-r%d" % (s, i), t, "{ y: 40 }")
        sc.js.append('tl.fromTo("#%s-r%d", { boxShadow: noRing }, { boxShadow: ring, duration: 0.3, immediateRender: %s }, %.2f);' % (s, i, "true" if i == 0 else "false", t + 0.2))
        if i > 0:
            sc.js.append('tl.to("#%s-r%d", { boxShadow: noRing, duration: 0.3 }, %.2f);' % (s, i - 1, t + 0.2))
        if r.get("c") is not None:
            sc.fade("#%s-c%d" % (s, i), t + 1.2, "{}")
    sc.js.append('tl.to("#%s-r%d", { boxShadow: noRing, duration: 0.3 }, %.2f);' % (s, n - 1, sc.D - 1.6))
    if p.get("note"):
        t = sc.at(p["note"][1])
        sc.body.append('<div class="s-call" id="%s-note" style="right: 110px; top: 160px"><span>%s</span></div>' % (s, p["note"][0]))
        sc.fade("#%s-note" % s, t, "{ y: 16 }")

def t_guess(sc, p, L):
    """code + empty console with '?', countdown in the voice's silence"""
    p = dict(p)
    p.setdefault("qmark", True)
    steps = list(p.get("steps", []))
    p["steps"] = steps
    t_code(sc, p, L)
    s = sc.sid
    g = sc.v.gap(p.get("gap", 2.5))
    if not g:
        tail = sc.D - 1 - sc.v.end()
        if tail < 2.5:
            raise SystemExit("no silence for countdown in " + s)
        g = (sc.v.end(), tail)
    T0, glen = g[0] + 0.2, int(round(g[1] - 0.4))
    glen = max(2, min(glen, 9))
    sc.css.append("""#%(s)s-cd { position: absolute; right: 110px; top: %(top)dpx; display: flex; align-items: center; gap: 26px; }
#%(s)s-num { position: relative; width: 130px; height: 130px; }
#%(s)s-num span { position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; font: 700 80px var(--mono); }
#%(s)s-svg { position: absolute; inset: 0; transform: rotate(-90deg); }""" % dict(s=s, top=min(850, max(800, sc.bottom)) if not sc.side_out else 800))
    nums = "".join('<span id="%s-n%d">%d</span>' % (s, k, k) for k in range(glen, 0, -1))
    sc.body.append('<div id="%s-cd"><div id="%s-num"><svg id="%s-svg" viewBox="0 0 130 130"><circle cx="65" cy="65" r="56" stroke="#d8d8d4" stroke-width="10" fill="none" /><circle id="%s-arc" cx="65" cy="65" r="56" stroke="#141413" stroke-width="10" fill="none" stroke-dasharray="351.9" stroke-dashoffset="0" /></svg>%s</div><div class="label" style="font-size: 30px"><span>giây để đoán</span></div></div>' % (s, s, s, s, nums))
    if p.get("ask"):
        sc.body.append('<div class="s-note" id="%s-ask" style="top: %dpx; right: 640px"><p>%s</p></div>' % (s, min(900, max(800, sc.bottom)), p["ask"][0]))
        sc.fade("#%s-ask" % s, sc.at(p["ask"][1], 0), "{ y: 16 }")
    sc.fade("#%s-cd" % s, T0 - 0.4, "{ y: 20 }")
    sc.js.append('tl.fromTo("#%s-arc", { strokeDashoffset: 0 }, { strokeDashoffset: 351.9, duration: %d, ease: "none" }, %.2f);' % (s, glen, T0))
    for i, k in enumerate(range(glen, 0, -1)):
        sc.js.append('tl.fromTo("#%s-n%d", { opacity: 0 }, { opacity: %s, duration: 0.01 }, %s);' % (s, k, "1" if i == 0 else "0", "0" if i == 0 else "%.2f" % (T0 + i)))
        if i > 0:
            sc.js.append('tl.to("#%s-n%d", { opacity: 1, duration: 0.01 }, %.2f);' % (s, k, T0 + i))
        sc.js.append('tl.to("#%s-n%d", { opacity: 0, duration: 0.01 }, %.2f);' % (s, k, T0 + i + 1))
    if sc.D > T0 + glen + 2:  # explanation continues in the same scene: take the countdown away
        sc.js.append('tl.to("#%s-cd", { opacity: 0, duration: 0.4 }, %.2f);' % (s, T0 + glen + 0.3))
        if p.get("ask"):
            sc.js.append('tl.to("#%s-ask", { opacity: 0, duration: 0.4 }, %.2f);' % (s, T0 + glen + 0.3))
    sc.js.append('tl.to("#%s .c-str", { opacity: 0.55, duration: 0.5, yoyo: true, repeat: %d, ease: "sine.inOut" }, %.2f);' % (s, glen * 2 - 1, T0))

def t_rider(sc, p, L):
    """simulated Rider. p: files, variants [[lines]], run: [lines], steps [{cue, label, v, type, zoom:(line,col,scale)|0, keys, call, run, err:(line,a,b), fix, mouse:'run'|'tree'}]"""
    s = sc.sid
    variants = p["variants"]
    nsteps = len([x for x in p["steps"] if x.get("label")])
    allc = [l for v in variants for l in v]
    maxlen = max(vis_len(l) for l in allc)
    fs = int(max(22, min(34, (1660 - 300 - 140) / (maxlen * 0.6 + 1))))
    nl = max(len(v) for v in variants)
    if nl > 10:
        fs = max(16, min(fs, int(604 / (nl * 1.5))))
    run = p.get("run") or []
    runs = p.get("runs") or [run]  # several Run results; step "run": k shows runs[k]
    run = max(runs, key=len)
    rf = 30 if len(run) <= 5 else 24 if len(run) <= 7 else 20
    rhs = [round(46 + 30 + max(1, len(r)) * rf * 1.4) for r in runs]  # panel height of each result
    rh = max(rhs)
    ratio = 1.65 if nl <= 10 else 1.5
    # shrink the code (down to 25px) so it stays readable above the open Run panel; what is left over scrolls
    cv, fit = p.get("start_v", 0), 99
    for st in p["steps"]:
        cv = st.get("v", cv)
        if st.get("run") is not None and st.get("run") is not False and cv is not None:
            fit = min(fit, (604 - rhs[0 if st["run"] is True else st["run"]]) / (max(1, len(variants[cv])) * 1.5))
    if fit < fs * ratio / 1.5:
        ratio = 1.5
        fs = min(fs, max(min(fs, 25), int(fit)))
    cwid = fs * 0.6
    lh = round(fs * ratio, 1)
    sc.css.append(BASE_CSS.format(s=s))
    sc.css.append("""#%(s)s-step { position: absolute; left: 150px; right: 110px; top: 140px; height: 60px; }
.%(s)s-st { position: absolute; left: 0; top: 0; height: 60px; display: flex; align-items: center; gap: 22px; white-space: nowrap; }
.%(s)s-st .chip { font: 700 26px var(--mono); letter-spacing: 0.06em; background: var(--accent); color: var(--ink); box-shadow: inset 0 0 0 3px var(--ink); }
.%(s)s-st p { font: 700 34px var(--sans); }
#%(s)s-ide { position: absolute; left: 150px; right: 110px; top: 222px; height: 742px; background: var(--ide-bg); border-radius: 14px; overflow: hidden; box-shadow: 0 30px 60px rgba(20, 20, 19, 0.22), 0 0 0 2px var(--ink); font-family: var(--sans); color: var(--ide-text); }
#%(s)s-cam { position: absolute; left: 0; top: 0; width: 1660px; height: 742px; }
#%(s)s-bar { position: absolute; left: 0; right: 0; top: 0; height: 56px; background: var(--ide-chrome); border-bottom: 1px solid var(--ide-border); display: flex; align-items: center; padding: 0 18px; gap: 22px; font-size: 22px; }
#%(s)s-bar .proj { font-weight: 700; display: flex; align-items: center; gap: 10px; }
#%(s)s-bar .proj i { width: 26px; height: 26px; border-radius: 6px; background: #2b5fcc; color: #fff; font: 700 13px/26px var(--mono); text-align: center; font-style: normal; }
#%(s)s-bar .grow { flex: 1; }
#%(s)s-cfg { padding: 6px 14px; border-radius: 6px; background: #393b40; }
#%(s)s-runb { width: 42px; height: 42px; border-radius: 8px; display: flex; align-items: center; justify-content: center; }
#%(s)s-tree { position: absolute; left: 0; top: 56px; bottom: 0; width: 300px; background: var(--ide-chrome); border-right: 1px solid var(--ide-border); padding: 14px 0; font-size: 22px; }
#%(s)s-tree .hd { padding: 4px 20px 16px; font-weight: 700; }
.%(s)s-node { height: 44px; display: flex; align-items: center; gap: 10px; white-space: nowrap; position: relative; isolation: isolate; }
.%(s)s-node .fi { width: 24px; height: 24px; border-radius: 5px; font: 700 11px/24px var(--mono); text-align: center; color: #fff; background: #6745c4; }
.%(s)s-node .sel { position: absolute; inset: 0; background: #2e436e; z-index: -1; opacity: 0; }
#%(s)s-ed { position: absolute; left: 300px; right: 0; top: 56px; bottom: 0; overflow: hidden; }
#%(s)s-tabs { position: relative; z-index: 2; height: 52px; background: var(--ide-chrome); border-bottom: 1px solid var(--ide-border); display: flex; align-items: flex-end; padding-left: 12px; }
#%(s)s-tabs .t { height: 52px; padding: 0 22px; display: flex; align-items: center; gap: 10px; font-size: 22px; background: var(--ide-bg); border-bottom: 3px solid var(--fn); }
#%(s)s-tabs .t i { width: 22px; height: 22px; border-radius: 5px; background: #6745c4; color: #fff; font: 700 10px/22px var(--mono); text-align: center; font-style: normal; }
.%(s)s-code { position: absolute; left: 0; right: 0; top: 52px; padding: 22px 0; font: 400 %(fs)dpx/%(lh)spx var(--mono); }
.%(s)s-code .ln { height: %(lh)spx; display: flex; align-items: center; position: relative; }
.%(s)s-code .ln .no { width: 80px; flex: none; text-align: right; margin-right: 30px; font-size: 22px; color: #8c9098; }
#%(s)s-out { position: absolute; left: 300px; right: 0; bottom: 0; height: %(rh)dpx; background: var(--ide-bg); border-top: 2px solid var(--ide-border); }
#%(s)s-out .hd { height: 46px; background: var(--ide-chrome); display: flex; align-items: center; gap: 14px; padding: 0 18px; font-size: 22px; }
#%(s)s-out .hd b { color: #fff; }
#%(s)s-out pre { position: absolute; left: 0; right: 0; top: 46px; margin: 0; padding: 12px 24px; font: 400 %(rf)dpx/1.4 var(--mono); color: var(--ide-text); }
#%(s)s-sq { position: absolute; height: 8px; transform-origin: left center; }
#%(s)s-box { position: absolute; border: 4px solid var(--accent); border-radius: 8px; }
#%(s)s-mouse { position: absolute; left: 0; top: 0; width: 0; height: 0; }
#%(s)s-mouse svg { position: absolute; left: -3px; top: -2px; width: 36px; height: 46px; filter: drop-shadow(0 3px 4px rgba(0, 0, 0, 0.5)); }
#%(s)s-rip { position: absolute; left: -34px; top: -34px; width: 68px; height: 68px; border-radius: 50%%; border: 5px solid var(--accent); }
#%(s)s-prev { position: absolute; right: 110px; top: 150px; }""" % dict(s=s, fs=fs, lh=lh, rh=rh, rf=rf))
    labels = []
    k = 0
    for st in p["steps"]:
        if st.get("label"):
            k += 1
            labels.append('<div class="%s-st" id="%s-s%d"><span class="chip">Bước %d/%d</span><p>%s</p></div>' % (s, s, k, k, nsteps, st["label"]))
    sc.body.append('<div id="%s-step">%s</div>' % (s, "".join(labels)))
    files = p.get("files", ["Program.cs"])
    nodes = '<div class="%s-node" style="padding-left: 20px"><span>▾ %s</span></div>' % (s, p.get("project", "HelloWorld"))
    for i, f in enumerate(files):
        nodes += '<div class="%s-node" id="%s-f%d" style="padding-left: 48px"><span class="sel"></span><span class="fi">C#</span><span>%s</span></div>' % (s, s, i, f)
    codes = []
    for vk, v in enumerate(variants):
        rows = "".join('<div class="ln"><span class="no">%d</span><span class="s-tw" id="%s-v%d-t%d">%s</span></div>' % (i + 1, s, vk, i, hl(l)) for i, l in enumerate(v))
        codes.append('<div class="%s-code" id="%s-v%d">%s</div>' % (s, s, vk, rows))
    sq = '<svg id="%s-sq" viewBox="0 0 200 8" preserveAspectRatio="none"><path d="M0 4 %s" stroke="#f75464" stroke-width="2.5" fill="none" /></svg>' % (s, " ".join("Q%d %d %d 4" % (x * 10 + 5, 0 if x % 2 == 0 else 8, x * 10 + 10) for x in range(20)))
    sc.body.append("""<div id="%(s)s-ide"><div id="%(s)s-cam">
<div id="%(s)s-bar"><span class="proj"><i>HW</i><span>%(proj)s</span></span><span class="grow"></span><span id="%(s)s-cfg">%(proj)s</span><span id="%(s)s-runb"><svg viewBox="0 0 26 26" width="26" height="26"><path d="M6 3 L23 13 L6 23 Z" fill="#5fb865" /></svg></span></div>
<div id="%(s)s-tree"><div class="hd"><span>Explorer</span></div>%(nodes)s</div>
<div id="%(s)s-ed"><div id="%(s)s-tabs"><div class="t"><i>C#</i><span>%(file)s</span></div></div>%(codes)s%(sq)s<div id="%(s)s-box"></div></div>
<div id="%(s)s-out"><div class="hd"><b>Run</b><span>%(proj)s</span></div>%(run)s</div>
<div id="%(s)s-mouse"><svg viewBox="0 0 36 46"><path d="M3 2 L3 36 L12 28 L18 42 L24 39 L18 26 L30 26 Z" fill="#fff" stroke="#141413" stroke-width="2.5" stroke-linejoin="round" /></svg><div id="%(s)s-rip"></div></div>
</div></div>""" % dict(s=s, proj=p.get("project", "HelloWorld"), nodes=nodes, codes="".join(codes), sq=sq, file=p.get("file", "Program.cs"), run="".join('<pre id="%s-res%s">%s</pre>' % (s, "" if j == 0 else j, escin("\n".join(r))) for j, r in enumerate(runs))))
    ide_i = len(sc.body) - 1
    if p.get("preview"):
        sc.body.append('<div class="chip light" id="%s-prev"><span>%s</span></div>' % (s, p["preview"]))
    js = sc.js
    sc.fade("#%s-ide" % s, 0.2, "{ y: 40 }")
    if p.get("preview"):
        sc.fade("#%s-prev" % s, 0.6, "{}")
    js.append('hide(["#%s-step .%s-st", "#%s-box", "#%s-mouse", "#%s-rip"]);' % (s, s, s, s, s))
    js.append('tl.fromTo("#%s-out", { y: %d }, { y: %d, duration: 0.01 }, 0);' % (s, rh + 20, rh + 20))
    js.append('tl.fromTo("#%s-sq", { scaleX: 0 }, { scaleX: 0, duration: 0.01 }, 0);' % s)
    for j in range(1, len(runs)):
        js.append('hide("#%s-res%d");' % (s, j))
    for vk in range(len(variants)):
        if vk != p.get("start_v", 0):
            js.append('hide("#%s-v%d");' % (s, vk))
    if p.get("start_v") is None and p.get("start_empty"):
        js.append('hide("#%s-v0");' % s)
    cur_v = p.get("start_v", 0)
    edx, edy = 300 + 110, 56 + 52 + 22  # code origin in cam coordinates
    k = 0
    zoomed = False
    callid = 0
    run_open = False
    scroll = 0  # how far the code is scrolled up while the Run panel is open
    def pos(line, col):
        return edx + col * cwid, edy + line * lh + lh / 2 - scroll
    mouse_at = None
    times = []
    for st in p["steps"]:
        times.append((sc.at(st["cue"]) if isinstance(st.get("cue"), str) else st.get("t", 0)) + st.get("dt", 0))
    for si, st in enumerate(p["steps"]):
        t = times[si]
        if st.get("label"):
            k += 1
            if k > 1:
                js.append('out("#%s-s%d", %.2f, 0.25);' % (s, k - 1, t - 0.25))
            sc.fade("#%s-s%d" % (s, k), t, "{ y: 16 }")
        if st.get("select_file") is not None:
            js.append('tl.to("#%s-f%d .sel", { opacity: 1, duration: 0.2 }, %.2f);' % (s, st["select_file"], t))
        was = scroll
        if st.get("closerun") and run_open:
            scroll = 0
        if st.get("run") is not None and st.get("run") is not False:
            scroll = max(0, round(len(variants[st.get("v", cur_v)]) * lh - (604 - rhs[0 if st["run"] is True else st["run"]])))
        if scroll != was:
            js.append('tl.to(".%s-code", { y: %d, duration: 0.4, ease: "power2.inOut" }, %.2f);' % (s, -scroll, t + (0.3 if scroll else 0)))
        if "v" in st and st["v"] != cur_v:
            if cur_v is not None:
                js.append('out("#%s-v%d", %.2f, 0.15);' % (s, cur_v, t))
            cur_v = st["v"]
            if st.get("type"):
                js.append('tl.to("#%s-v%d", { opacity: 1, duration: 0.01 }, %.2f);' % (s, cur_v, t))
                prev = variants[st.get("from_v", -1)] if st.get("from_v") is not None else []
                tt = t + 0.2
                span = st.get("span", None)
                total = sum(vis_len(l) for i, l in enumerate(variants[cur_v]) if not (i < len(prev) and prev[i] == l)) or 1
                changed = sum(1 for i, l in enumerate(variants[cur_v]) if not (i < len(prev) and prev[i] == l))
                # typing must be finished before the next thing that shows its result
                nxt = [times[j] for j in range(si + 1, len(times)) if any(p["steps"][j].get(x) is not None for x in ("run", "err", "box", "v", "dot", "call"))]
                if nxt:
                    room = nxt[0] - tt - 0.1 * changed - 0.4
                    if span is None:
                        span = sum(min(3.5, vis_len(l) * 0.08) for i, l in enumerate(variants[cur_v]) if not (i < len(prev) and prev[i] == l))
                    span = min(span, max(0.8, room))
                for i, l in enumerate(variants[cur_v]):
                    if i < len(prev) and prev[i] == l:
                        continue
                    n = vis_len(l)
                    d = (span * n / total) if span else min(3.5, n * 0.08)
                    js.append('typeW("#%s-v%d-t%d", %d, %.2f, %.2f, %.2f);' % (s, cur_v, i, n, cwid, tt, d))
                    tt += d + 0.1
            else:
                js.append('tl.to("#%s-v%d", { opacity: 1, duration: 0.2 }, %.2f);' % (s, cur_v, t + 0.05))
        if st.get("mouse"):
            m = st["mouse"]
            if m == "run":
                mx, my = 1660 - 18 - 21, 28
            elif m == "tree":
                mx, my = 150, 56 + 14 + 44 + 44 * (st.get("file", 0) + 1) - 22 + 26
            else:
                mx, my = pos(*m)
            if mouse_at is None:
                js.append('tl.fromTo("#%s-mouse", { opacity: 0, x: %d, y: %d }, { opacity: 1, duration: 0.3 }, %.2f);' % (s, mx - 120, my + 120, t - 0.9))
            js.append('tl.to("#%s-mouse", { x: %d, y: %d, duration: 0.8, ease: "power2.inOut" }, %.2f);' % (s, mx, my, t - 0.8))
            js.append('tl.fromTo("#%s-rip", { opacity: 1, scale: 0.3 }, { opacity: 0, scale: 1.4, duration: 0.5, immediateRender: false }, %.2f);' % (s, t))
            mouse_at = (mx, my)
        if "zoom" in st:
            z = st["zoom"]
            if z:
                if z[0] == "run":
                    zx, zy, sc_ = 1000, 742, z[1] if len(z) > 1 else 1.4
                elif z[0] == "runbtn":
                    zx, zy, sc_ = 1640, 28, z[1] if len(z) > 1 else 1.8
                elif z[0] == "tree":
                    zx, zy, sc_ = 0, 60, z[1] if len(z) > 1 else 1.6
                else:
                    zx, zy = pos(z[0], z[1]); sc_ = z[2] if len(z) > 2 else 1.7
                    # keep the longest line inside the frame while zoomed
                    right = edx + max(vis_len(l) for l in variants[st.get("v", cur_v)]) * cwid + 30
                    sc_ = min(sc_, 1640 / (right - edx + 60))
                    if sc_ < 1.08:
                        sc_ = 1.0
                    elif zx + (right - zx) * sc_ > 1650:
                        zx = min(1660, (right * sc_ - 1650) / (sc_ - 1))
                js.append('zoom("#%s-cam", %.2f, %d, %d, %.2f);' % (s, sc_, zx, zy, t))
                zoomed = (zx, zy)
            else:
                js.append('zoom("#%s-cam", 1, %d, %d, %.2f);' % ((s,) + (zoomed or (800, 300)) + (t,)))
                zoomed = False
        if st.get("box"):
            li, a, b = st["box"]
            x, y = pos(li, a)
            js.append('tl.set("#%s-box", { left: %d, top: %d, width: %d, height: %d }, %.2f);' % (s, x - 8 - 300, y - lh / 2 - 56 + 2, (b - a) * cwid + 16, lh - 4, t))
            js.append('tl.to("#%s-box", { opacity: 1, duration: 0.3 }, %.2f);' % (s, t + 0.05))
            js.append('tl.to("#%s-box", { opacity: 0, duration: 0.3 }, %.2f);' % (s, t + st.get("hold", 4)))
        if st.get("err"):
            li, a, b = st["err"]
            x, y = pos(li, a)
            js.append('tl.set("#%s-sq", { left: %d, top: %d, width: %d }, %.2f);' % (s, x - 300, y + fs * 0.55 - 56, max(1, b - a) * cwid, t))
            js.append('tl.to("#%s-sq", { scaleX: 1, duration: 0.3 }, %.2f);' % (s, t))
        if st.get("fix"):
            js.append('tl.to("#%s-sq", { scaleX: 0, duration: 0.2 }, %.2f);' % (s, t))
        if st.get("dot") is not None:  # breakpoint: red dot in the left margin of a line, for `hold` s
            did = "%s-dot%d" % (s, callid); callid += 1
            x, y = pos(st["dot"], 0)
            codes_dot = '<i id="%s" style="position:absolute;left:%dpx;top:%dpx;width:26px;height:26px;border-radius:50%%;background:#e5484d;z-index:3"></i>' % (did, 300 + 8, y - 13)
            sc.body[ide_i] = sc.body[ide_i].replace('<div id="%s-out">' % s, codes_dot + '<div id="%s-out">' % s, 1)
            sc.fade("#" + did, t, "{ scale: 0.2 }", 0.25)
            sc.v.cursor = t
            js.append('out("#%s", %.2f);' % (did, sc.at(st["dot_off"], t) if st.get("dot_off") else t + st.get("hold", 8)))
            sc.v.cursor = min(sc.v.cursor, t)
        if st.get("run") is not None and st.get("run") is not False:
            rk = 0 if st["run"] is True else st["run"]
            js.append('tl.to("#%s-out", { y: %d, duration: 0.5, ease: "power3.out" }, %.2f);' % (s, rh - rhs[rk], t + 0.3))
            for j in range(len(runs)):
                if j != rk:
                    js.append('tl.to("#%s-res%s", { opacity: 0, duration: 0.01 }, %.2f);' % (s, "" if j == 0 else j, t + 0.3))
            js.append('tl.fromTo("#%s-res%s", { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, %.2f);' % (s, "" if rk == 0 else rk, t + 0.6))
            run_open = True
        if st.get("closerun") and run_open:
            js.append('tl.to("#%s-out", { y: %d, duration: 0.4, ease: "power2.in" }, %.2f);' % (s, rh + 20, t))
            run_open = False
        if st.get("keys"):
            kid = "%s-kk%d" % (s, callid); callid += 1
            parts = []
            for kx in st["keys"][0]:
                if parts:
                    parts.append('<span class="plus">+</span>')
                parts.append('<span class="key">%s</span>' % esc(kx))
            sc.body.append('<div class="s-keys" id="%s" style="right: 150px; top: 800px">%s<span class="label">%s</span></div>' % (kid, "".join(parts), st["keys"][1] if len(st["keys"]) > 1 else ""))
            sc.fade("#" + kid, t, "{ y: 16 }", 0.3)
            js.append('press("#%s", %.2f);' % (kid, t + 0.25))
            js.append('out("#%s", %.2f);' % (kid, t + st.get("khold", 1.8)))
        if st.get("call"):
            cid = "%s-cc%d" % (s, callid); callid += 1
            sc.body.append('<div class="s-call" id="%s" style="right: 150px; top: 800px"><span>%s</span></div>' % (cid, st["call"]))
            sc.fade("#" + cid, t + st.get("cdt", 0.4), "{ y: 16 }")
            js.append('out("#%s", %.2f);' % (cid, t + st.get("chold", 5)))

def t_slides(sc, p, L):
    """generic: optional step chips; each step shows an html panel (crossfade). p: kicker, heading, steps [{cue, label?, html}]"""
    s = sc.sid
    sc.css.append(BASE_CSS.format(s=s))
    sc.css.append("""#%(s)s-panel { position: absolute; left: 150px; right: 110px; top: %(top)dpx; bottom: 130px; }
.%(s)s-p { position: absolute; inset: 0; }
.%(s)s-st { position: absolute; left: 150px; top: %(sttop)dpx; height: 60px; display: flex; align-items: center; gap: 22px; white-space: nowrap; }
.%(s)s-st .chip { font: 700 26px var(--mono); letter-spacing: 0.06em; background: var(--accent); color: var(--ink); box-shadow: inset 0 0 0 3px var(--ink); }
.%(s)s-st p { font: 700 34px var(--sans); }
#%(s)s .card { padding: 26px 30px; }
#%(s)s .big { font: 700 52px/1.2 var(--sans); }
#%(s)s .mid { font: 600 36px/1.35 var(--sans); }
#%(s)s .sm { font: 500 28px/1.35 var(--sans); color: var(--muted); }
#%(s)s .flex { display: flex; gap: 40px; align-items: center; }
#%(s)s .col { display: flex; flex-direction: column; gap: 20px; }
#%(s)s .mock { background: #f3f3f3; border: 3px solid var(--ink); border-radius: 14px; overflow: hidden; }
#%(s)s .mock .tb { height: 46px; background: #e1e1e1; border-bottom: 2px solid var(--ink); display: flex; align-items: center; gap: 10px; padding: 0 16px; font: 600 22px var(--sans); }
#%(s)s .mock .tb i { width: 14px; height: 14px; border-radius: 50%%; background: #c9c9c4; display: inline-block; }
#%(s)s .mock .bd { padding: 26px 30px; font: 500 28px/1.4 var(--sans); }
#%(s)s .btn { display: inline-flex; align-items: center; padding: 12px 26px; border-radius: 10px; background: #2f6fde; color: #fff; font: 700 26px var(--sans); }
#%(s)s .btn.y { background: var(--accent); color: var(--ink); box-shadow: inset 0 0 0 3px var(--ink); }
#%(s)s .term { background: #0c0c0c; color: #e6e6e6; border-radius: 14px; padding: 22px 28px; font: 400 30px/1.5 var(--mono); white-space: pre; box-shadow: 0 0 0 2px var(--ink); }
#%(s)s .arrow { font: 700 60px var(--sans); }""" % dict(s=s, sttop=210 if p.get("kicker") else 140, top=(300 if any(x.get("label") for x in p["steps"]) else 230) if not p.get("heading") else 300))
    if p.get("kicker"):
        sc.body.append('<div class="kicker s-k" id="%s-k"><span>%s</span></div>' % (s, p["kicker"]))
    if p.get("heading"):
        sc.body.append('<div class="h2 s-h" id="%s-h"><span>%s</span></div>' % (s, p["heading"]))
    steps = p["steps"]
    nlab = len([x for x in steps if x.get("label")])
    panels, k = [], 0
    for i, st in enumerate(steps):
        if st.get("label"):
            k += 1
            sc.body.append('<div class="%s-st" id="%s-s%d"><span class="chip">%s</span><p>%s</p></div>' % (s, s, i, st.get("chip", "Bước %d/%d" % (k, nlab)), st["label"]))
        panels.append('<div class="%s-p" id="%s-p%d">%s</div>' % (s, s, i, st.get("html", "")))
    sc.body.append('<div id="%s-panel">%s</div>' % (s, "".join(panels)))
    if p.get("kicker"):
        sc.fade("#%s-k" % s, 0.1, "{ y: 12 }")
    if p.get("heading"):
        sc.fade("#%s-h" % s, 0.3, "{ y: 20 }")
    prev_p, prev_s = None, None
    for i, st in enumerate(steps):
        t = sc.at(st["cue"]) if isinstance(st.get("cue"), str) else st.get("t", 0.4)
        keep = st.get("keep")  # keep previous panel visible (build-up)
        if prev_p and not keep:
            sc.js.append('out("%s", %.2f, 0.3);' % (prev_p, t - 0.3))
        if st.get("label") and prev_s:
            sc.js.append('out("%s", %.2f, 0.25);' % (prev_s, t - 0.25))
        if st.get("label"):
            sc.fade("#%s-s%d" % (s, i), t, "{ y: 16 }")
            prev_s = "#%s-s%d" % (s, i)
        sc.fade("#%s-p%d" % (s, i), t + 0.05, st.get("from", "{ y: 30 }"), 0.5)
        prev_p = "#%s-p%d" % (s, i)
        for j, (sel, cue) in enumerate(st.get("reveal", [])):
            tt = sc.at(cue) if isinstance(cue, str) else t + cue
            sc.fade("#%s-p%d %s" % (s, i, sel), tt, "{ y: 14 }")
        for (sel, cue) in st.get("hls", []):
            tt = sc.at(cue) if isinstance(cue, str) else t + cue
            sc.js.append('hl("#%s-p%d %s", %.2f);' % (s, i, sel, tt))

def t_exercise(sc, p, L):
    s = sc.sid
    sc.css.append(BASE_CSS.format(s=s))
    ex = p.get("expect")
    kind = p.get("kind", "console")
    sc.css.append("""#%(s)s-left { position: absolute; left: 150px; top: 170px; width: %(lw)dpx; }
.%(s)s-req { position: relative; display: flex; gap: 26px; align-items: center; padding: 24px 0; }
.h1 + .%(s)s-req { margin-top: 26px; }
.%(s)s-req .rule { position: absolute; left: 0; right: 0; top: 0; height: 3px; background: var(--ink); transform-origin: left center; }
.%(s)s-req p { font: 600 %(rf)dpx/1.35 var(--sans); }
#%(s)s-end { height: 3px; background: var(--ink); transform-origin: left center; }
#%(s)s-right { position: absolute; left: %(rx)dpx; right: 110px; top: 230px; }
#%(s)s-band { position: absolute; left: 150px; right: 110px; top: 830px; display: flex; align-items: center; gap: 40px; }
#%(s)s-sol { font: 600 30px/1.3 var(--sans); color: var(--muted); }
#%(s)s-sol b { color: var(--ink); }""" % dict(s=s, lw=880 if ex else 1500, rx=1110, rf=p.get("rf", 34)))
    reqs = "".join('<div class="%s-req" id="%s-r%d"><i class="rule"></i><span class="num y" style="padding: 0">%d</span><p>%s</p></div>' % (s, s, i, i + 1, nb(r[0])) for i, r in enumerate(p["reqs"]))
    sc.body.append('<div id="%s-left"><div class="kicker" id="%s-k"><span>%s</span></div><div class="h1" id="%s-h" data-var-text="exercise" style="margin-top: 14px; font-size: %dpx">%s</div>%s<div id="%s-end"></div></div>' % (s, s, p.get("kicker", "Bài tập"), s, 64 if len(L["exercise"]) < 30 else 52, L["exercise"], reqs, s))
    if ex:
        if kind == "console":
            fsz = out_font(ex, 700, False, 60)
            if len(ex) > 7:
                rowh = int(560 / len(ex)); fsz = min(fsz, int(rowh / 1.45))
                sc.css.append("#%s .s-out .row { min-height: %dpx; padding: 0; }" % (s, rowh))
            inner = console(ex, "%s-x" % s, fsz, False, None)
        else:
            fsz = min(fit_font(ex, 700, 34, 17), max(17, int(500 / (len(ex) * 1.55))))
            inner = '<div class="win" id="%s-x">%s</div>' % (s, code_block(sc, ex, "%s-xc" % s, fsz))
        sc.body.append('<div id="%s-right"><div class="label" id="%s-lbl" style="margin-bottom: 18px"><span>%s</span></div>%s</div>' % (s, s, p.get("expect_label", "Kết quả cần đạt" if kind == "console" else "Chương trình"), inner))
    sc.body.append('<div id="%s-band"><div class="h2" id="%s-stop" style="flex: none"><span class="hl" id="%s-shl">%s</span></div><p id="%s-sol"><span>%s</span></p></div>' % (s, s, s, p.get("stop_text", "Tạm dừng và tự làm"), s, p.get("sol_text") or "Lời giải: nút <b>Bài giải</b> của %s trên dashboard" % p["sol"]))
    sc.fade("#%s-k" % s, 0.1, "{ y: 12 }")
    sc.fade("#%s-h" % s, 0.5, "{ y: 30 }")
    for i, r in enumerate(p["reqs"]):
        t = sc.at(r[1])
        sc.js.append('tl.fromTo("#%s-r%d .rule", { scaleX: 0 }, { scaleX: 1, duration: 0.5 }, %.2f);' % (s, i, t))
        sc.fade("#%s-r%d .num" % (s, i), t + 0.1, "{ scale: 0.4 }")
        sc.fade("#%s-r%d p" % (s, i), t + 0.18, "{ x: 30 }")
    sc.js.append('tl.fromTo("#%s-end", { scaleX: 0 }, { scaleX: 1, duration: 0.5 }, %.2f);' % (s, t + 0.8))
    if ex:
        t = sc.at(p["expect_cue"], 0) if p.get("expect_cue") else 2.0
        sc.fade("#%s-right" % s, t, "{ x: 30 }")
    t = sc.at(p.get("stop_cue", "tạm dừng"), 0)
    sc.fade("#%s-stop" % s, t, "{ y: 20 }")
    sc.js.append('hl("#%s-shl", %.2f);' % (s, t + 0.5))
    sc.fade("#%s-sol" % s, sc.at(p.get("sol_cue", "bài giải"), t), "{ x: 20 }")

def t_summary(sc, p, L):
    s = sc.sid
    n = len(p["rows"])
    cw, af, bf = 1240 if p.get("badge") else 1660, 44 if n <= 4 else 36, 36 if n <= 4 else 32
    la, lb = max(len(r[0] or "") for r in p["rows"]), max(len(plain(r[1])) for r in p["rows"])
    room = cw - 80 - 32 - min(lb * bf * 0.54, cw * 0.48)  # the key column never wraps
    while af > 28 and la * af * 0.602 + 14 > room:
        af -= 1
    aw = max(min(p.get("aw", 300), int(room)), int(la * af * 0.602 + 16))
    sc.css.append(BASE_CSS.format(s=s))
    sc.css.append("""#%(s)s-card { position: absolute; left: 150px; width: %(cw)dpx; top: 230px; padding: 10px 40px; box-shadow: 14px 14px 0 var(--ink); }
.%(s)s-row { display: flex; align-items: center; gap: 32px; padding: %(pad)dpx 0; }
.%(s)s-row + .%(s)s-row { border-top: 3px solid var(--plane2); }
.%(s)s-a { flex: none; width: %(aw)dpx; font: 700 %(af)dpx/1.2 var(--mono); }
.%(s)s-a span { display: inline-block; border-radius: 6px; padding: 0 6px; }
.%(s)s-row p { font: 600 %(bf)dpx/1.25 var(--sans); }
#%(s)s-badge { position: absolute; left: 1470px; top: 260px; width: 290px; height: 290px; border-radius: 50%%; background: var(--accent); box-shadow: inset 0 0 0 6px var(--ink), 10px 10px 0 var(--ink); display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; }
#%(s)s-badge b { font: 700 56px/1.05 var(--sans); }
#%(s)s-badge span { font: 700 22px var(--mono); letter-spacing: 0.08em; text-transform: uppercase; margin-top: 12px; }
#%(s)s-hw { position: absolute; left: 150px; right: 110px; top: %(hwt)dpx; display: flex; flex-direction: column; gap: 12px; }
.%(s)s-line { display: flex; align-items: baseline; gap: 20px; }
.%(s)s-line .kicker { flex: none; width: 210px; }
.%(s)s-line p { font: 600 30px var(--sans); }
.%(s)s-line.note p { font: 500 26px var(--sans); color: var(--muted); }""" % dict(
        s=s, cw=cw, pad=16 if n <= 4 else 10, aw=aw, af=af, bf=bf,
        hwt=1006 - 46 * len(p.get("hw", [])) - 30))
    rows = "".join('<div class="%s-row" id="%s-r%d"><div class="%s-a"><span>%s</span></div><p>%s</p></div>' % (s, s, i, s, esc(r[0]) if r[0] else "•", nb(r[1])) for i, r in enumerate(p["rows"]))
    sc.body.append('<div class="kicker s-k" id="%s-k"><span>%s</span></div>' % (s, p.get("kicker", "Tóm lại")))
    sc.body.append('<div id="%s-card" class="card">%s</div>' % (s, rows))
    if p.get("badge"):
        sc.body.append('<div id="%s-badge"><b>%s</b><span>%s</span></div>' % (s, p["badge"][0], p["badge"][1]))
    hw = []
    for i, h in enumerate(p.get("hw", [])):
        var = ' data-var-text="%s"' % h[3] if len(h) > 3 and h[3] else ""
        hw.append('<div class="%s-line%s" id="%s-l%d"><span class="kicker">%s</span><p%s>%s</p></div>' % (s, " note" if h[0] == "Lưu ý" else "", s, i, h[0], var, h[1]))
    sc.body.append('<div id="%s-hw">%s</div>' % (s, "".join(hw)))
    sc.fade("#%s-k" % s, 0.1, "{ y: 12 }")
    sc.fade("#%s-card" % s, 0.3, "{ y: 30 }")
    for i, r in enumerate(p["rows"]):
        t = sc.at(r[2])
        sc.fade("#%s-r%d" % (s, i), t, "{ x: -30 }")
        sc.js.append('lit("#%s-r%d .%s-a span", %.2f);' % (s, i, s, t + 0.3))
    if p.get("badge"):
        t = sc.at(p["badge"][2], 0)
        sc.fade("#%s-badge" % s, t, "{ scale: 0.3, rotation: -25 }")
        sc.js.append('tl.to("#%s-badge", { rotation: -8, duration: 0.4, ease: "back.out(3)" }, %.2f);' % (s, t + 0.5))
    for i, h in enumerate(p.get("hw", [])):
        sc.fade("#%s-l%d" % (s, i), sc.at(h[2], 0), "{ y: 14 }")

TYPES = dict(title=t_title, code=t_code, guess=t_guess, cards=t_cards, rows=t_rows, rider=t_rider, slides=t_slides, exercise=t_exercise, summary=t_summary)

# ---------------------------------------------------------------- project
def build(spec_path):
    spec_mod = importlib.util.spec_from_file_location("spec", spec_path)
    m = importlib.util.module_from_spec(spec_mod); spec_mod.loader.exec_module(m)
    S = m.SPEC
    L = S["lesson"]
    name = S["dir"]
    load_speak(S["script_dir"])
    proj = os.path.join(ROOT, name)
    vdir = os.path.join(HOME, "kich-ban", S["script_dir"], "voice")
    os.makedirs(os.path.join(proj, "assets", "voice"), exist_ok=True)
    os.makedirs(os.path.join(proj, "compositions"), exist_ok=True)
    os.makedirs(os.path.join(proj, "renders"), exist_ok=True)
    for f in ("frame.md", "AGENTS.md", "CLAUDE.md", "hyperframes.json"):
        shutil.copy(os.path.join(TEMPLATE, f), proj)
    shutil.copy(os.path.join(TEMPLATE, "assets", "theme.css"), os.path.join(proj, "assets"))
    open(os.path.join(proj, "package.json"), "w", encoding="utf-8").write(open(os.path.join(TEMPLATE, "package.json"), encoding="utf-8").read().replace("bai-1-3-ky-tu-dac-biet-trong-chuoi", name))
    json.dump({"id": name, "name": name, "createdAt": "2026-12-10T00:00:00.000Z"}, open(os.path.join(proj, "meta.json"), "w"), indent=2)
    for f in os.listdir(vdir):
        shutil.copy(os.path.join(vdir, f), os.path.join(proj, "assets", "voice", f))
    for f in os.listdir(os.path.join(proj, "compositions")):
        os.remove(os.path.join(proj, "compositions", f))
    starts, lens, vos, files = [], [], [], []
    t = 0.0
    for i, sc_spec in enumerate(S["scenes"]):
        n = i + 1
        mp3 = os.path.join(proj, "assets", "voice", "canh-%02d.mp3" % n)
        vd = dur(mp3)
        pad = 1 if n < 11 else (3 if n == 11 else 5)
        D = round(vd + pad, 1)
        sid = "s%02d" % n
        voice = Voice(os.path.join(proj, "assets", "voice", "canh-%02d.words.json" % n))
        sc = Scene(sid, D, voice)
        try:
            TYPES[sc_spec["type"]](sc, sc_spec, L)
        except SystemExit as e:
            raise SystemExit("scene %d: %s" % (n, e))
        fn = "%s-%s.html" % (sid, sc_spec.get("slug", sc_spec["type"]))
        open(os.path.join(proj, "compositions", fn), "w", encoding="utf-8", newline="\n").write(sc.html())
        starts.append(round(t, 1)); lens.append(D); vos.append(round(vd - 0.06, 3)); files.append(fn)
        t = round(t + D, 1)
    T = t
    idx = open(os.path.join(TEMPLATE, "index.html"), encoding="utf-8").read()
    idx = re.sub(r' data-hf-id="[^"]*"', "", idx)
    vars_ = [("course_name", "string", "Tên khóa học", "Luyện C#"), ("lesson_label", "string", "Nhãn bài", L["label"]),
             ("lesson_title", "string", "Tiêu đề bài", L["title"]), ("accent", "color", "Màu nhấn", "#ffe600"),
             ("exercise", "string", "Bài tập", L["exercise"]), ("homework", "string", "Bài về nhà", L["homework"]),
             ("next_lesson", "string", "Bài sau", L["next"])]
    vj = ",\n".join('    {"id":"%s","type":"%s","label":"%s","default":%s}' % (a, b, c, json.dumps(d, ensure_ascii=False)) for a, b, c, d in vars_)
    idx = re.sub(r"data-composition-variables='\[.*?\]'", "data-composition-variables='[\n%s\n  ]'" % vj.replace("'", "&#39;"), idx, flags=re.S)
    idx = re.sub(r'(<div id="lesson" data-var-text="lesson_label">)[^<]*', r"\g<1>" + L["label"], idx)
    idx = idx.replace("447.8", str(T)).replace("446.3", str(round(T - 1.5, 1)))
    scenes = "\n".join('      <div id="el-s%02d" data-composition-id="s%02d" data-composition-src="compositions/%s" data-start="%s" data-duration="%s" data-track-index="1" data-width="1920" data-height="1080"></div>' % (i + 1, i + 1, files[i], starts[i], lens[i]) for i in range(len(files)))
    idx = re.sub(r'(      <div id="el-s01".*?\n)(?:      <div id="el-s\d\d".*?\n)+', scenes + "\n", idx)
    audios = "\n".join('      <audio id="vo-%02d" src="assets/voice/canh-%02d.mp3" data-start="%s" data-duration="%s" data-track-index="10" data-volume="1"></audio>' % (i + 1, i + 1, starts[i], vos[i]) for i in range(len(files)))
    idx = re.sub(r'(      <audio id="vo-01".*?\n)(?:      <audio id="vo-\d\d".*?\n)+', audios + "\n", idx)
    rails = S["rail"]
    def rail_span(i, r):  # long names shrink so they never reach the progress bar
        n = 10 + len(r)
        return "<span%s>%02d / 12 · %s</span>" % (' style="font-size: %.1fpx"' % (22 * 22 / n) if n > 22 else "", i + 1, r)
    spans = "".join(rail_span(i, r) for i, r in enumerate(rails))
    idx = re.sub(r'(<div id="rail-label">).*?(</div>)', r"\g<1>" + spans + r"\g<2>", idx, flags=re.S)
    idx = re.sub(r"const STARTS = \[.*?\];", "const STARTS = [" + ", ".join(str(x) for x in starts) + "];", idx)
    idx = re.sub(r'(tl\.fromTo\("#lesson", \{ opacity: 0 \}, \{ opacity: 1, duration: 0\.4 \}, )[\d.]+\)', r"\g<1>%s)" % starts[1], idx)
    open(os.path.join(proj, "index.html"), "w", encoding="utf-8", newline="\n").write(idx)
    script = os.path.join(HOME, "kich-ban", S["script_dir"], "kich-ban.md")
    txt = open(script, encoding="utf-8").read()
    msg = re.search(r'The one message: "(.*)"', txt)
    aud = re.search(r"\| Người xem \| (.*?) \|", txt)
    brief = os.path.join(proj, "BRIEF.md")
    if not os.path.exists(brief):
        open(brief, "w", encoding="utf-8", newline="\n").write("""---
workflow: general-video
flow: automation
storyboard: no
message: %s
destination: youtube
aspect: 1920x1080
language: vi
audience: %s
length: theo giọng thật (mỗi cảnh = giọng canh-NN.mp3 + 1 s; cảnh 11 +3 s, cảnh 12 +5 s)
angle: lecture
voice: vi-VN-HoaiMyNeural (Edge TTS, -10%%)
---

## Intent

Video bài giảng %s "%s" của khóa Luyện C#. 12 cảnh theo đúng kịch bản
`../../kich-ban/%s/kich-ban.md` (lời thoại, màn hình, hiệu ứng). Xưng "mình – bạn".

## Assets

- Kịch bản gốc (nguồn sự thật).
- `../../kich-ban/%s/voice/canh-01.mp3 … canh-12.mp3` + `canh-NN.words.json`, chép vào `assets/voice/`.

## Customizations

- Giữ y nguyên thiết kế video mẫu `../bai-1-2-write-writeline` (frame.md, assets/theme.css): nền sổ kẻ dòng,
  chữ đen, vàng #ffe600 chỉ làm nền nhấn, code trong khung tối kiểu Rider, logo "Luyện C#" dựng bằng chữ.
- Dựng bằng `../_engine/build.py` với spec `../_engine/specs/%s.py`; mốc chuyển động lấy từ words.json.
- Mỗi cảnh một sub-composition (12 khối). Variables nhãn tiếng Việt như bài 1.2.

## Notes

- Người dùng cho làm thẳng tới render, không cần storyboard/preview duyệt (2026-12-10).
- Không nhạc nền. Bài tập chỉ nêu đề, không giải.
""" % (json.dumps(msg.group(1) if msg else "", ensure_ascii=False), json.dumps(aud.group(1) if aud else "", ensure_ascii=False),
       L["label"], L["title"], S["script_dir"], S["script_dir"], os.path.splitext(os.path.basename(spec_path))[0]))
    print("built", name, "total %.1fs = %d:%02d" % (T, T // 60, T % 60))
    print("starts", starts)

if __name__ == "__main__":
    build(sys.argv[1])
