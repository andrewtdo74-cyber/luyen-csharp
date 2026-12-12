# -*- coding: utf-8 -*-
"""shared: spec lookup of one lesson"""
import importlib.util, os, re, subprocess, sys, datetime
sys.stdout.reconfigure(encoding="utf-8")
E = os.path.dirname(os.path.abspath(__file__)); H = os.path.dirname(os.path.dirname(E)); sys.path.insert(0, E)
def spec(c):
    s = importlib.util.spec_from_file_location("s", os.path.join(E, "specs", c + ".py")); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m.SPEC
def num(S):
    return ".".join(re.match(r"bai-(\d+)-(\d+)", S["dir"]).groups())
