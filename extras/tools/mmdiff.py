#!/usr/bin/env python3
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import nogoto  # goto disabled, see nogoto.py
# mmdiff.py "cmd" ... : snapshot the minimap window, run the commands (single socket), look, snapshot again,
# and print every cell whose class changed (e.g. '.' -> '~').
# Why (session 14): the engine marks floor it can't reach on foot as '~'. If doors count, stepping a plate
# flips a whole room between '.' and '~' -> a clean test of what each plate does, without reading the picture.
import json, socket, sys, time
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import pauseguard  # HclX/RePal#53
def req(f, s, c): s.sendall((c + "\n").encode()); return json.loads(f.readline())
def grid(r):
    m = r.get("minimap") or {}; o = m.get("origin") or {}; out = {}
    if not o: return out
    for ri, row in enumerate(m["grid"]):
        for ci, ch in enumerate(row):
            if (ci + ri) % 2 or ch == " ": continue
            # same cell mapping as mmpath.Map.absorb
            x = o["x"] + ci * 16; y = o["y"] + ri * 8
            out[(x, y)] = ch
    return out
s = socket.create_connection(("127.0.0.1", 9999), timeout=60); f = s.makefile("r"); f.readline()
t0 = time.time()
a = req(f, s, "look"); g0 = grid(a)
for c in sys.argv[1:]:
    r = req(f, s, c)
    if time.time() - t0 > 60: print("TIMEOUT"); break
    if r.get("mode") != "explore": print("mode", r.get("mode")); break
b = req(f, s, "look"); g1 = grid(b)
p0 = a["party"][0]; p1 = b["party"][0]
print(f"party ({p0['x']},{p0['y']}) -> ({p1['x']},{p1['y']}) origin {a['minimap'].get('origin')} -> {b['minimap'].get('origin')}")
ch = [(k, g0[k], g1[k]) for k in g0 if k in g1 and g0[k] != g1[k] and {g0[k], g1[k]} != {"@", "."} and "E" not in (g0[k], g1[k])]
print(len(ch), "changed:", " ".join(f"{k[0]},{k[1]}:{x}>{y}" for k, x, y in ch[:60]))
