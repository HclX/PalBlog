import json,socket,subprocess,sys,time
sys.path.insert(0,'~/Projects/test/blog/tools')
mm=json.load(open('~/Projects/test/blog/tools/mm_165.json')); seen=set(map(tuple,json.load(open('~/Projects/test/blog/tools/maps/seen_165.json'))))
un={tuple(map(int,k.split(','))) for k,v in mm.items() if v=='.'}-seen
adj=[(32,0),(-32,0),(0,16),(0,-16),(16,8),(-16,8),(16,-8),(-16,-8)]
rem=set(un);big=set()
while rem:
    s=rem.pop();st=[s];c=[s]
    while st:
        a=st.pop()
        for dx,dy in adj:
            b=(a[0]+dx,a[1]+dy)
            if b in rem: rem.remove(b);st.append(b);c.append(b)
    if len(c)>=25: big|=set(c)
DN={(16,8):'se',(-16,8):'sw',(16,-8):'ne',(-16,-8):'nw'}
T=[]
for s in seen:
    if any(abs(s[0]-u[0])<=64 and abs(s[1]-u[1])<=32 for u in big):
        bl=[d for d in DN if (s[0]+d[0],s[1]+d[1]) not in seen]
        if bl: T.append((s,bl))
sock=socket.create_connection(("127.0.0.1",9999),timeout=60);f=sock.makefile("r",encoding="utf-8");f.readline()
def raw(c): sock.sendall((c+"\n").encode()); return json.loads(f.readline())
r=raw("look"); pos=(r["party"][0]["x"],r["party"][0]["y"])
done=set();t0=time.time();T0=float(sys.argv[1]);start=int(sys.argv[2]) if len(sys.argv)>2 else 0
todo=list(T)
cur=pos
order=[]
while todo:
    todo.sort(key=lambda t:abs(t[0][0]-cur[0])+2*abs(t[0][1]-cur[1]))
    t=todo.pop(0);order.append(t);cur=t[0]
for i,(s,bl) in enumerate(order):
    if i<start: continue
    if time.time()-t0>T0: print("TIMEOUT at",i);break
    out=subprocess.run(["python3","-I","~/Projects/test/blog/tools/nav.py",str(s[0]),str(s[1]),"90"],capture_output=True,text=True,env={"PAL_FIGHT":"1","PATH":"/usr/bin:/bin"},timeout=300).stdout
    r=raw("look");p=(r["party"][0]["x"],r["party"][0]["y"])
    s=p; bl=[d for d in DN if (s[0]+d[0],s[1]+d[1]) not in seen]
    sc=r["scene"]["id"]
    for d in bl:
        n=DN[d]; raw(n+" 1")
        r=raw("search")
        msg=(r.get("log") or [])+[str(r.get("prompt") or "")]
        if r["mode"]=="battle":
            subprocess.run(["python3","-I","~/Projects/test/blog/tools/pal.py","look"],capture_output=True,text=True,env={"PAL_FIGHT":"1","PATH":"/usr/bin:/bin"},timeout=500); continue
        if "empty chest" in json.dumps(msg):
            raw("next"); raw("close"); continue
        if r["scene"]["id"]!=sc or r["mode"]!="explore" or any(m for m in msg if m):
            print("HIT",i,s,n,r["mode"],r["scene"]["id"],msg,flush=True)
            sys.exit()
    print(i,s,"ok",int(time.time()-t0),flush=True) if i%10==0 else None
print("done");
