# walk to a target cell through cells already walked (seen_<scene>.json from flood.py), using direction steps only
import socket,json,sys,collections,glob
s=socket.create_connection(("127.0.0.1",9999),timeout=60);f=s.makefile("r");f.readline()
def raw(c): s.sendall((c+"\n").encode()); return json.loads(f.readline())
V={'ne':(16,-8),'nw':(-16,-8),'se':(16,8),'sw':(-16,8)}
r=raw("look"); sc=r['scene']['id']; p=(r['party'][0]['x'],r['party'][0]['y'])
seen=set()
for fn in glob.glob(f"/tmp/s15[89]/seen_{sc}.json"): seen|=set(map(tuple,json.load(open(fn))))
seen.add(p); tx,ty=map(int,sys.argv[1].split(','))
prev={p:None}; q=collections.deque([p])
while q:
    c=q.popleft()
    if c==(tx,ty): break
    for d,(dx,dy) in V.items():
        n=(c[0]+dx,c[1]+dy)
        if n in seen and n not in prev: prev[n]=(c,d); q.append(n)
if (tx,ty) not in prev: print("no path"); sys.exit(1)
path=[]; c=(tx,ty)
while prev[c]: c,d=prev[c][0],prev[c][1]; path.append(d)
path.reverse(); runs=[]
for d in path:
    if runs and runs[-1][0]==d: runs[-1][1]+=1
    else: runs.append([d,1])
for d,n in runs:
    r=raw(f"{d} {n}")
    if r['scene']['id']!=sc or r.get('mode')!='explore': print("stopped",d,n,r.get('mode'),r['scene']); break
print("at",r['party'][0]['x'],r['party'][0]['y'],r.get('mode'),r['scene']['id'],"walk",r.get('walkable_dist'))
