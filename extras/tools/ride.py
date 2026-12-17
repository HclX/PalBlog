import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import nogoto  # goto disabled, see nogoto.py
import json, socket, sys, time
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import pauseguard  # HclX/RePal#53
# ride.py pad1 [pad2 ...]: ride pads in order (touch trigger), print landing + nearby pads + statue dists
sock = socket.create_connection(("127.0.0.1", 9999), timeout=120); f = sock.makefile("r", encoding="utf-8"); f.readline()
def send(c):
    sock.sendall((c+"\n").encode()); return json.loads(f.readline())
ST = {238:(432,488),239:(496,232),240:(1472,272)}
for a in sys.argv[1:]:
    r = send(a if not a.isdigit() else f"goto {a}")
    t0=time.time()
    while r.get("mode") == "cutscene" and time.time()-t0 < 20: r = send("wait 30")
    p = r["party"][0]; x, y = p["x"], p["y"]
    near = [f"{e['id']}{e['dir']}{e['dist']}" for e in r["events"] if e.get("trigger_mode")==4 and e["dist"]<=20]
    err = (r.get("error") or "")[:60]
    print(f"{a}: ({x},{y}) {r['mode']} near={near} st={ {k:abs(v[0]-x)+abs(v[1]-y) for k,v in ST.items()} } {err}")
