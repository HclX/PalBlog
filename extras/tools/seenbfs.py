# seenbfs.py x0 y0 x1 y1: run in the scratchpad; BFS over the union of dfs*/seen_<scene 59>.json cells, prints route.py args.
# Why (s35): after many boxed dfs sweeps, routing by hand over the known cells cost several calls per walk; cells keep (x/16+y/8) parity.
import json,glob,sys
from collections import deque
S=set()
for f in glob.glob('dfs*/seen_59.json'): S|=set(map(tuple,json.load(open(f))))
D={'ne':(16,-8),'nw':(-16,-8),'se':(16,8),'sw':(-16,8)}
a=tuple(map(int,sys.argv[1:3])); b=tuple(map(int,sys.argv[3:5]))
prev={a:None}; q=deque([a])
while q:
  p=q.popleft()
  if p==b: break
  for d,(dx,dy) in D.items():
    n=(p[0]+dx,p[1]+dy)
    if n in S and n not in prev: prev[n]=(p,d); q.append(n)
if b not in prev: print('no path'); sys.exit()
path=[];p=b
while prev[p]: p,d=prev[p]; path.append(d)
path.reverse(); out=[]
for d in path:
  if out and out[-1][0]==d: out[-1][1]+=1
  else: out.append([d,1])
print(len(path),' '.join(f'"{d} {n}"' for d,n in out))
