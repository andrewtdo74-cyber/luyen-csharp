#!/usr/bin/env python3
"""Sinh content/drills-LNN.txt tu cac file lNN.py. Chay: python3 tools/drills/gen.py"""
import importlib, os, sys, glob
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lib
ROOT = os.path.dirname(os.path.dirname(HERE))
tot_t = tot_v = 0
for f in sorted(glob.glob(os.path.join(HERE, "l[0-9][0-9].py"))):
    name = os.path.basename(f)[:-3]
    mod = importlib.import_module(name)
    out = os.path.join(ROOT, "content", f"drills-{name.upper()}.txt")
    n, v = lib.write(out, (mod.__doc__ or name).strip().split("\n")[0])
    tot_t += n; tot_v += v
    print(f"{name}: {n} mau, {v} bai -> {os.path.relpath(out, ROOT)}")
print(f"Tong: {tot_t} mau, {tot_v} bai")
