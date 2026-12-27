# sweep.py SEEN.json [secs]: visit waypoints spread over a seen set (one per 256x160 block, nearest-first) with uwalk and print
# every new event seen by `look -e`. Why (s144): finding a missing NPC (young Li) on a big map without walking it by hand.
import json,sys,subprocess,re,time
T=__file__.rsplit('/',2)[0]; P=T+'/pal.py'
c=[tuple(x) for x in json.load(open(sys.argv[1]))]; lim=float(sys.argv[2]) if len(sys.argv)>2 else 1500
blk={}
for x,y in c: blk.setdefault((x//256,y//160),[]).append((x,y))
wps=[min(v,key=lambda p:abs(p[0]-(k[0]*256+128))+abs(p[1]-(k[1]*160+80))) for k,v in blk.items()]
def pal(*a): return subprocess.run(["python3","-I",P,*a],capture_output=True,text=True,timeout=120).stdout
def pos(o): m=re.findall(r"\((\d+),(\d+)\)",o); return (int(m[-1][0]),int(m[-1][1])) if m else (0,0)
seen=set(); t0=time.time(); here=pos(pal("look"))
while wps and time.time()-t0<lim:
    wps.sort(key=lambda p:abs(p[0]-here[0])+abs(p[1]-here[1])); w=wps.pop(0)
    r=subprocess.run(["python3","-I",T+"/s144/uwalk.py",sys.argv[1],str(w[0]),str(w[1]),"120"],capture_output=True,text=True,timeout=200).stdout
    if "STOP" in r: print("STOP",r[-200:]); break
    o=pal("-e","look"); here=pos(o)
    for l in o.splitlines():
        if l.startswith("ev:"):
            for e in l[3:].split(";"):
                k=e.strip().split(":")[0]
                if k and k not in seen: seen.add(k); print("EV",here,e.strip(),flush=True)
print("left",len(wps),"at",here)
