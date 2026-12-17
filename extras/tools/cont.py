import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import nogoto  # goto disabled, see nogoto.py
# cont.py N: advance dialogue N times (1.5 s apart), printing each line; stops when not in dialog
import json,socket,sys,time
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import pauseguard  # HclX/RePal#53
s=socket.create_connection(("127.0.0.1",9999),timeout=30);f=s.makefile("r",encoding="utf-8")
def raw(c): s.sendall((c+"\n").encode()); return json.loads(f.readline())
r=raw("look")
for i in range(int(sys.argv[1])):
    p=r.get('prompt') or {}
    if r.get('mode')!='dialog': print('mode',r.get('mode'), p.get('choices')); break
    print(f"s{r['scene']['id']} t{r.get('tick')} {p.get('speaker') or ''}: {p.get('text')}", flush=True)
    time.sleep(float(_o.environ.get("CONT_SLEEP","1.5"))); r=raw("next")
