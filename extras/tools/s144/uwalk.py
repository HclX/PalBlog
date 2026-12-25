# uwalk.py SEEN.json GX GY [secs]: walk to (GX,GY) over seen cells with single steps, re-planning from the real position
# and banning edges that did not move us. Why (s144): seenwalk2's 2-unit strides jam/NOPATH on unions of scout+dfs seen sets.
import json,sys,subprocess,re,time
from collections import deque
T=__file__.rsplit('/',2)[0]+'/pal.py'
d=json.load(open(sys.argv[1])); cells=d if isinstance(d,list) else d.get('seen',d)
g=set(tuple(c) for c in cells); t=(int(sys.argv[2]),int(sys.argv[3])); lim=float(sys.argv[4]) if len(sys.argv)>4 else 600
B={'ne':(16,-8),'nw':(-16,-8),'se':(16,8),'sw':(-16,8)}
D={(k,m):(dx*m,dy*m) for k,(dx,dy) in B.items() for m in (1,2)}
def pal(*c): return subprocess.run(["python3","-I",T,*c],capture_output=True,text=True,timeout=120).stdout
def pos(o):
    m=re.findall(r"== (\w+) s(\d+)\S* .*?\((\d+),(\d+)\)",o); return (m[-1][0],int(m[-1][1]),int(m[-1][2]),int(m[-1][3])) if m else None
bad=set(); t0=time.time(); o=pal("look"); sc0=pos(o)[1]
if t not in g: t=min(g,key=lambda c:abs(c[0]-t[0])+abs(c[1]-t[1]))
while time.time()-t0<lim:
    mode,sc,x,y=pos(o)
    if sc!=sc0 or mode!="explore": print("STOP",mode,sc,x,y); break
    if (x,y)==t: print("ARRIVED",x,y); break
    s=(x,y); g.add(s); prev={s:None}; q=deque([s])
    while q:
        c=q.popleft()
        if c==t: break
        for k,(dx,dy) in D.items():
            n=(c[0]+dx,c[1]+dy)
            if n in g and n not in prev and (c,k) not in bad: prev[n]=(c,k); q.append(n)
    if t not in prev: print("NOPATH from",s); break
    c=t; path=[]
    while prev[c]: p,k=prev[c]; path.append(k); c=p
    path.reverse(); k=path[0]
    o=pal(f"{k[0]} {k[1]}"); p=pos(o)
    if p and (p[2],p[3])==s: bad.add((s,k))
print("END",pos(o))
