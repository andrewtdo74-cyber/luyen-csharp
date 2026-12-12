# -*- coding: utf-8 -*-
"""Check every cue of a spec. Scenes without voice yet use a made-up timing from the script text.
usage: python check_cues.py specs/<code>.py"""
import importlib.util, json, os, re, sys, tempfile
import build as B

def main(path):
    sp = importlib.util.spec_from_file_location("spec", path); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    S = m.SPEC
    g = B.load_speak(S["script_dir"])
    d = os.path.join(B.HOME, "kich-ban", S["script_dir"])
    canh = g.doc_kich_ban(os.path.join(d, "kich-ban.md"))
    assert len(S["scenes"]) == 12 and len(S["rail"]) == 12, "need 12 scenes + 12 rail labels"
    bad = 0
    for i, sc in enumerate(S["scenes"]):
        n = i + 1
        wj, mp3 = os.path.join(d, "voice", "canh-%02d.words.json" % n), os.path.join(d, "voice", "canh-%02d.mp3" % n)
        real = os.path.exists(wj) and os.path.exists(mp3)
        if real:
            D = B.dur(mp3) + 1
        else:
            words, t = [], 0.1
            for doan in canh[n]:
                for kind, v in g.chia_manh(doan):
                    if kind == "nghi":
                        t += v; continue
                    for w in v.split():
                        if B.norm(w):
                            words.append({"text": w, "start": t, "end": t + 0.28})
                        t += 0.3
                t += 0.5
            D = t + 1
            wj = os.path.join(tempfile.gettempdir(), "cue-check.words.json")
            json.dump(words, open(wj, "w", encoding="utf-8"))
        x = B.Scene("s%02d" % n, round(D, 1), B.Voice(wj))
        try:
            B.TYPES[sc["type"]](x, sc, S["lesson"])
        except SystemExit as e:
            bad += 1
            print("canh %d LOI%s: %s" % (n, "" if real else " (chua co giong)", str(e)[:1500]))
    print(os.path.basename(path), "OK" if not bad else "%d canh loi" % bad)
    return bad

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(1 if sum(main(p) for p in sys.argv[1:]) else 0)
