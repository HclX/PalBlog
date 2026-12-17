import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import nogoto  # goto disabled, see nogoto.py
# hand-written boss policy (s38): one heal per target per round (Marching Pill = no MP), Five-Qi if 2+ low, AoE on adds, else attack the boss.
# Stops on any KO, non-battle, LIM actions, 200 s.
# Why (s38): bt.py needs one call per command; the Crimson Demon King fight ran ~40 hero turns. A fixed hand policy kept it watchable and cheap. Usage: boss_s38.py <actions> <marching pills> <spirit pills>
import json,socket,time,sys
s=socket.create_connection(("127.0.0.1",9999),timeout=30);f=s.makefile("r",encoding="utf-8");f.readline()
def raw(c): s.sendall((c+"\n").encode()); return json.loads(f.readline())
t0=time.time(); acts=0; LIM=int(sys.argv[1]) if len(sys.argv)>1 else 30; last=None; healed=set(); pills=int(sys.argv[2]) if len(sys.argv)>2 else 12; sp=int(sys.argv[3]) if len(sys.argv)>3 else 0; soup=6
while time.time()-t0<200 and acts<LIM:
    r=raw("look"); b=r.get("battle") or {}
    if r.get("mode")!="battle": print("END mode",r.get("mode")); break
    H=b["heroes"]; E=[e for e in b["enemies"] if e["alive"]]
    p=b.get("prompting")
    if p is None: raw("wait 20"); continue
    snap=tuple(h["hp"] for h in H)
    if snap!=last: last=snap; healed=set()
    me=H[p]; low=sorted([h for h in H if h["hp"]<0.5*h["max_hp"] and h["idx"] not in healed],key=lambda h:h["hp"]); adds=len(E)>1
    ko=[h for h in H if h["ko"] and h["idx"] not in healed]
    if all(h["ko"] for h in H): print("WIPE"); break
    if me["ko"]: raw("wait 10"); continue
    if ko and soup>0: c=f"item 97 {ko[0]['idx']}"; healed.add(ko[0]['idx']); soup-=1
    elif len(low)>=2 and p==1 and me["mp"]>=40: c="magic 300 0"; healed|={h["idx"] for h in H}
    elif low and pills>0: c=f"item 100 {low[0]['idx']}"; healed.add(low[0]['idx']); pills-=1
    elif low and me["mp"]>=18 and p in (0,2): c=f"magic 298 {low[0]['idx']}"; healed.add(low[0]['idx'])
    elif p==1 and me["mp"]<40 and sp>0: c="item 105 1"; sp-=1
    elif adds and p==1 and me["mp"]>=16: c="magic 328 0"
    elif adds and p==2 and me["mp"]>=25: c="magic 337 0"
    else: c=f"attack {(E[1] if adds else E[0])['slot']}"
    raw(c); acts+=1
    print(f"{me['name'][:4]}:{c} | "+" ".join(f"{h['name'][:3]}{h['hp']}/{h['mp']}" for h in H)+" | "+",".join(e['name'][:10] for e in E),flush=True)
    time.sleep(0.8)
