# uwalk.py SEEN.json GX GY [secs]: walk to (GX,GY) by Dijkstra on the 1-step grid: seen cells cost 1, unseen cells cost 4
# (so gaps between scout/dfs sets are bridged), every step taken for real; edges that did not move us are banned, re-plan each step.
# Why (s144): seenwalk2's 2-unit strides jam/NOPATH on unions of scout+dfs seen sets (holes and different lattices).
import json,sys,subprocess,re,time,heapq
T=__file__.rsplit('/',2)[0]+'/pal.py'
d=json.load(open(sys.argv[1])); cells=d if isinstance(d,list) else d.get('seen',d)
g=set(tuple(c) for c in cells); t=(int(sys.argv[2]),int(sys.argv[3])); lim=float(sys.argv[4]) if len(sys.argv)>4 else 600
xs=[c[0] for c in g]; ys=[c[1] for c in g]; BB=(min(xs)-64,min(ys)-64,max(xs)+64,max(ys)+64)
D={'ne':(16,-8),'nw':(-16,-8),'se':(16,8),'sw':(-16,8)}
def pal(*c): return subprocess.run(["python3","-I",T,*c],capture_output=True,text=True,timeout=120).stdout
def pos(o):
    m=re.findall(r"== (\w+) s(\d+)\S* .*?\((\d+),(\d+)\)",o); return (m[-1][0],int(m[-1][1]),int(m[-1][2]),int(m[-1][3])) if m else None
bad=set(); t0=time.time(); o=pal("look"); sc0=pos(o)[1]
while time.time()-t0<lim:
    mode,sc,x,y=pos(o)
    if sc!=sc0 or mode!="explore": print("STOP",mode,sc,x,y); break
    if abs(x-t[0])+abs(y-t[1])<=24: print("ARRIVED",x,y); break
    s=(x,y); g.add(s); dist={s:0}; prev={s:None}; h=[(0,s)]; goal=None
    while h:
        dd,c=heapq.heappop(h)
        if dd>dist[c]: continue
        if abs(c[0]-t[0])+abs(c[1]-t[1])<=24: goal=c; break
        for k,(dx,dy) in D.items():
            n=(c[0]+dx,c[1]+dy)
            if not (BB[0]<=n[0]<=BB[2] and BB[1]<=n[1]<=BB[3]) or (c,k) in bad: continue
            nd=dd+(1 if n in g else 4)
            if nd<dist.get(n,1e9): dist[n]=nd; prev[n]=(c,k); heapq.heappush(h,(nd,n))
    if goal is None: print("NOPATH from",s); break
    c=goal; path=[]
    while prev[c]: p,k=prev[c]; path.append(k); c=p
    path.reverse(); k=path[0]
    o=pal(f"{k} 1"); p=pos(o)
    if p and (p[2],p[3])==s: bad.add((s,k))
    elif p: g.add((p[2],p[3]))
print("END",pos(o))
