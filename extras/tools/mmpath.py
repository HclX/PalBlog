import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import nogoto  # goto disabled, see nogoto.py
# mmpath.py X Y [--go]   : BFS from the party to (X,Y) on the STITCHED minimap (maps/mm_<scene>.json, walls
#                          included), print single-step runs ("sw 8, ne 3"); --go walks them step by step
#                          (collision-safe, stops on battle/dialogue, absorbs the minimap after every step).
# mmpath.py show [@x,y ...] : draw the stitched map in iso-axis form (ne = right, se = down) with the party (P),
#                          events seen (E), marks (*), and frontier '.' cells next to unknown space (o).
# mmpath.py explore [secs [X Y]] : (with X Y: the frontier nearest that goal first) walk to the nearest frontier again and again (6 steps per hop), never onto
#                          objects (plates are toggles!) or exits; prints new events.
# --go stops when a visible monster/animal (wasp, zombie) is within 7 cells (s23: a wasp bumped a 1-HP party).
# mmpath.py look         : just absorb the current minimap window.
# Why: in the tomb the minimap DOES draw walls; reading the staggered ASCII by eye cost ~10 calls, and one
# window (320x200) is too small to plan across. Stitching every window lets me plan across the whole floor.
import json, os, socket, sys, time
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import pauseguard  # HclX/RePal#53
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
        for k in [k for k, v in self.G.items() if v == "b"]: self.G[k] = "."  # re-test blocked marks each run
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

def bfs(M, start, ok, done):
    prev = {start: None}; q = deque([start])
    while q:
        c = q.popleft()
        if done(c): break
        for d, (dx, dy) in D.items():
            n = (c[0] + dx, c[1] + dy)
            if n not in prev and ok(n): prev[n] = (c, d); q.append(n)
    return prev

def trace(prev, c):
    path = []
    while prev[c]: c, d = prev[c]; path.append(d)
    return path[::-1]

def main():
    s = socket.create_connection(("127.0.0.1", 9999), timeout=20); f = s.makefile("rw")
    r = req(f, "look"); p = r["party"][0]; start = (p["x"], p["y"])
    M = Map(r["scene"]["id"]); seen0 = set(M.E); M.absorb(r); M.save()
    if sys.argv[1] == "look": return
    if sys.argv[1] == "show":
        show(M, start, [tuple(map(int, a[1:].split(","))) for a in sys.argv[2:] if a.startswith("@")]); return
    if sys.argv[1] == "explore":  # walk to the nearest frontier cell, repeat; never onto objects/exits
        t0 = time.time(); lim = float(sys.argv[2]) if len(sys.argv) > 2 else 60; tried = set(); blk = set()
        while time.time() - t0 < lim:
            avoid = {(x, y) for x, y, kind, h in M.E.values() if kind == "exit" or "plate" in (h or "")} | blk
            fr = {c for c, v in M.G.items() if v == "." and c not in avoid and c not in tried and
                  any((c[0] + dx, c[1] + dy) not in M.G for dx, dy in D.values())}
            prev = bfs(M, start, lambda c: M.G.get(c) == "." and c not in avoid, lambda c: c in fr and c != start)
            cand = [c for c in prev if c in fr and c != start]
            if len(sys.argv) > 4:  # explore SECS X Y: frontier closest to a goal (straight-line), not to me
                gx, gy = int(sys.argv[3]), int(sys.argv[4])
                prev = bfs(M, start, lambda c: M.G.get(c) == "." and c not in avoid, lambda c: False)
                cand = sorted([c for c in prev if c in fr and c != start], key=lambda c: abs(c[0] - gx) / 16 + abs(c[1] - gy) / 8)
            goal = cand[0] if cand else None
            if not goal: print("no frontier left"); break
            path = trace(prev, goal); stop = False; tried.add(goal) if len(path) <= 6 else None
            cur = start
            for d in path[:6]:
                req(f, d); r = req(f, "look"); M.absorb(r)  # a step's reply still shows the OLD position
                if r.get("mode") != "explore" or r.get("prompt"): print("STOP mode", r.get("mode")); stop = True; break
                q0 = r["party"][0]; now = (q0["x"], q0["y"])
                if now == cur:  # minimap says '.', engine says no (NPC, flame, ledge): remember it as blocked
                    nb = (cur[0] + D[d][0], cur[1] + D[d][1]); M.G[nb] = "b"; blk.add(nb); print("  blocked", d, "at", cur); break
                cur = now
            M.save(); p = req(f, "look")["party"][0]; start = (p["x"], p["y"])
            if stop: break
        new = [k for k in M.E if k not in seen0]
        print("at", start, "new events:", [(k,) + tuple(M.E[k]) for k in new]); return
    tx, ty = int(sys.argv[1]), int(sys.argv[2]); go = "--go" in sys.argv
    avoid = {(x, y) for x, y, kind, h in M.E.values() if kind == "exit" or "plate" in (h or "")}  # plates are toggles
    # MM_AVOID="x,y;x,y": extra cells to keep off (s39: tomb door 1251 triggers one cell off its event spot)
    avoid |= {tuple(map(int, c.split(","))) for c in os.environ.get("MM_AVOID", "").split(";") if c}
    t0 = time.time(); blk = set()  # blocks seen this run (absorb() repaints them '.' from the minimap)
    for _plan in range(25):  # s27: replan in-run after a block (blocked marks are reset on load, so "rerun to replan" re-tried the same wall)
        prev = bfs(M, start, lambda c: (M.G.get(c) == "." and c not in avoid and c not in blk) or c == (tx, ty), lambda c: c == (tx, ty))
        if (tx, ty) not in prev: print("no path on the stitched map", start, "->", (tx, ty)); break
        path = trace(prev, (tx, ty))
        runs = []
        for d in path:
            if runs and runs[-1][0] == d: runs[-1][1] += 1
            else: runs.append([d, 1])
        print("path", ", ".join(f"{d} {n}" for d, n in runs))
        if not go: return
        replan = False
        for d in path:
            if time.time() - t0 > 100: print("timeout"); break
            b4 = req(f, "look")["party"][0]; b4 = (b4["x"], b4["y"])
            req(f, d); r = req(f, "look"); M.absorb(r)
            if r.get("mode") != "explore" or r.get("prompt"): print("STOP mode", r.get("mode"), "prompt", bool(r.get("prompt"))); break
            near = [e for e in r.get("events") or [] if e.get("kind_label") in ("Animal", "Monster") or "zombie" in (e.get("hint") or "")]
            near = [e for e in near if (e.get("dist") or 99) <= 7]
            if near and "--brave" not in sys.argv: print("STOP monster near:", [(e["id"], e.get("hint"), e.get("dir"), e.get("dist")) for e in near]); break
            q0 = r["party"][0]
            if (q0["x"], q0["y"]) == b4:
                M.G[(b4[0] + D[d][0], b4[1] + D[d][1])] = "b"; blk.add((b4[0] + D[d][0], b4[1] + D[d][1])); print("  blocked", d, "at", b4, "-> replan"); start = b4; replan = True; break
            if (q0["x"], q0["y"]) != (b4[0] + D[d][0], b4[1] + D[d][1]):
                start = (q0["x"], q0["y"]); print("  off-path at", start, "-> replan"); replan = True; break
        if not replan: break
    M.save()
    p = req(f, "look")["party"][0]; print("at", (p["x"], p["y"]))

main()
