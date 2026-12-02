# mzpath.py SCENE X Y TX TY: route.py-ready path between cells I walked with cf.py on wall mazes where the minimap shows no walls (1F tomb).
# BFS over walked cells of maps/maze_<scene>.json (cells + rays within walkable_dist)
import json, sys
from collections import deque
sc, sx, sy, tx, ty = sys.argv[1:6]
M = json.load(open(f"{__import__("os").path.dirname(__import__("os").path.realpath(__file__))}/maps/maze_{sc}.json"))
D = {"ne": (16, -8), "nw": (-16, -8), "se": (16, 8), "sw": (-16, 8)}
W = set()
for k, wd in M.items():
    x, y = map(int, k.split(",")); W.add((x, y))
    for d, n in wd.items():
        for i in range(1, (n or 0) + 1): W.add((x + D[d][0] * i, y + D[d][1] * i))
s = (int(sx), int(sy)); t = (int(tx), int(ty))
goal = min(W, key=lambda c: abs(c[0] - t[0]) / 16 + abs(c[1] - t[1]) / 8)
prev = {s: None}; q = deque([s])
while q:
    c = q.popleft()
    if c == goal: break
    for d, (dx, dy) in D.items():
        n = (c[0] + dx, c[1] + dy)
        if n in W and n not in prev: prev[n] = (c, d); q.append(n)
if goal not in prev: print("no path to", goal); sys.exit()
p = []; c = goal
while prev[c]: c, d = prev[c]; p.append(d)
p.reverse(); runs = []
for d in p:
    if runs and runs[-1][0] == d: runs[-1][1] += 1
    else: runs.append([d, 1])
print("goal", goal, " ".join(f'"{d} {n}"' for d, n in runs))
