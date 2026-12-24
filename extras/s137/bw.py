# bw.py X Y SEENFILE...: BFS over cells I already walked (dfs seen files), then walk it step by step (fight+heal on battles, re-plan from new spot). 110 s cap.
import json,socket,sys,time,subprocess
from collections import deque
T='~/Projects/test/blog/tools'
tx,ty=int(sys.argv[1]),int(sys.argv[2]); C=set()
for fn in sys.argv[3:]: C|=set(tuple(p) for p in json.load(open(fn)))
D={"sw":(-16,8),"nw":(-16,-8),"ne":(16,-8),"se":(16,8)}
s=socket.create_connection(("127.0.0.1",9999),timeout=30);f=s.makefile("r");f.readline()
def q(c): s.sendall((c+"\n").encode()); return json.loads(f.readline())
def P(r): return (r['party'][0]['x'],r['party'][0]['y'])
def plan(a):
    C.add(a); prev={a:None}; dq=deque([a]); goal=min(C,key=lambda c:abs(c[0]-tx)+abs(c[1]-ty))
    while dq:
        c=dq.popleft()
        if c==goal: break
        for d,(dx,dy) in D.items():
            for k in (1,2):
                n=(c[0]+dx*k,c[1]+dy*k)
                if n in C and n not in prev: prev[n]=(c,d,k); dq.append(n)
    if goal not in prev: return None
    path=[]; c=goal
    while prev[c]: c0,d,k=prev[c]; path.append((d,k)); c=c0
    return path[::-1]
r=q('look'); sc=r['scene']['id']; t0=time.time()
while time.time()-t0<110:
    p=P(r); path=plan(p)
    if not path: print('at goal/no path',p); break
    d,k=path[0]; r=q(f"{d} {k}")
    if r['mode']=='battle' or (r.get('battle') or {}).get('active'):
        o=subprocess.run(['timeout','110','python3','-I',T+'/fw.py'],capture_output=True,text=True).stdout
        print('  fight:',[l[:90] for l in o.splitlines() if 'END' in l or 'NEW' in l][-1:])
        q('next'); subprocess.run(['timeout','60','python3','-I',T+'/heal.py'],capture_output=True); r=q('look')
    if r['mode']!='explore' or r['scene']['id']!=sc: print('STOP',r['mode'],r['scene']); break
    if P(r)==p: C.discard((p[0]+D[d][0]*k,p[1]+D[d][1]*k)); print('blocked',p,d,k)
print('now',P(r),r.get('walkable_dist'))
