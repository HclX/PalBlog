# fw2.py: walk s145 to every cell never stood on (occluded '?' cells and cells only reachable through them); single steps, look after each;
# a failed step marks the cell '#'; absorbs minimap; stops on mode/scene change or new event
import json,time,os,socket
from collections import deque
SC=os.environ.get('SC','152'); FENCE=set(tuple(map(int,x.split(','))) for x in os.environ.get('FENCE','').split() if x); t0=time.time(); NB={(16,8):'se',(16,-8):'ne',(-16,8):'sw',(-16,-8):'nw'}
s=socket.create_connection(("127.0.0.1",9999),timeout=30);f=s.makefile("r");f.readline()
def q(c): s.sendall((c+"\n").encode()); return json.loads(f.readline())
FN='/tmp/s99/mm_'+SC+'.json'; G={tuple(map(int,k.split(','))):v for k,v in json.load(open(FN)).items()} if os.path.exists(FN) else {}
EV=json.load(open('/tmp/s99/ev_'+SC+'.json')) if os.path.exists('/tmp/s99/ev_'+SC+'.json') else {}; STOOD=set(map(tuple,json.load(open('/tmp/s99/stood_'+SC+'.json')))) if os.path.exists('/tmp/s99/stood_'+SC+'.json') else set()
def absorb(r):
    m=r.get("minimap") or {}; o=m.get("origin")
    for ri,row in enumerate(m.get("grid") or []):
        for i,ch in enumerate(row):
            if ch==" ": continue
            k=(o["x"]+i*16,o["y"]+ri*8); v="." if ch in ".E@" else ch
            if k not in G or (G[k]=='?' and v!='?'): G[k]=v
    new=[e for e in r.get("events") or [] if str(e["id"]) not in EV]
    for e in new: EV[str(e["id"])]=[e["kind"],e["x"],e["y"],e["hint"]]
    return new
def pos(r): return (r["party"][0]["x"],r["party"][0]["y"])
def walkable(c):
    if c in FENCE: return False
    return G.get(c) in ('.','?')
r=q("look"); absorb(r); STOOD.add(pos(r)); stop=False
while time.time()-t0<float(os.environ.get("SECS","500")) and not stop:
    a=pos(r); prev={a:None};qq=deque([a]);goal=None
    while qq:
        c=qq.popleft()
        if G.get(c)=='?' or (c!=a and c not in STOOD and any(G.get((c[0]+d[0],c[1]+d[1]),'U') in '?U' for d in NB)): goal=c;break
        for d in NB:
            n=(c[0]+d[0],c[1]+d[1])
            if walkable(n) and n not in prev: prev[n]=c;qq.append(n)
    if not goal: print("NO MORE TARGETS");break
    p=[];c=goal
    while c: p.append(c);c=prev[c]
    p=p[::-1]
    for u,v in zip(p,p[1:]):
        q(NB[(v[0]-u[0],v[1]-u[1])]+" 1"); r=q("look"); new=absorb(r)
        if r["mode"]!="explore" or str(r["scene"]["id"])!=SC: print("STOP",r["mode"],r["scene"]["id"],pos(r));stop=True;break
        if new: print("NEW EV",[(e["id"],e["kind"],e["x"],e["y"],e["hint"]) for e in new],"at",pos(r)); stop=True;break
        if pos(r)!=v: G[v]='#'; break
        STOOD.add(v); G[v]='.'
json.dump({"%d,%d"%k:v for k,v in G.items()},open(FN,'w')); json.dump(EV,open('/tmp/s99/ev_'+SC+'.json','w'))
json.dump(sorted(STOOD),open('/tmp/s99/stood_'+SC+'.json','w'))
print("end",pos(r),len(STOOD),"stood",sum(1 for v in G.values() if v=='?'),"? left",int(time.time()-t0),"s")
