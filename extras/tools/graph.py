#!/usr/bin/env python3
"""Scene graph built by track.py (maps/graph.json).
  graph.py                 all scenes: exits seen, where each leads ('?' = never taken: unexplored!)
  graph.py <scene>         one scene
  graph.py path <A> <B>    shortest exit route between scenes (BFS over taken exits)
  graph.py note <scene> <text...>   attach a note (e.g. 'chamber: 676 side and 677 side not joined')"""
import json, sys
from collections import deque
P = __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.realpath(__file__)), "maps", "graph.json")  # no home path: repo is public
g = json.load(open(P)); g.setdefault("notes", {})
def show(s):
    s = str(s); print(f"s{s} {g['names'].get(s, '?')}")
    taken = {k.split(":", 1)[1]: v for k, v in g["edges"].items() if k.split(":")[0] == s}
    for eid, (x, y) in sorted(g["exits"].get(s, {}).items(), key=lambda kv: int(kv[0])):
        v = taken.pop(eid, None)
        print(f"  exit {eid:>4} @({x},{y}) -> " + (f"s{v['to']} {v['to_name']} ({v['x']},{v['y']})" if v else "?  UNEXPLORED"))
    for eid, v in taken.items(): print(f"  {eid} -> s{v['to']} {v['to_name']} ({v['x']},{v['y']})")
    for n in g["notes"].get(s, []): print(f"  note: {n}")
a = sys.argv[1:]
if not a:
    for s in sorted(set(g["names"]) | set(g["exits"]), key=int): show(s)
elif a[0] == "path":
    A, B = a[1], a[2]; prev = {A: None}; q = deque([A])
    while q:
        c = q.popleft()
        for k, v in g["edges"].items():
            s, eid = k.split(":", 1); t = str(v["to"])
            if s == c and t not in prev: prev[t] = (c, eid); q.append(t)
    if B not in prev: print("no known route (unexplored exits may lead there)")
    else:
        out = []; c = B
        while prev[c]: s, eid = prev[c]; out.append(f"s{s} --{eid}--> s{c}"); c = s
        print("\n".join(reversed(out)))
elif a[0] == "note":
    g["notes"].setdefault(a[1], []).append(" ".join(a[2:])); json.dump(g, open(P, "w"), ensure_ascii=False, indent=0); show(a[1])
else: show(a[0])
