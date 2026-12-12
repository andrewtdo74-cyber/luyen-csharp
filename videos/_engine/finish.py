# -*- coding: utf-8 -*-
"""After a render: add the lesson to TIEP-TUC.md, commit and push video-src.
usage: python finish.py <code> <m:ss> [next code]"""
import importlib.util, os, re, subprocess, sys, datetime
sys.stdout.reconfigure(encoding="utf-8")
E = os.path.dirname(os.path.abspath(__file__)); H = os.path.dirname(os.path.dirname(E)); sys.path.insert(0, E)
def spec(c):
    s = importlib.util.spec_from_file_location("s", os.path.join(E, "specs", c + ".py")); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m.SPEC
def num(S):
    return ".".join(re.match(r"bai-(\d+)-(\d+)", S["dir"]).groups())
code, dur = sys.argv[1:3]
nxt = sys.argv[3] if len(sys.argv) > 3 else None
S = spec(code); p = os.path.join(H, "TIEP-TUC.md")
raw = open(p, encoding="utf-8", newline="").read(); nl = "\r\n" if "\r\n" in raw else "\n"; t = raw.replace("\r\n", "\n")
row = "| %s | %s | Đã render (%s), chưa gắn YouTube |\n" % (num(S), code, dur)
t = re.sub(r"\| %s \| %s \|.*\n" % (re.escape(num(S)), code), "", t)
last = "| còn lại | xem kich-ban/DANH-SACH-BAI.md (tiếp theo: %s %s) | chưa làm |\n" % (num(spec(nxt)), nxt) if nxt else ""
t = re.sub(r"\| còn lại \|.*\n", lambda m: row + last, t)
t = re.sub(r"\(cập nhật [^)]*\)", "(cập nhật %s)" % datetime.datetime.now().strftime("%Y-%m-%d, %H:%M"), t, count=1)
open(p, "w", encoding="utf-8", newline="").write(t.replace("\n", nl))
run = lambda *a: subprocess.run(["git", "-C", H, "-c", "core.safecrlf=false"] + list(a), check=True)
run("add", "TIEP-TUC.md", "videos/_engine", "videos/" + S["dir"], "kich-ban/" + S["script_dir"])
run("commit", "-q", "-m", "Video %s %s\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" % (num(S), S["lesson"]["title"]))
run("push", "-q", "origin", "video-src")
print("pushed", num(S), S["dir"])
