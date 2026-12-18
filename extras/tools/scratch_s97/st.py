# st.py DIR N [DIR N ...]: single real steps, look after each; stitch minimap to mm.json; stop on battle/dialog/new event/no move
import json,socket,sys,os
s=socket.create_connection(("127.0.0.1",9999),timeout=30);f=s.makefile("r",encoding="utf-8");f.readline()
def raw(c): s.sendall((c+"\n").encode()); return json.loads(f.readline())
SC=os.environ.get("SC","168"); FN="/tmp/s97/mm_%s.json"%SC; G=json.load(open(FN)) if os.path.exists(FN) else {}
EVF="/tmp/s97/ev_%s.json"%SC; EV=json.load(open(EVF)) if os.path.exists(EVF) else {}
def absorb(r):
    m=r.get("minimap") or {}; o=m.get("origin")
    if o:
        for ri,row in enumerate(m.get("grid") or []):
            for i,ch in enumerate(row):
                if ch==" ": continue
                k="%d,%d"%(o["x"]+i*16,o["y"]+ri*8)
                v="." if ch in ".E@" else ch
                if v=="." or k not in G or G[k] not in ".>": G[k]=v
    new=[]
    for e in r.get("events") or []:
        k=str(e["id"])
        if k not in EV: EV[k]=[e.get("kind"),e.get("x"),e.get("y"),e.get("hint")]; new.append(k)
    return new
def pos(r): p=r.get("player") or r.get("party",{}); return r
args=sys.argv[1:]; r=raw("look"); absorb(r)
def xy(r):
    t=json.dumps(r.get("player") or {}); return t
stop=False
for i in range(0,len(args),2):
    d,n=args[i],int(args[i+1])
    for _ in range(n):
        p0=r["party"][0]["x"],r["party"][0]["y"]
        raw("%s 1"%d); r=raw("look"); new=absorb(r)
        p1=r["party"][0]["x"],r["party"][0]["y"]
        if r["mode"]!="explore": print("MODE",r["mode"],"s%s"%r["scene"]["id"],p1); stop=True;break
        if new: print("NEW EVENTS",[(k,EV[k]) for k in new]); 
        if p0==p1: print("blocked",d,p1); break
    if stop: break
json.dump(G,open(FN,"w")); json.dump(EV,open(EVF,"w"))
print("at s%s"%r["scene"]["id"],r["party"][0]["x"],r["party"][0]["y"],r["mode"])
