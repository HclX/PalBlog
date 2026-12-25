# reroute.py BFS.json X Y OUT: write a routefollow route from (X,Y) to the nearest exit cell of a scout BFS (edges + exits).
# Why (s143): the snake in s231 knocks us off the scouted route; we re-plan from wherever we stand.
import json,sys
from collections import deque
d=json.load(open(sys.argv[1])); s=(int(sys.argv[2]),int(sys.argv[3]))
g={}
for a,dr,b in d['edges']: g.setdefault(tuple(a),[]).append((dr,tuple(b)))
ex={tuple(e[0]):e[1] for e in d['exits']}
prev={s:None}; q=deque([s]); goal=None
while q:
    c=q.popleft()
    if c in ex: goal=c; break
    for dr,n in g.get(c,[]):
        if n not in prev: prev[n]=(c,dr); q.append(n)
if goal is None: print("NOPATH"); sys.exit(1)
path=[]; c=goal
while prev[c]: p,dr=prev[c]; path.append((p,dr,c)); c=p
path.reverse()
with open(sys.argv[4],"w") as f:
    for p,dr,c in path: f.write(f"{p[0]},{p[1]} {dr} {c[0]},{c[1]}\n")
    f.write(f"{goal[0]},{goal[1]} {ex[goal]} EXIT\n")
print(len(path)+1,"steps to",goal)
