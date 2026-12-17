#!/usr/bin/env python3
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import nogoto  # goto disabled, see nogoto.py
# steps.py dir [dir ...]: single steps ("ne", "se 2"...), a `look` after each, one line per step with the new
# position and walk dict; stops at once on a battle/dialog (fight it with bt.py/fw.py, then rerun). 60 s cap.
# Why (s34): a bash loop of `pal.py "se 1" look` kept firing 11 steps into a battle and printed noise;
# I need "where did each step land" for fair-play re-walks, and a hard stop on fights.
import json, os, socket, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import pauseguard  # HclX/RePal#53
s = socket.create_connection(("127.0.0.1", 9999), timeout=30); f = s.makefile("r", encoding="utf-8"); f.readline()
def raw(c): s.sendall((c + "\n").encode()); return json.loads(f.readline())
t0 = time.time()
for c in sys.argv[1:]:
    if time.time() - t0 > 60: print("TIMEOUT"); break
    if " " not in c: c += " 1"
    raw(c); time.sleep(0.25); r = raw("look"); p = r["party"][0]
    w = {k: v for k, v in (r.get("walkable_dist") or r.get("walkable") or {}).items()}
    print(f"{c:6s} -> ({p['x']},{p['y']}) {r.get('mode')} {w}", flush=True)
    if r.get("mode") != "explore": print("STOP:", r.get("mode")); break
