import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import nogoto  # goto disabled, see nogoto.py
import json, socket, sys, os, time, random
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import pauseguard  # HclX/RePal#53
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pal
# go.py X Y [timeout]: engine click-walk toward far world target, clamped to viewport each hop
# DISABLED 2026-12-16: it is engine goto all the way (see nogoto.py). Use nav.py / goalwalk.py.
sys.exit('go.py is disabled: it only works through engine goto (see nogoto.py); use nav.py or goalwalk.py')
X, Y = int(sys.argv[1]), int(sys.argv[2]); T = float(sys.argv[3]) if len(sys.argv) > 3 else 120
sock = socket.create_connection(("127.0.0.1", 9999), timeout=120); f = sock.makefile("r", encoding="utf-8"); f.readline()
def raw(c): sock.sendall((c + "\n").encode()); return json.loads(f.readline())
def send(c): return pal.paced(raw, c)
t0 = time.time(); r = raw("look"); sc = r["scene"]["id"]; hops = 0; fails = 0
while time.time() - t0 < T:
    while r.get("mode") != "explore" and time.time() - t0 < T:
        r = pal.fight(send, r, auto=True) if r.get("mode") in ("battle", "battle_victory", "dialog") else raw("wait 30")
    if r["scene"]["id"] != sc: break
    p = (r["party"][0]["x"], r["party"][0]["y"])
    if abs(p[0]-X) + abs(p[1]-Y) <= 24: break
    c = r["view"]["camera"]; m = 20
    tx = min(max(X, c["x"]+m), c["x"]+c["w"]-m); ty = min(max(Y, c["y"]+m), c["y"]+c["h"]-m)
    if fails:  # jitter toward target when blocked
        tx += random.randint(-80, 80); ty += random.randint(-50, 50)
        tx = min(max(tx, c["x"]+m), c["x"]+c["w"]-m); ty = min(max(ty, c["y"]+m), c["y"]+c["h"]-m)
    r = raw(f"goto {tx} {ty}"); hops += 1
    q = (r["party"][0]["x"], r["party"][0]["y"])
    fails = fails + 1 if (q == p and r.get("mode") == "explore") else 0
    if fails > 25: print("stuck"); break
r = raw("look") if r.get("mode") == "explore" else r
print(f"go: hops={hops} t={time.time()-t0:.0f}s at {r['scene']['name']} ({r['party'][0]['x']},{r['party'][0]['y']}) mode={r['mode']} err={(r.get('error') or '')[:80]}")
