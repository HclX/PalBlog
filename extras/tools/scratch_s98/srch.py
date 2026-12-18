# srch.py: visit cells next to occluded/pillar cells in s145; at each, face the pillar with a blocked step and `search`; stop on movement into new ground / mode change
import json,subprocess,sys,time,os,socket
from collections import deque
t0=time.time(); NB={(16,8):'se',(16,-8):'ne',(-16,8):'sw',(-16,-8):'nw'}; INV={v:k for k,v in NB.items()}
s=socket.create_connection(("127.0.0.1",9999),timeout=30);f=s.makefile("r");f.readline()
def q(c): s.sendall((c+"\n").encode()); return json.loads(f.readline())
G={tuple(map(int,k.split(','))):(v if v!='?' else '.') for k,v in json.load(open('/tmp/s98/mm_145.json')).items()}
for c in list(G):
    if abs(c[0]-512)<=32 and abs(c[1]-1184)<=24: G[c]='X'   # fence exit 2473
T=json.loads(sys.argv[1])  # [[x,y,dir],...]
def pos(r): return (r["party"][0]["x"],r["party"][0]["y"])
r=q("look"); done=set()
while T and time.time()-t0<float(os.environ.get("SECS","500")):
    a=pos(r)
    prev={a:None};qq=deque([a])
    while qq:
        c=qq.popleft()
        for d in NB:
            n=(c[0]+d[0],c[1]+d[1])
            if G.get(n)=='.' and n not in prev: prev[n]=c;qq.append(n)
    T=[t for t in T if (t[0],t[1]) in prev]
    if not T: break
    T.sort(key=lambda t:abs(t[0]-a[0])+2*abs(t[1]-a[1])); x,y,dr=T.pop(0)
    p=[];c=(x,y)
    while c: p.append(c);c=prev[c]
    p=p[::-1]; ok=True
    for u,v in zip(p,p[1:]):
        q(NB[(v[0]-u[0],v[1]-u[1])]+" 1"); r=q("look")
        if r["mode"]!="explore" or pos(r)!=v: print("WALK STOP",r["mode"],pos(r),"want",v); ok=False;break
    if not ok:
        if r["mode"]=="battle": print("battle; stopping"); break
        continue
    q(dr+" 1"); r=q("look")
    if pos(r)!=(x,y):
        print("MOVED", dr,"from",(x,y),"to",pos(r),r["mode"])
        if r["mode"]!="explore" or str(r["scene"]["id"])!="145": break
        G[pos(r)]='.'; back={'ne':'sw','sw':'ne','nw':'se','se':'nw'}[dr]; q(back+" 1"); r=q("look"); continue
    sr=q("search"); r=q("look")
    msg=(sr.get("error") or "")+" "+json.dumps(sr.get("log"))+" "+json.dumps(sr.get("notices"))
    print("search",(x,y),dr,r["mode"],msg[:160])
    if r["mode"]!="explore": print("MODE CHANGE; stop"); break
print("end",pos(r),r["mode"],int(time.time()-t0),"s left",len(T))
