# mmpath.py X Y [--go]   : BFS from the party to (X,Y) on the STITCHED minimap (maps/mm_<scene>.json, walls
#                          included), print single-step runs ("sw 8, ne 3"); --go walks them step by step
#                          (collision-safe, stops on battle/dialogue, absorbs the minimap after every step).
# mmpath.py show [@x,y ...] : draw the stitched map in iso-axis form (ne = right, se = down) with the party (P),
#                          events seen (E), marks (*), and frontier '.' cells next to unknown space (o).
# mmpath.py look         : just absorb the current minimap window.
# Why: in the tomb the minimap DOES draw walls; reading the staggered ASCII by eye cost ~10 calls, and one
# window (320x200) is too small to plan across. Stitching every window lets me plan across the whole floor.
import json, os, socket, sys, time
from collections import deque

HERE = os.path.dirname(os.path.realpath(__file__))
D = {"ne": (16, -8), "se": (16, 8), "sw": (-16, 8), "nw": (-16, -8)}

def req(f, cmd):
    f.write(cmd + "\n"); f.flush(); return json.loads(f.readline())

class Map:
    def __init__(self, sc):
        self.fn = os.path.join(HERE, "maps", f"mm_{sc}.json")
        self.efn = os.path.join(HERE, "maps", f"ev_{sc}.json")
        self.G = {tuple(map(int, k.split(","))): v for k, v in json.load(open(self.fn)).items()} if os.path.exists(self.fn) else {}
        self.E = json.load(open(self.efn)) if os.path.exists(self.efn) else {}
    def absorb(self, r):
        m = r.get("minimap") or {}; o = m.get("origin")
        if not o: return
        for ri, row in enumerate(m["grid"]):
            for i, ch in enumerate(row):
                if (i + ri) % 2 or ch == " ": continue
                p = (o["x"] + i * 16, o["y"] + ri * 8)
                v = "." if ch in ".E@>" else ch
                if ch == ">": v = ">"
                if p not in self.G or v in ".>" or self.G[p] not in ".>": self.G[p] = v
        for e in r.get("events") or []:
            self.E[str(e["id"])] = [e["x"], e["y"], e.get("kind"), e.get("hint")]
    def save(self):
        json.dump({f"{x},{y}": v for (x, y), v in self.G.items()}, open(self.fn, "w"))
        json.dump(self.E, open(self.efn, "w"))

def uv(x, y): return (x // 16 - y // 8) // 2, (x // 16 + y // 8) // 2

def show(M, party, marks):
    cells = {}
    for (x, y), v in M.G.items(): cells[uv(x, y)] = v
    for (x, y) in marks: cells[uv(x, y)] = "*"
    for k, (x, y, kind, hint) in M.E.items():
        if kind != "npc": cells[uv(x, y)] = "D" if "door" in (hint or "") else ("X" if kind == "exit" else "E")
    cells[uv(*party)] = "P"
    us = [c[0] for c in cells]; vs = [c[1] for c in cells]
    print(f"u {min(us)}..{max(us)} (ne→)  v {min(vs)}..{max(vs)} (se↓)  D=door X=exit E=object o=frontier")
    for v in range(min(vs), max(vs) + 1):
        row = ""
        for u in range(min(us), max(us) + 1):
            c = cells.get((u, v), " ")
            if c == "." and any((u + a, v + b) not in cells for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))): c = "o"
            row += {"~": ",", "?": ","}.get(c, c)
        print(row.rstrip())

def main():
    s = socket.create_connection(("127.0.0.1", 9999), timeout=20); f = s.makefile("rw")
    r = req(f, "look"); p = r["party"][0]; start = (p["x"], p["y"])
    M = Map(r["scene"]["id"]); M.absorb(r); M.save()
    if sys.argv[1] == "look": return
    if sys.argv[1] == "show":
        show(M, start, [tuple(map(int, a[1:].split(","))) for a in sys.argv[2:] if a.startswith("@")]); return
    tx, ty = int(sys.argv[1]), int(sys.argv[2]); go = "--go" in sys.argv
    ok = lambda c: M.G.get(c) == "." or c == (tx, ty)
    prev = {start: None}; q = deque([start])
    while q:
        c = q.popleft()
        if c == (tx, ty): break
        for d, (dx, dy) in D.items():
            n = (c[0] + dx, c[1] + dy)
            if n not in prev and ok(n): prev[n] = (c, d); q.append(n)
    if (tx, ty) not in prev: print("no path on the stitched map", start, "->", (tx, ty)); return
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
        if time.time() - t0 > 80: print("timeout"); break
        r = req(f, d); M.absorb(r)
        if r.get("mode") != "explore" or r.get("prompt"): print("STOP mode", r.get("mode"), "prompt", bool(r.get("prompt"))); break
    M.save()
    p = req(f, "look")["party"][0]; print("at", (p["x"], p["y"]))

main()
