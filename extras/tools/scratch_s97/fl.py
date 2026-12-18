# fl.py ITER SECS: nearest-frontier walk via st.py single steps; fights via duo.py NOBUFF; stop on new event/scene change
import json,subprocess,sys,time,os,socket
from collections import deque
T="~/Projects/test/blog/tools"; SC=os.environ.get("SC","168"); t0=time.time()
def look():
    s=socket.create_connection(("127.0.0.1",9999),timeout=30);f=s.makefile("r");f.readline();s.sendall(b"look\n");r=json.loads(f.readline());s.close();return r
NB=((16,8),(16,-8),(-16,8),(-16,-8)); D={(16,8):'se',(16,-8):'ne',(-16,8):'sw',(-16,-8):'nw'}
BAD=set()
for it in range(int(sys.argv[1])):
    if time.time()-t0>float(sys.argv[2]): print("TIMEOUT");break
    r=look()
    if r["mode"]=="battle":
        o=subprocess.run(["python3","-I",T+"/duo.py"],env=dict(os.environ,NOBUFF="1",HEAL_PCT="0.45",LOGTAG="s97n"),capture_output=True,text=True,timeout=150).stdout
        print("FIGHT", o.strip().splitlines()[-1:] ); continue
    if r["mode"]=="battle_victory":
        s=socket.create_connection(("127.0.0.1",9999));f=s.makefile("r");f.readline();s.sendall(b"next\n");f.readline();s.close();continue
    if r["mode"]!="explore": print("MODE",r["mode"]);break
    if str(r["scene"]["id"])!=SC: print("SCENE",r["scene"]);break
    a=(r["party"][0]["x"],r["party"][0]["y"])
    G={tuple(map(int,k.split(','))):v for k,v in json.load(open('/tmp/s97/mm_%s.json'%SC)).items()}
    EV=json.load(open('/tmp/s97/ev_%s.json'%SC)) if os.path.exists('/tmp/s97/ev_%s.json'%SC) else {}
    for k,e in EV.items():
        if e[0]=='exit':
            for c in list(G):
                if abs(c[0]-e[1])<=32 and abs(c[1]-e[2])<=24: G[c]='X'
    TG=tuple(map(int,os.environ['TARGET'].split(','))) if os.environ.get('TARGET') else None
    if TG and a==TG: print('REACHED');break
    prev={a:None};q=deque([a]);goal=None
    while q:
        c=q.popleft()
        if TG and c==TG: goal=c;break
        if not TG and c!=a and c not in BAD and any((c[0]+dx,c[1]+dy) not in G for dx,dy in NB): goal=c;break
        for d in NB:
            n=(c[0]+d[0],c[1]+d[1])
            if G.get(n)=='.' and n not in prev: prev[n]=c;q.append(n)
    if not goal: print("NO FRONTIER");break
    p=[];c=goal
    while c: p.append(c);c=prev[c]
    p=p[::-1];args=[]
    for u,v in zip(p,p[1:]): args+=[D[(v[0]-u[0],v[1]-u[1])],"1"]
    o=subprocess.run(["python3","-I","/tmp/s97/st.py"]+args,env=dict(os.environ,SC=SC),capture_output=True,text=True,timeout=120).stdout
    last=o.strip().splitlines()
    if "NEW EVENTS" in o: print([l for l in last if "NEW" in l]); 
    if "blocked" in o: BAD.add(goal)
    r2=look(); b=(r2["party"][0]["x"],r2["party"][0]["y"])
    if b==a and r2["mode"]=="explore": BAD.add(goal)
    imp=[l for l in last if "NEW" in l and ("exit" in l or not any(w in l for w in ("blood puddle","blue flame","headless monster","black bat","blue rounded blob","pale zombie")))]
    if imp: print("IMPORTANT",imp,"at",b);break
print("end at",look()["party"][0]["x"],look()["party"][0]["y"], "iters",it, "t",int(time.time()-t0))
