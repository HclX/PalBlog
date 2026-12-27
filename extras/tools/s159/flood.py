# safe flood explorer (S158): single-step DFS w/ backtrack; stops on any non-explore mode or scene change; fences exits
import socket,json,sys,time
s=socket.create_connection(("127.0.0.1",9999),timeout=60);f=s.makefile("r");f.readline()
def raw(c): s.sendall((c+"\n").encode()); return json.loads(f.readline())
V={'ne':(16,-8),'nw':(-16,-8),'se':(16,8),'sw':(-16,8)}; OPP={'ne':'sw','sw':'ne','nw':'se','se':'nw'}
pos=lambda r:(r['party'][0]['x'],r['party'][0]['y'])
r=raw("look"); sc=r['scene']['id']; T=float(sys.argv[1]) if len(sys.argv)>1 else 120
import os
AV=[tuple(map(int,c.split(','))) for c in os.environ.get('AVOID','').split(';') if c]
BX=[int(v) for v in os.environ.get('BOX','').split(',') if v]
walked={pos(r)}; evs={}; seen={pos(r)}; stack=[]; t0=time.time(); stop=None
def note(r):
    for e in r.get('events') or []:
        if e['id'] not in evs: evs[e['id']]=(e['kind'],e['x'],e['y'],e.get('hint','')); print("EV",e['id'],evs[e['id']],"seen from",pos(r),flush=True)
def bad(r): return r['scene']['id']!=sc or r.get('mode')!='explore'
note(r)
while time.time()-t0<T:
    p=pos(r); ex=[(v[1],v[2]) for v in evs.values() if v[0] in('exit','portal')]
    moved=False
    for d in V:
        q=(p[0]+V[d][0],p[1]+V[d][1])
        if q in seen or not r['walkable'].get(d): continue
        if q in AV or (BX and BX[0]<=q[0]<=BX[2] and BX[1]<=q[1]<=BX[3]) or any(abs(q[0]-a)<=72 and abs(q[1]-b)<=40 for a,b in ex): seen.add(q); continue
        r2=raw(f"{d} 1"); 
        if bad(r2): stop=(p,d,r2.get('mode'),r2['scene']); r=r2; break
        q2=pos(r2); seen.add(q2); seen.add(q); walked.add(q2); note(r2)
        if q2!=p: stack.append(OPP[d]); r=r2; moved=True; break
        r=r2
    if stop: break
    if not moved:
        if not stack: break
        d=stack.pop(); p=pos(r); q=(p[0]+V[d][0],p[1]+V[d][1]); r=raw(f"{d} 1")
        if bad(r): stop=('back',r.get('mode')); break
xs=[a for a,b in seen]; ys=[b for a,b in seen]
print("done" if not stack and not stop else "partial", len(seen), "x",min(xs),max(xs),"y",min(ys),max(ys),"stop",stop,"at",pos(r), "t",int(time.time()-t0))
fn=f"/tmp/s159/seen_{sc}.json"
try: old=set(map(tuple,json.load(open(fn))))
except Exception: old=set()
json.dump(sorted(old|walked),open(fn,"w"))
st=set(seen)
for y in range(min(ys),max(ys)+1,16):
  print("%4d "%y+"".join('#' if (x,y) in st or (x,y+8) in st else ' ' for x in range(min(xs),max(xs)+1,16)))
