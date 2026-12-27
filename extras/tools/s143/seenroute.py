# seenroute.py SEEN.json X Y GX GY OUT: BFS over a dfs seen_<scene>.json (cells, diagonal 16x8 steps) -> routefollow route file.
# Why (s143): to walk back to a far corner of an explored map without goto.
import json,sys
from collections import deque
d=json.load(open(sys.argv[1])); cells=d if isinstance(d,list) else d.get('seen',d)
g=set(tuple(c) if not isinstance(c,str) else tuple(map(int,c.split(','))) for c in cells)
D={'ne':(16,-8),'nw':(-16,-8),'se':(16,8),'sw':(-16,8)}
s=(int(sys.argv[2]),int(sys.argv[3])); t=(int(sys.argv[4]),int(sys.argv[5]))
for (x,y) in list(g):
    for dx,dy in D.values():
        if (x+2*dx,y+2*dy) in g: g.add((x+dx,y+dy))  # dfs walks 2-unit strides: add midpoints
g.add(s); prev={s:None}; q=deque([s])
while q:
    c=q.popleft()
    if c==t: break
    for k,(dx,dy) in D.items():
        n=(c[0]+dx,c[1]+dy)
        if n in g and n not in prev: prev[n]=(c,k); q.append(n)
if t not in prev: print("NOPATH"); sys.exit(1)
path=[]; c=t
while prev[c]: p,k=prev[c]; path.append((p,k,c)); c=p
path.reverse()
open(sys.argv[6],"w").write("".join(f"{p[0]},{p[1]} {k} {c[0]},{c[1]}\n" for p,k,c in path)); print(len(path),"steps")
