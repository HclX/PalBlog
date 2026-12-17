import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import nogoto  # goto disabled, see nogoto.py
# hb.py PRI [LOW]: hand-battle loop. Focus fire by slot priority (e.g. 1,0,2), Li heals (296) the weakest ally under LOW HP, Ling'er (297) under LOW-60. 120 s cap.
# Why (s40): bt.py sent commands blind to whose turn it was (replies show the OLD state), so heals landed on the wrong hero; this reads `prompting` first.
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import pauseguard  # HclX/RePal#53
import json,socket,sys,time
s=socket.create_connection(("127.0.0.1",9999),timeout=60);f=s.makefile("r")
def raw(c): s.sendall((c+"\n").encode()); return json.loads(f.readline())
pri=[int(x) for x in sys.argv[1].split(",")]; LOW=int(sys.argv[2]) if len(sys.argv)>2 else 160
t0=time.time()
while time.time()-t0<120:
    r=raw("look"); b=r.get("battle") or {}
    if r.get("mode")!="battle": print("END",r.get("mode")); break
    p=b.get("prompting")
    if p is None: time.sleep(0.5); continue
    hs=b["heroes"]; es=[e for e in b["enemies"] if e["alive"]]
    alive=[h for h in hs if not h["ko"]]
    low=min(alive,key=lambda h:h["hp"]/h["max_hp"])
    if p==0 and low["hp"]<LOW and hs[0]["mp"]>=6: c=f"magic 296 {low['idx']}"
    elif p==1 and low["hp"]<LOW-60 and hs[1]["mp"]>=10: c=f"magic 297 {low['idx']}"
    else:
        tgt=next((x for x in pri if any(e["slot"]==x for e in es)),es[0]["slot"] if es else 0); c=f"attack {tgt}"
    raw(c); print(p,c," ".join(f"{h['hp']}/{h['mp']}" for h in hs),[e['name'] for e in es],flush=True); time.sleep(1.0)
