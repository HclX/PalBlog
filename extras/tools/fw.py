import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import nogoto  # goto disabled, see nogoto.py
# fw.py: watched fight. Each turn: party HP/MP, chosen action, battle log lines. Stops at victory/dialog/choice. 100 s cap.
import json,socket,time,sys
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import pauseguard  # HclX/RePal#53
sys.argv=[sys.argv[0]]; sys.path.insert(0,__import__("os").path.dirname(__import__("os").path.abspath(__file__))); import pal
s=socket.create_connection(('127.0.0.1',9999),timeout=30);f=s.makefile('r')
def raw(c): s.sendall((c+"\n").encode()); return json.loads(f.readline())
r=raw('look'); t0=time.time(); n=0
while (r.get('mode')=='battle' or (r.get('mode')=='dialog' and (r.get('battle') or {}).get('active'))) and time.time()-t0<100:
    if r.get('mode')!='battle': print('  ',(r.get('prompt') or {}).get('text')); r=raw('next'); continue
    b=r.get('battle') or {}
    act=pal.choose(b, r.get("party"))  # s26: party carries poisons
    if act=='ITEMHEAL': act='item 金創藥'
    hp=' '.join(f"{p['name'].split()[0]}:{p['hp']}/{p['mp']}" for p in r['party'])
    en=[(e.get('name'),e.get('hp')) for e in b.get('enemies',[])]
    r2=raw(act); pal.rec(b, act, r2)
    if r2.get('error') and act.split()[0]=='item' and act.split()[1].isdigit(): pal.NOITEM.add(int(act.split()[1]))
    if r2.get('error'): r2=raw('attack')
    n+=1; print(f"T{n} {hp} vs {en} -> {act} | {' / '.join(str(l)[:80] for l in (r2.get('log') or []))[:300]}",flush=True)
    r=r2; time.sleep(0.3)
print('END', r.get('mode'), r.get('prompt'), [(p['name'],p['hp']) for p in r['party']])
