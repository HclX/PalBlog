import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import nogoto  # goto disabled, see nogoto.py
import json, socket, sys, os, time, glob
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import pauseguard  # HclX/RePal#53
from collections import deque
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pal
# path.py X Y : BFS over seen_<scene>*.json cells, walk there with diagonal steps
X, Y = int(sys.argv[1]), int(sys.argv[2])
sock = socket.create_connection(("127.0.0.1", 9999), timeout=120); f = sock.makefile("r", encoding="utf-8"); f.readline()
def raw(c): sock.sendall((c + "\n").encode()); return json.loads(f.readline())
def send(c): return pal.paced(raw, c)
r = raw("look"); sc = r["scene"]["id"]
cells = set()
for fn in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"seen_{sc}*.json")):
    cells |= set(map(tuple, json.load(open(fn))))
D = {"ne": (16, -8), "nw": (-16, -8), "se": (16, 8), "sw": (-16, 8)}
def near(p, q, t=6): return abs(p[0]-q[0]) <= t and abs(p[1]-q[1]) <= t
def nbrs(p):
    for d, (dx, dy) in D.items():
        for k in (1, 2, 3):
            q = (p[0]+dx*k, p[1]+dy*k)
            for c in cells:
                if near(c, q): yield d, k, c; break
t0 = time.time()
for attempt in range(12):
    if time.time() - t0 > 150: print("TIMEOUT"); break
    r = raw("look")
    while r.get("mode") != "explore" and time.time() - t0 < 150:
        r = pal.fight(send, r, auto=True) if r.get("mode") in ("battle", "battle_victory", "dialog") else raw("wait 30")
    p = (r["party"][0]["x"], r["party"][0]["y"])
    if r["scene"]["id"] != sc or abs(p[0]-X) + abs(p[1]-Y) <= 24: break
    start = min(cells | {p}, key=lambda c: abs(c[0]-p[0]) + abs(c[1]-p[1])); cells.add(p)
    goal = min(cells, key=lambda c: abs(c[0]-X) + abs(c[1]-Y))
    prev = {p: None}; dq = deque([p])
    while dq:
        u = dq.popleft()
        if u == goal: break
        for d, k, v in nbrs(u):
            if v not in prev: prev[v] = (u, d, k); dq.append(v)
    if goal not in prev: print("no path"); break
    moves = []; v = goal
    while prev[v]: u, d, k = prev[v]; moves.append((d, k)); v = u
    moves.reverse()
    # merge consecutive same-dir moves
    merged = []
    for d, k in moves:
        if merged and merged[-1][0] == d: merged[-1][1] += k
        else: merged.append([d, k])
    for d, k in merged:
        r = raw(f"{d} {k}")
        if r.get("mode") != "explore" or r["scene"]["id"] != sc: break
r = raw("look"); print("at", r["scene"]["name"], r["party"][0]["x"], r["party"][0]["y"], "mode", r["mode"])
