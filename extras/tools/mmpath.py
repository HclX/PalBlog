# mmpath.py X Y [--go] : BFS on the CURRENT minimap (one window, walls '#' included) from the party to (X,Y),
# print the path as single-step runs ("sw 8, ne 3"). With --go, walk it with single steps (collision-safe,
# stops on battle/dialogue). The target may be an event cell ('E'): we stop on it.
# Why: in the tomb the minimap DOES draw walls; reading the staggered ASCII by eye cost me ~10 calls.
import json, socket, sys, time
from collections import deque

def req(f, cmd):
    f.write(cmd + "\n"); f.flush(); return json.loads(f.readline())

def cells(mm):
    ox, oy = mm["origin"]["x"], mm["origin"]["y"]; sx, sy = mm["step"]["x"], mm["step"]["y"]
    out = {}
    for r, row in enumerate(mm["grid"]):
        for i, ch in enumerate(row):
            if ch == " " and (i + r) % 2: continue
            if (i + r) % 2: continue
            out[(ox + i * sx, oy + r * sy)] = ch
    return out

D = {"ne": (16, -8), "se": (16, 8), "sw": (-16, 8), "nw": (-16, -8)}

def main():
    tx, ty = int(sys.argv[1]), int(sys.argv[2]); go = "--go" in sys.argv
    s = socket.create_connection(("127.0.0.1", 9999), timeout=20); f = s.makefile("rw")
    r = req(f, "look"); p = r["party"][0]; start = (p["x"], p["y"])
    g = cells(r["minimap"])
    ok = lambda c: g.get(c) in (".", "E", "@", ">")
    prev = {start: None}; q = deque([start])
    while q:
        c = q.popleft()
        if c == (tx, ty): break
        for d, (dx, dy) in D.items():
            n = (c[0] + dx, c[1] + dy)
            if n not in prev and ok(n): prev[n] = (c, d); q.append(n)
    if (tx, ty) not in prev: print("no path in this minimap window", start, "->", (tx, ty)); return
    path, c = [], (tx, ty)
    while prev[c]: c, d = prev[c]; path.append(d)
    path.reverse()
    runs = []
    for d in path:
        if runs and runs[-1][0] == d: runs[-1][1] += 1
        else: runs.append([d, 1])
    print("path", ", ".join(f"{d} {n}" for d, n in runs))
    if not go: return
    t0 = time.time()
    for d in path:
        if time.time() - t0 > 60: print("timeout"); break
        r = req(f, d)
        if r.get("mode") != "explore" or r.get("prompt"): print("STOP mode", r.get("mode"), "prompt", bool(r.get("prompt"))); break
    p = req(f, "look")["party"][0]; print("at", (p["x"], p["y"]))

main()
