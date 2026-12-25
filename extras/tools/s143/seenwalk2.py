# seenwalk2.py SEEN.json GX GY: walk to (GX,GY) over dfs seen cells using the dfs 2-unit strides ("d 2"), re-planning from the real
# position after every step. Why (s143): midpoints of dfs strides are not always walkable, so single-step routes over seen cells jam.
import json,sys,subprocess,re,time
from collections import deque
T=__file__.rsplit('/',2)[0]+'/pal.py'
d=json.load(open(sys.argv[1])); cells=d if isinstance(d,list) else d.get('seen',d)
g=set(tuple(c) for c in cells); t=(int(sys.argv[2]),int(sys.argv[3]))
D={(k,m):(dx*m,dy*m) for k,(dx,dy) in {'ne':(16,-8),'nw':(-16,-8),'se':(16,8),'sw':(-16,8)}.items() for m in (1,2)}
def pal(*c): return subprocess.run(["python3","-I",T,*c],capture_output=True,text=True,timeout=120).stdout
SC=re.search(r"seen_(\d+)",sys.argv[1]).group(1)  # guard: stop if we are not in the seen file's scene
def pos(o):
    m=re.findall(r"== (\w+) s(\d+)\S* .*?\((\d+),(\d+)\)",o)
    if m and m[-1][1]!=SC: return ("scene"+m[-1][1],0,0)
    return (m[-1][0],int(m[-1][2]),int(m[-1][3])) if m else None
t0=time.time(); o=pal("look")
while time.time()-t0<600:
    mode,x,y=pos(o)
    if mode!="explore": print("MODE",mode,o[-300:]); break
    if (x,y)==t: print("ARRIVED"); break
    s=(x,y); 
    if s not in g:  # snap: nearest seen cell
        s2=min(g,key=lambda c:abs(c[0]-x)+abs(c[1]-y)); print("offlattice",s,"->",s2)
    else: s2=s
    prev={s2:None}; q=deque([s2])
    while q:
        c=q.popleft()
        if c==t: break
        for k,(dx,dy) in D.items():
            n=(c[0]+dx,c[1]+dy)
            if n in g and n not in prev: prev[n]=(c,k); q.append(n)
    if t not in prev: print("NOPATH"); break
    c=t; first=None
    while prev[c]: first=prev[c][1]; c=prev[c][0]
    o=pal(f"{first[0]} {first[1]}" if s==s2 else f"{first[0]} 1","look")
    if "battle" in o.lower() and "== battle" in o:  # fight trash with fw.py, then continue (s143: bees on s250 every few steps)
        D0=__file__.rsplit('/',2)[0]
        subprocess.run(["python3","-I",D0+"/fw.py"],capture_output=True,timeout=150); pal("next"); subprocess.run(["python3","-I",D0+"/heal.py"],capture_output=True,timeout=90); o=pal("look"); print("fought")
print("END",pos(o))
