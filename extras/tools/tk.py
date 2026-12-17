import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import nogoto  # goto disabled, see nogoto.py
# tk.py "cmd" [N]: send a raw command (talk/use/step), then pace dialogue line by line (1.5 s), print every line + choices
import json,socket,sys,time
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import pauseguard  # HclX/RePal#53
s=socket.create_connection(("127.0.0.1",9999),timeout=30);f=s.makefile("r",encoding="utf-8")
def raw(c): s.sendall((c+"\n").encode()); return json.loads(f.readline())
r=raw(sys.argv[1])
if r.get("mode")!="dialog" and sys.argv[1].startswith("talk"): time.sleep(0.5); r=raw(sys.argv[1])
N=int(sys.argv[2]) if len(sys.argv)>2 else 40
for i in range(N):
    p=r.get('prompt') or {}
    if r.get('mode') in ('battle_victory','victory'): time.sleep(0.5); r=raw('next'); continue
    if r.get('mode')!='dialog': print('mode',r.get('mode'),p.get('choices') or '', (r.get('scene') or {}).get('name','') if isinstance(r.get('scene'),dict) else ''); break
    print(f"{p.get('speaker') or ''}: {p.get('text')}", flush=True)
    if p.get('choices'): print('CHOICES',p.get('choices')); break
    time.sleep(1.5); r=raw("next")
