import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import nogoto  # goto disabled, see nogoto.py
# npcsweep.py: talk to every NPC within 3 steps (talk walks there; goto is disabled), print the lines with scene+tick; 'no' on choices, back out of shops.
# Why (s67): sweeping Capital NPCs for changed dialogue after the scent cutscene; one call per waypoint instead of 3 per NPC.
import json,socket,sys
SEEN=set(sys.argv[1:])
s=socket.create_connection(("127.0.0.1",9999),timeout=30);f=s.makefile("r",encoding="utf-8");f.readline()
def raw(c): s.sendall((c+"\n").encode()); return json.loads(f.readline())
r=raw("look")
for e in r["events"]:
    if e["kind"]!="npc" or e["id"] in map(int,SEEN) or e["dist"]>3: continue
    r2=raw("talk %d"%e["id"])  # no goto (nogoto.py): talk walks the last cells itself; last=None; n=0
    for i in range(8):
        r2=raw("look"); m=r2["mode"]; p=r2.get("prompt") or {}
        if m=="explore" and i>0: break
        t=(p.get("speaker") or "")+": "+(p.get("text") or "")
        if m=="choice": print("  s%s t%s [%d %s] %s CHOICE"%(r["scene"]["id"],r2["tick"],e["id"],e["hint"][:20],t)); raw("no"); continue
        if m=="ui_view" or m not in("dialog","explore"): print("  mode",m); raw("ui back"); break
        if t!=last: print("  s%s t%s [%d %s] %s"%(r["scene"]["id"],r2["tick"],e["id"],e["hint"][:20],t)); last=t
        raw("next")
