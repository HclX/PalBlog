# cfmap.py [scene] [@x,y ...] : draw maps/maze_<scene>.json (written by cf.py) as a square grid.
# Iso steps become axes: ne = right, se = down (nw = left, sw = up).
# '@' visited cell, '+' cell known open from walkable_dist rays, '?' ray end that hit the
# 10-cell cap (more beyond), '#' wall right after a ray end, '*' marked points, 'P' current/last.
import json, os, sys
HERE = os.path.dirname(os.path.realpath(__file__))
sc = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("@") else "60"
marks = [tuple(map(int, a[1:].split(","))) for a in sys.argv[1:] if a.startswith("@")]
maze = json.load(open(os.path.join(HERE, "maps", f"maze_{sc}.json")))
def uv(x, y): return (x // 16 - y // 8) // 2, (x // 16 + y // 8) // 2
DIRS = {"ne": (1, 0), "sw": (-1, 0), "se": (0, 1), "nw": (0, -1)}
g, walls, caps = {}, set(), set()
for k, w in maze.items():
    x, y = map(int, k.split(",")); u, v = uv(x, y)
    for d, n in (w or {}).items():
        du, dv = DIRS[d]
        for i in range(1, n + 1): g[(u + du * i, v + dv * i)] = "+"
        if n >= 9: caps.add((u + du * n, v + dv * n))
        else: walls.add((u + du * (n + 1), v + dv * (n + 1)))
for c in caps: g[c] = "?"
for c in walls - set(g): g[c] = "#"
for k in maze:
    x, y = map(int, k.split(",")); g[uv(x, y)] = "@"
for x, y in marks: g[uv(x, y)] = "*"
if maze: g[uv(*map(int, list(maze)[-1].split(",")))] = "P"
us = [a for a, b in g]; vs = [b for a, b in g]
print(f"u {min(us)}..{max(us)} (ne→)  v {min(vs)}..{max(vs)} (se↓)")
for v in range(min(vs), max(vs) + 1):
    print("".join(g.get((u, v), " ") for u in range(min(us), max(us) + 1)))
