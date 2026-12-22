# edgeprobe2.py SECS (scratch dir with seen_u.json, tested.json, bad.json): s104 edgeprobe that also fights (Li 345, heals 296 under 60%), waits out cutscene hops (wait 300), logs `JUMP cell dir -> dest` and never re-walks a hop edge (bad.json). Why: plain edgeprobe looped between hop pairs and stopped on every fight. BOX=x0,y0,x1,y1 limits targets. Seed seen_u.json with the current cell to flood-explore a new region.
# edgeprobe.py SECS (run in a scratch dir holding seen_u.json): TRYALL edge test over a seen-cell set. Why (s95): walkable_dist read 0 on steps that worked; testing every untested (cell,dir) with a real single step found 521 new 7F cells from the dead end (976,1464) se after 4 sessions stuck. Stops on battle (rc 2; fight with duo.py NOBUFF=1 and rerun), scene change (3), dialog (4).
# probe.py SECS [cells...]: TRYALL edge test over the seen set. Walks (BFS on seen, single-dir runs) to nearest cell with untested
# unseen-neighbour dirs, steps each for real, logs NEW cells (then steps back). Stops on battle (exit 2), scene change (3), dialog (4).
import json,socket,sys,time,collections,os
sys.path.insert(0,os.path.expanduser("~/Projects/test/blog/tools")); import nogoto, pauseguard
s=socket.create_connection(("127.0.0.1",9999),timeout=60);f=s.makefile("r");f.readline()
def q(c): s.sendall((c+"\n").encode()); return json.loads(f.readline())
D={'ne':(16,-8),'nw':(-16,-8),'se':(16,8),'sw':(-16,8)}; REV={'ne':'sw','sw':'ne','nw':'se','se':'nw'}
seen=set(map(tuple,json.load(open('seen_u.json'))))
TF='tested.json'; tested=set(tuple(map(tuple,[x]))[0] if False else (tuple(x[0]),x[1]) for x in (json.load(open(TF)) if os.path.exists(TF) else []))
BOX=[int(v) for v in os.environ['BOX'].split(',')] if os.environ.get('BOX') else None
def inbox(c): return not BOX or (BOX[0]<=c[0]<=BOX[2] and BOX[1]<=c[1]<=BOX[3])
def save(): json.dump([[list(c),d] for c,d in BAD],open('bad.json','w')); json.dump(sorted(seen),open('seen_u.json','w')); json.dump([[list(c),d] for c,d in tested],open(TF,'w'))
def look():
    r=q('look'); return r
def pos(r): return (r['party'][0]['x'],r['party'][0]['y'])
r=look(); scene=r['scene']['id']; t0=time.time(); T=float(sys.argv[1])
def fight():
    t=time.time()
    while time.time()-t<150:
        r=q('look'); m=r.get('mode')
        if m=='battle':
            h=r['party'][0]
            if h['hp']<h['max_hp']*0.6: q('magic 296 0'); time.sleep(1.2); continue
            al=[e['slot'] for e in r['battle']['enemies'] if e['alive']]
            if al: q('magic 345 %d'%al[0])
            time.sleep(1.2)
        elif m and 'battle' in m: q('next'); time.sleep(.5)
        else: break
    for _ in range(3):
        r=q('look')
        if r['party'][0]['hp']<r['party'][0]['max_hp']*0.7: q('magic 296 0')
def settle():
    for _ in range(40):
        r=look(); m=r.get('mode')
        if m=='explore': return r
        if m and 'battle' in m: fight()
        elif m=='cutscene': q('wait 300')
        else: q('next')
    return look()
def check(r):
    if r['scene']['id']!=scene: print('SCENE CHANGE',r['scene'],pos(r)); save(); sys.exit(3)
    if r.get('mode')!='explore' and 'battle' not in str(r.get('mode')):
        print('MODE',r.get('mode'),pos(r),(r.get('prompt') or {}).get('text','')[:200]); save(); sys.exit(2 if 'battle' in str(r.get('mode')) else 4)
JUMPS=[]; BAD=set((tuple(c),d) for c,d in json.load(open('bad.json'))) if os.path.exists('bad.json') else set()
def step(d):
    b=pos(look()); q(f'{d} 1'); r=settle(); check(r)
    if pos(r)!=b and pos(r)!=(b[0]+D[d][0],b[1]+D[d][1]): print('JUMP',b,d,'->',pos(r),flush=True); JUMPS.append((b,d,pos(r))); BAD.add((b,d))
    return r
def todo(c): return [d for d,(dx,dy) in D.items() if (c[0]+dx,c[1]+dy) not in seen and (c,d) not in tested]
while time.time()-t0<T:
    r=look(); check(r); p=pos(r); seen.add(p)
    prev={p:None}; dq=collections.deque([p]); tgt=None
    while dq:
        c=dq.popleft()
        if inbox(c) and todo(c): tgt=c; break
        for d,(dx,dy) in D.items():
            n=(c[0]+dx,c[1]+dy)
            if n in seen and n not in prev and (c,d) not in BAD: prev[n]=(c,d); dq.append(n)
    if not tgt: print('DONE no untested edges'); break
    path=[]; c=tgt
    while prev[c]: c,d=prev[c]; path.append(d)
    path.reverse(); ok=True
    for d in path:
        before=pos(look()); r=step(d)
        if pos(r)==before: print('walk blocked?',before,d); seen.discard((before[0]+D[d][0],before[1]+D[d][1])); ok=False; break
    if not ok: continue
    here=pos(look())
    if here!=tgt: continue
    for d in todo(tgt):
        r=step(d); np_=pos(r); tested.add((tgt,d))
        if JUMPS and JUMPS[-1][0]==tgt and JUMPS[-1][1]==d: break
        if np_!=tgt:
            print('NEW',tgt,d,'->',np_,'walk',r.get('walkable_dist'),flush=True); seen.add(np_)
            r=step(REV[d])
            if pos(r)!=tgt: print('could not step back, at',pos(r)); break
    save()
save(); print('time up' if time.time()-t0>=T else '', 'seen',len(seen),'tested',len(tested))
