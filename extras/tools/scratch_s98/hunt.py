# hunt.py ID [ID...]: walk (single steps on stitched map) toward each monster's last-known spot; when visible, `talk ID`; fight via duo.py NOBUFF; stop on dialog/new mode
import json,subprocess,sys,time,os,socket
from collections import deque
T=os.path.expanduser("~/Projects/test/blog/tools"); SC="168"; t0=time.time()
NB={(16,8):'se',(16,-8):'ne',(-16,8):'sw',(-16,-8):'nw'}
def cmd(c):
    s=socket.create_connection(("127.0.0.1",9999),timeout=30);f=s.makefile("r");f.readline();s.sendall((c+"\n").encode());r=json.loads(f.readline());s.close();return r
def fight():
    o=subprocess.run(["python3","-I",T+"/duo.py"],env=dict(os.environ,NOBUFF="1",HEAL_PCT="0.45",LOGTAG="s98n",RESET="1"),capture_output=True,text=True,timeout=200).stdout
    for _ in range(6):
        r=cmd("look")
        if r["mode"]=="explore": break
        if r["mode"]=="battle": o+=subprocess.run(["python3","-I",T+"/duo.py"],env=dict(os.environ,NOBUFF="1",HEAL_PCT="0.45",LOGTAG="s98n"),capture_output=True,text=True,timeout=200).stdout
        else: cmd("next")
    return o.strip().splitlines()[-2:]
EV=json.load(open('/tmp/s98/ev_168.json'))
for tid in sys.argv[1:]:
    if time.time()-t0>900: print("TIMEOUT");break
    done=False
    for hop in range(40):
        r=cmd("look")
        if r["mode"]=="battle": print(tid,"BUMP FIGHT",fight()); continue
        if r["mode"]!="explore": print(tid,"MODE",r["mode"],json.dumps(r.get("log"))[:300]); sys.exit(0)
        if str(r["scene"]["id"])!=SC: print("SCENE",r["scene"]); sys.exit(0)
        a=(r["party"][0]["x"],r["party"][0]["y"])
        vis={str(e["id"]):e for e in r["events"]}
        for k,e in vis.items(): EV[k]=[e["kind"],e["x"],e["y"],e["hint"]]
        if tid in vis and vis[tid]["dist"]<=8:
            t=cmd("talk "+tid); time.sleep(0.5); r2=cmd("look")
            print(tid,vis[tid]["hint"],"talk ->",r2["mode"],(t.get("error") or "")[:80],json.dumps(r2.get("log"))[:200])
            if r2["mode"]=="battle": print(tid,"FIGHT",fight())
            elif r2["mode"]!="explore": print("STOP non-battle mode"); sys.exit(0)
            done=True;break
        G={tuple(map(int,k.split(','))):v for k,v in json.load(open('/tmp/s98/mm_168.json')).items()}
        for k,e in EV.items():
            if e[0]=='exit':
                for c in list(G):
                    if abs(c[0]-e[1])<=32 and abs(c[1]-e[2])<=24: G[c]='X'
        tx,ty=EV[tid][1],EV[tid][2]
        prev={a:None};q=deque([a]);best=a;bd=1e9
        while q:
            c=q.popleft(); dd=abs(c[0]-tx)+abs(c[1]-ty)*2
            if dd<bd: bd,best=dd,c
            for d in NB:
                n=(c[0]+d[0],c[1]+d[1])
                if G.get(n)=='.' and n not in prev: prev[n]=c;q.append(n)
        if best==a: print(tid,"not visible at its spot; vis:",list(vis)); break
        p=[];c=best
        while c: p.append(c);c=prev[c]
        p=p[::-1][:7];args=[]
        for u,v in zip(p,p[1:]): args+=[NB[(v[0]-u[0],v[1]-u[1])],"1"]
        subprocess.run(["python3","-I","/tmp/s98/st.py"]+args,env=dict(os.environ,SC=SC),capture_output=True,text=True,timeout=120)
    json.dump(EV,open('/tmp/s98/ev_168.json','w'))
r=cmd("look");print("end",r["party"][0]["x"],r["party"][0]["y"],[(p["hp"],p["mp"]) for p in r["party"]],int(time.time()-t0),"s")
