import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import nogoto  # goto disabled, see nogoto.py
# ww.py DIR N : walk N single steps in DIR on one connection, looking after each; print deer/other events
import json,socket,sys,time
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import pauseguard  # HclX/RePal#53
s=socket.create_connection(("127.0.0.1",9999),timeout=30);f=s.makefile("r",encoding="utf-8")
def raw(c): s.sendall((c+"\n").encode()); return json.loads(f.readline())
t0=time.time()
for i in range(int(sys.argv[2])):
    if time.time()-t0>60: break
    raw(f"{sys.argv[1]} 1")
    for k in range(3):
        r=raw("look"); p=r['party'][0]
        ev=[(e['id'],e.get('hint'),e['x'],e['y']) for e in r.get('events') or [] if e['id']!=798]
        if ev: print(i,r["party"][0].get("x"),r.get("pos") or "",ev,flush=True)
        time.sleep(0.15)
r=raw("look"); print("end", r.get('scene',{}).get('id'), r.get('mode'))
