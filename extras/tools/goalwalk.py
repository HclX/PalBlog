import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import nogoto  # goto disabled, see nogoto.py
# goalwalk.py X Y SCENE: goal-directed walk (unvisited cell nearest the goal first, backtrack via stack), single steps only, 105 s cap; stops on battle/dialog/scene change.
# BOX=x0,y0,x1,y1 keeps it inside a box, AVOID="x,y;x,y" keeps it off those exit cells (1 cell), CAP=seconds (s40: unboxed, it wandered over a cliff face the map marks walkable).
# Why (s39): mmpath had no stitched path on the s55 zigzag trail and the s70 cave; this got through with plain steps.
import json,socket,time,sys
import os as _o; sys.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import pauseguard
tx,ty,SC=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
s=socket.create_connection(("127.0.0.1",9999),timeout=30);f=s.makefile("rw");f.readline()
def q(c): f.write(c+"\n");f.flush();return json.loads(f.readline())
D={"sw":(-16,8),"nw":(-16,-8),"ne":(16,-8),"se":(16,8)}
t0=time.time(); seen=set(); stack=[]
BOX=[int(v) for v in _o.environ["BOX"].split(",")] if _o.environ.get("BOX") else None  # x0,y0,x1,y1
CAP=float(_o.environ.get("CAP","105"))
AV=[tuple(int(v) for v in c.split(",")) for c in _o.environ.get("AVOID","").split(";") if c]  # s42: exit spots to keep away from
AVR=int(_o.environ.get("AVR","1"))  # s137: avoid radius in cells; Dali door triggers are wider than 1 cell (walked into s207 houses 4 times)
def inbox(n):
    if any(abs(n[0]-a[0])<=16*AVR and abs(n[1]-a[1])<=8*AVR for a in AV): return False
    return not BOX or (BOX[0]<=n[0]<=BOX[2] and BOX[1]<=n[1]<=BOX[3])
def pos():
    r=q("look"); return r,(r["party"][0]["x"],r["party"][0]["y"])
while time.time()-t0<CAP:
    r,p=pos(); seen.add(p)
    if r["mode"]!="explore" or r["scene"]["id"]!=SC: print("STOP",r["mode"],r["scene"]); break
    if abs(p[0]-tx)<=32 and abs(p[1]-ty)<=24: print("near"); break
    w=r["walkable_dist"]; opts=[]
    for d,(dx,dy) in D.items():
        if w.get(d,0)>=1:
            n=(p[0]+dx,p[1]+dy)
            if n not in seen and inbox(n): opts.append((abs(n[0]-tx)+abs(n[1]-ty),d))
    if opts:
        d=min(opts)[1]; q(d+" 1"); r2,p2=pos()
        if p2!=p: stack.append(p); 
        else: seen.add((p[0]+D[d][0],p[1]+D[d][1]))
    else:
        if not stack: print("exhausted"); break
        b=stack.pop(); dx,dy=b[0]-p[0],b[1]-p[1]
        d=[k for k,v in D.items() if v==(dx,dy)]
        if d: q(d[0]+" 1")
        else: print("cannot backtrack",p,b); break
r,p=pos(); print(p,r["mode"],[(e['id'],e.get('hint'),e['x'],e['y']) for e in r['events']])
