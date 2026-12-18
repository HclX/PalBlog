import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import nogoto  # goto disabled, see nogoto.py
# frontier.py SCENE X Y : BFS over '.' cells of mm_<scene>.json from (X,Y); print cells with a neighbour missing from mm
import json, sys
from collections import deque
T=_o.path.dirname(_o.path.abspath(__file__)); sc,X,Y=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
G={tuple(map(int,k.split(","))):v for k,v in json.load(open(f"{T}/mm_{sc}.json")).items()}
bad=set()
for t in open(f"{T}/mm_bad.txt").read().split():
    if "," in t: bad.add(tuple(map(int,t.split(","))))
NB=((16,8),(16,-8),(-16,8),(-16,-8))
ok=lambda c: G.get(c) in (".","X") and c not in bad
s=(X,Y); seen={s}; q=deque([s]); fr=[]
while q:
    c=q.popleft()
    if any((c[0]+a,c[1]+b) not in G for a,b in NB): fr.append(c)
    for a,b in NB:
        n=(c[0]+a,c[1]+b)
        if n not in seen and ok(n): seen.add(n); q.append(n)
xs=[c[0] for c in seen]; ys=[c[1] for c in seen]
print(f"component {len(seen)} cells x{min(xs)}..{max(xs)} y{min(ys)}..{max(ys)}; frontier {len(fr)}")
# cluster frontier
fr.sort(); cl=[]
for c in fr:
    for k in cl:
        if any(abs(c[0]-d[0])<=48 and abs(c[1]-d[1])<=32 for d in k): k.append(c); break
    else: cl.append([c])
for k in sorted(cl,key=lambda k:-len(k))[:25]:
    print(len(k), k[0], k[-1])
