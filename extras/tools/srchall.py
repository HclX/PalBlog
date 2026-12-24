# srchall.py SEEN.json [EXIT_X,EXIT_Y ...] (LOG=file): DFS tour over seen cells with single steps; at every cell try each direction,
# and where the step is blocked (facing a wall/furniture) send `search`; log any reply with text/log. 20 min cap.
# Why (S134): PAL search looks at the cell you face; a blocked step turns you to face the obstacle.
import socket,json,sys,time
from collections import deque
s=socket.create_connection(('127.0.0.1',9999),timeout=30);f=s.makefile('rw');f.readline()
def q(c): f.write(c+'\n');f.flush();return json.loads(f.readline())
import os; L=open(os.environ.get('LOG','~/Projects/test/blog/srchall_log.txt'),'a')
def out(t): print(t,flush=True); L.write(t+'\n'); L.flush()
C=set(map(tuple,json.load(open(sys.argv[1]))))
EXITS={tuple(map(int,a.split(','))) for a in sys.argv[2:]}
D={'ne':(16,-8),'nw':(-16,-8),'se':(16,8),'sw':(-16,8)}
pos=lambda r:(r['party'][0]['x'],r['party'][0]['y'])
r=q('look'); sc=r['scene']['id']; t0=time.time(); done=set(); hits=0
def bfs(a,g):
    prev={a:None};dq=deque([a])
    while dq:
        c=dq.popleft()
        if c==g: break
        for k,(dx,dy) in D.items():
            n=(c[0]+dx,c[1]+dy)
            if n in C and n not in prev and n not in EXITS: prev[n]=(c,k);dq.append(n)
    if g not in prev: return None
    o=[];c=g
    while prev[c]: o.append(prev[c][1]);c=prev[c][0]
    return o[::-1]
def clear(r):
    while r['mode']=='dialog': r=q('next')
    return r
while time.time()-t0<1200:
    here=pos(r); C.add(here); todo=[c for c in C if c not in done and c not in EXITS]
    if not todo: break
    tgt=min(todo,key=lambda c:abs(c[0]-here[0])+2*abs(c[1]-here[1]))
    p=bfs(here,tgt)
    if p is None: done.add(tgt); continue
    for k in p:
        r=clear(q(k))
        if r['mode']!='explore' or r['scene']['id']!=sc: out(f'STOP mode={r["mode"]} scene={r["scene"]["id"]}'); sys.exit()
    here=pos(r); done.add(here)
    if here!=tgt: done.add(tgt); continue
    for k,(dx,dy) in D.items():
        if (here[0]+dx,here[1]+dy) in EXITS: continue
        r=q(k)
        if pos(r)!=here:
            r=clear(q({'ne':'sw','sw':'ne','nw':'se','se':'nw'}[k]))
            if pos(r)!=here: out(f'BACK FAILED {here} {k} -> {pos(r)}'); break
            continue
        r=q('search')
        txt=(r.get('prompt') or {}).get('page_text')
        if r['log'] or txt or r['mode']!='explore':
            hits+=1; out(f"s{sc} t{r['tick']} SEARCH at {here} facing {k}: mode={r['mode']} log={[str(x)[:100] for x in r['log'][:3]]} text={txt!r}")
        r=clear(r)
out(f'srchall: {len(done)} cells done of {len(C)}, hits={hits}, {int(time.time()-t0)}s, at {pos(r)}')
