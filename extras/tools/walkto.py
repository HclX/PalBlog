# walkto.py x y [dir]: BFS over seen_u.json (no BAD edges), real single steps, then optional hop dir. s105
import json,socket,sys,collections,os,time
sys.path.insert(0,os.path.expanduser("~/Projects/test/blog/tools")); import nogoto
s=socket.create_connection(("127.0.0.1",9999),timeout=60);f=s.makefile("r");f.readline()
def q(c): s.sendall((c+"\n").encode()); return json.loads(f.readline())
D={'ne':(16,-8),'nw':(-16,-8),'se':(16,8),'sw':(-16,8)}
S=set(map(tuple,json.load(open('seen_u.json'))));B=set((tuple(x[0]),x[1]) for x in json.load(open('bad.json')))
def pos(r): return (r['party'][0]['x'],r['party'][0]['y'])
def fight():
    t=time.time()
    while time.time()-t<150:
        r=q('look'); m=r.get('mode')
        if m=='battle':
            h=r['party'][0]
            if h['hp']<h['max_hp']*0.5: q('use 292 0') if False else q('magic 296 0'); time.sleep(1.2); continue
            al=[e['slot'] for e in r['battle']['enemies'] if e['alive']]
            if al: q('magic 345 %d'%al[0])
            time.sleep(1.2)
        elif m and 'battle' in m: q('next'); time.sleep(.5)
        else: break
def settle():
    for _ in range(40):
        r=q('look'); m=r.get('mode')
        if m=='explore': return r
        if m and 'battle' in m: fight()
        elif m=='cutscene': q('wait 300')
        else: q('next')
    return q('look')
tx,ty=int(sys.argv[1]),int(sys.argv[2]); hop=sys.argv[3] if len(sys.argv)>3 else None
p=pos(q('look')); prev={p:None}; dq=collections.deque([p])
while dq:
    c=dq.popleft()
    if c==(tx,ty): break
    for d,(dx,dy) in D.items():
        n=(c[0]+dx,c[1]+dy)
        if n in S and n not in prev and (c,d) not in B: prev[n]=(c,d); dq.append(n)
if (tx,ty) not in prev: print('unreachable'); sys.exit(1)
path=[];c=(tx,ty)
while prev[c]: c,d=prev[c]; path.append(d)
path.reverse(); print(len(path),'steps')
for d in path:
    b=pos(q('look')); q(f'{d} 1'); r=settle()
    if pos(r)!=(b[0]+D[d][0],b[1]+D[d][1]): print('off path',b,d,pos(r)); sys.exit(2)
if hop:
    q(f'{hop} 1'); r=settle(); print('hop ->',pos(r),r['scene']['id'])
print('at',pos(q('look')))
