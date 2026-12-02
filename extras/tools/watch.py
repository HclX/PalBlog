# watch.py SECS [ID ...]: poll `look` and print moving events' positions when they change
# (default: every npc in view). Used to see where wandering NPCs go.
import json,socket,sys,time
s=socket.create_connection(("127.0.0.1",9999),timeout=30);f=s.makefile("r",encoding="utf-8")
def raw(c): s.sendall((c+"\n").encode()); return json.loads(f.readline())
ids={int(a) for a in sys.argv[2:]}
t0=time.time();last={}
while time.time()-t0<float(sys.argv[1]):
    r=raw("look")
    for e in r.get('events') or []:
        if (ids and e['id'] in ids) or (not ids and e.get('kind')=='npc'):
            p=(e['x'],e['y'])
            if last.get(e['id'])!=p: print(round(time.time()-t0,1),e['id'],p,flush=True); last[e['id']]=p
    time.sleep(0.25)
