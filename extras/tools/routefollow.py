# routefollow.py ROUTE GOAL LOG: follow a "from dir to [HOP]" route file one step at a time, checking the position after each step.
# Why (s119): the main agent scouted s185 in a copy and wrote 251 single steps; following them by hand costs ~250 tool calls.
# Stops on any off-route position. Run with PAL_FIGHT=1 so trash fights on the way are auto-fought. 15 min timeout.
import subprocess, re, sys, time
import os; T=os.path.join(os.path.dirname(os.path.abspath(__file__)),"pal.py")
LOG=open(sys.argv[3],"a")
route={}
for l in open(sys.argv[1]):
    if l.startswith("#") or not l.strip(): continue
    p=l.split(); route[p[0]]=(p[1],p[2],len(p)>3)
def pal(*c):
    return subprocess.run(["python3","-I",T,*c],capture_output=True,text=True,timeout=120).stdout
def pos(o):
    m=re.findall(r"== explore s(\d+)\S* .*?\((\d+),(\d+)\)",o)
    return (m[-1][1]+","+m[-1][2]) if m else None
t0=time.time()
o=pal("look"); p=pos(o)
while time.time()-t0<900:
    if p==sys.argv[2]: print("ARRIVED"); break
    if p not in route: print("OFFROUTE",p,o[-600:]); break
    d,to,hop=route[p]
    o=pal(f"{d} 1") if not hop else pal(f"{d} 1","wait 700","look")
    np=pos(o)
    if np is None: o2=pal("look"); np=pos(o2); o+= "\n"+o2
    LOG.write(f"({p}) -> {d} 1{' HOP' if hop else ''} -> ({np}) exp {to}\n"); LOG.flush()
    if "battle" in o.lower() or "★" in o or "ALERT" in o: print("EVT",p,"->",np, "\n".join(x for x in o.splitlines() if "battle" in x.lower() or "★" in x or "ALERT" in x or "Victory" in x)[:400])
    if np!=to: print("MISMATCH",p,d,"->",np,"exp",to)
    p=np
print("END",p)
