import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import nogoto  # goto disabled, see nogoto.py
# watch.py SECS [ID ...]: poll `look` and print moving events' positions when they change
# (default: every npc in view). Prints each id's x/y range at the end (add -v for every move).
import json,socket,sys,time
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import pauseguard  # HclX/RePal#53
s=socket.create_connection(("127.0.0.1",9999),timeout=30);f=s.makefile("r",encoding="utf-8")
def raw(c): s.sendall((c+"\n").encode()); return json.loads(f.readline())
V='-v' in sys.argv
ids={int(a) for a in sys.argv[2:] if a!='-v'}
box={}
t0=time.time();last={}
while time.time()-t0<float(sys.argv[1]):
    r=raw("look")
    for e in r.get('events') or []:
        if (ids and e['id'] in ids) or (not ids and e.get('kind')=='npc'):
            p=(e['x'],e['y'])
            b=box.setdefault(e['id'],[p[0],p[0],p[1],p[1]]); b[:]=[min(b[0],p[0]),max(b[1],p[0]),min(b[2],p[1]),max(b[3],p[1])]
            if V and last.get(e['id'])!=p: print(round(time.time()-t0,1),e['id'],p,flush=True)
            last[e['id']]=p
    time.sleep(0.25)
for i,b in sorted(box.items()): print(i,'x',b[0],'..',b[1],' y',b[2],'..',b[3],' last',last[i])
