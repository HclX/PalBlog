#!/usr/bin/env python3
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import nogoto  # goto disabled, see nogoto.py
# trail.py <goto args...> [--max S]: send one engine `goto`, then poll `look` every 0.15 s and print every
# position the party passes, as single-step directions (ne/nw/se/sw runs). Stops on a battle, a scene change,
# or 2 s without moving; wall-clock cap --max (default 90 s). Output path -> trail_last.json.
# Why (session 34): s33 reached plate 1019's strip only via `goto 1019` (201 steps) and could not find the link
# by steps. Recording the engine's own path shows WHERE it crosses, so I can re-walk exactly that by single
# steps and see if it is a real path or a void/height shortcut.
import json, os, socket, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import pauseguard  # HclX/RePal#53

args = sys.argv[1:]; cap = 90.0
if "--max" in args:
    i = args.index("--max"); cap = float(args[i + 1]); del args[i:i + 2]
s = socket.create_connection(("127.0.0.1", 9999), timeout=30); f = s.makefile("r", encoding="utf-8")
f.readline()  # greeting
def raw(c):
    s.sendall((c + "\n").encode()); return json.loads(f.readline())
r = raw("goto " + " ".join(args))
g = (r.get("artifacts") or {}).get("goto")
print("goto reply:", r.get("error"), json.dumps(g)[:600] if g else "")
def pos(r): p = r["party"][0]; return (p["x"], p["y"])
def d(a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    return ("s" if dy > 0 else "n" if dy < 0 else "") + ("e" if dx > 0 else "w" if dx < 0 else "")
pts = [pos(raw("look"))]; scene = r.get("scene", {}).get("id") if isinstance(r.get("scene"), dict) else r.get("scene")
t0 = time.time(); last_move = time.time()
while time.time() - t0 < cap:
    time.sleep(0.15); r = raw("look")
    if r.get("mode") != "explore": print("STOP mode", r.get("mode")); break
    p = pos(r)
    if p != pts[-1]: pts.append(p); last_move = time.time()
    elif time.time() - last_move > 2: break
runs = []
for a, b in zip(pts, pts[1:]):
    k = d(a, b)
    if runs and runs[-1][0] == k: runs[-1][1] += 1; runs[-1][2] = b
    else: runs.append([k, 1, b])
print("start", pts[0], "end", pts[-1], "points", len(pts))
for k, n, b in runs: print(f"  {k} x{n} -> {b}")
json.dump(pts, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "trail_last.json"), "w"))
