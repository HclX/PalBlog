import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import nogoto  # goto disabled, see nogoto.py
# seenwalk.py X Y seen.json [...]: walk to (X,Y) with single steps over cells a dfs.py run has stood on.
# Plans BFS over seen cells (jumps of 1-2 cells, since dfs walks "dir 2"); when a step doesn't move, that
# FIGHTER=<script> replaces fw.py (s142: fw.py loses the Eight-headed Snake chase fights).
# edge is dropped and it replans from where it stands. Fights go to fw.py (PAL_FRUGAL honoured). 160 s cap.
# Why (s32): replaying s31's dfs region with wpath+route.py took ~6 calls; k<=2 jumps sometimes cross walls,
# k=1 alone leaves the seen set fragmented. Replanning on each block fixes both.
import json, os, socket, subprocess, sys, time
from collections import deque
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import pauseguard  # HclX/RePal#53
HERE = os.path.dirname(os.path.realpath(__file__))
D = {"ne": (16, -8), "nw": (-16, -8), "se": (16, 8), "sw": (-16, 8)}
goal = (int(sys.argv[1]), int(sys.argv[2])); S = set()
for fn in sys.argv[3:]: S |= set(map(tuple, json.load(open(fn))))
def req(f, c): f.write(c + "\n"); f.flush(); return json.loads(f.readline())
s = socket.create_connection(("127.0.0.1", 9999), timeout=20); f = s.makefile("rw")
r = req(f, "look"); sc = r["scene"]["id"]; bad = set(); t0 = time.time()
pos = lambda r: (r["party"][0]["x"], r["party"][0]["y"])
S.add(pos(r)); g = min(S, key=lambda c: abs(c[0] - goal[0]) + 2 * abs(c[1] - goal[1]))
def plan(a):
    prev = {a: None}; q = deque([a])
    while q:
        c = q.popleft()
        if c == g: break
        for d, (dx, dy) in D.items():
            for k in (1, 2):
                n = (c[0] + dx * k, c[1] + dy * k)
                if n in S and n not in prev and (c, d) not in bad: prev[n] = (c, d, k); q.append(n)
    if g not in prev: return None
    out = []; c = g
    while prev[c]: p, d, k = prev[c]; out += [(p, d)] * k; c = p
    return out[::-1]
while time.time() - t0 < 160:
    p = pos(r)
    if p == g: break
    path = plan(p)
    if not path: print("no path from", p, "to", g); break
    for start, d in path:
        b4 = pos(r); req(f, d); r = req(f, "look")
        if r.get("mode") != "explore":
            s.close(); out = subprocess.run([sys.executable, "-I", os.environ.get("FIGHTER") or os.path.join(HERE, "fw.py")], capture_output=True, text=True, timeout=230).stdout
            print("  fight:", out.strip().splitlines()[-1][:110] if out.strip() else "?")
            s = socket.create_connection(("127.0.0.1", 9999), timeout=20); f = s.makefile("rw")
            for _ in range(4):
                r = req(f, "look")
                if r.get("mode") == "explore": break
                req(f, "ok")
            if r.get("mode") != "explore": print("STOP mode", r.get("mode")); sys.exit()
            break  # replan from wherever we are
        if r["scene"]["id"] != sc: print("SCENE", r["scene"]); sys.exit()
        if pos(r) == b4: bad.add((start, d)); bad.add((b4, d)); break
        S.add(pos(r))
print("at", pos(r), "goal", g, f"{time.time() - t0:.0f}s")
