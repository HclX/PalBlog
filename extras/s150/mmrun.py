# mmrun.py SCENE X0 Y0 X1 Y1: BFS over mm_<scene>.json ('.'/'X'), print the path as direction runs (for wk.sh)
import json,sys
from collections import deque
sc,x0,y0,x1,y1=sys.argv[1],*map(int,sys.argv[2:6])
G={tuple(map(int,k.split(','))):v for k,v in json.load(open(f'~/Projects/test/blog/tools/mm_{sc}.json')).items()}
N={(16,8):'se',(16,-8):'ne',(-16,8):'sw',(-16,-8):'nw'}
import os
BL=set(tuple(e) for e in json.load(open('/tmp/blocked_%s.json'%sc))) if os.path.exists('/tmp/blocked_%s.json'%sc) else set()
s=(x0,y0);t=(x1,y1);par={s:None};q=deque([s])
while q:
    c=q.popleft()
    if c==t:break
    for d in N:
        n=(c[0]+d[0],c[1]+d[1])
        if n not in par and G.get(n) in ('.','X') and (c[0],c[1],d[0],d[1]) not in BL: par[n]=c;q.append(n)
if t not in par: print("no path"); sys.exit()
p=[];c=t
while c: p.append(c);c=par[c]
p=p[::-1];runs=[]
for a,b in zip(p,p[1:]):
    d=N[(b[0]-a[0],b[1]-a[1])]
    if runs and runs[-1][0]==d: runs[-1][1]+=1
    else: runs.append([d,1,a])
print(' '.join(f'"{r[0]} {r[1]}"' for r in runs)); print([tuple(r[2]) for r in runs])
