import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import nogoto  # goto disabled, see nogoto.py
# fb.py: boss fight with a focused policy, printed turn by turn. 100 s cap.
import json,socket,time
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import pauseguard  # HclX/RePal#53
s=socket.create_connection(('127.0.0.1',9999),timeout=30);f=s.makefile('r')
def raw(c): s.sendall((c+"\n").encode()); return json.loads(f.readline())
TAL=[3]; JEL=[0]  # set JEL=[1] only for a real boss (uses Mystic Lingzhi)
def pick(b):
    H=b.get('heroes') or []; h=next((x for x in H if x.get('idx')==b.get('prompting')),None)
    ens=[e for e in b.get('enemies') or [] if e.get('alive')]
    boss=next((e['slot'] for e in ens if 'Zhixiu' in (e.get('name') or '')), ens[0]['slot'] if ens else 0)
    alive=[x for x in H if not x.get('ko') and x['hp']>0]
    low=sorted([x for x in alive if x['hp']<x['max_hp']*0.6],key=lambda x:x['hp']/x['max_hp'])
    if not h: return f"attack {boss}"
    r=h.get('role_id')
    if r==1:
        if low and h['mp']>=10: return f"magic 297 {low[0]['idx']}"
        return f"magic 327 {boss}" if h['mp']>=8 else f"attack {boss}"
    if low and low[0]['hp']<low[0]['max_hp']*0.35 and TAL[0]>0: TAL[0]-=1; return f"use 61 {low[0]['idx']}"
    if r==0:
        if h['mp']<30 and JEL[0]>0: JEL[0]-=1; return f"use 107 {h['idx']}"
        return f"magic 349 {boss}" if h['mp']>=28 else f"attack {boss}"
    if r==2: return f"magic 340 {boss}" if h['mp']>=18 else f"attack {boss}"
    return f"attack {boss}"
r=raw('look'); t0=time.time(); n=0
while (r.get('mode')=='battle' or (r.get('mode')=='dialog' and (r.get('battle') or {}).get('active'))) and time.time()-t0<100:
    if r.get('mode')!='battle': print('  ',(r.get('prompt') or {}).get('text')); r=raw('next'); continue
    b=r.get('battle') or {}; act=pick(b)
    hp=' '.join(f"{p['name'].split()[0]}:{p['hp']}/{p['mp']}" for p in r['party'])
    r2=raw(act)
    if r2.get('error'): print('  err',act,r2['error'][:80]); r2=raw('attack')
    n+=1; print(f"T{n} {hp} n_en={len([e for e in b.get('enemies',[]) if e.get('alive')])} -> {act}",flush=True)
    r=r2; time.sleep(0.3)
print('END', r.get('mode'), (r.get('prompt') or {}).get('text'), [(p['name'],p['hp']) for p in r['party']])
