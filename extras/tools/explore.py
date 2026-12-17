import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import nogoto  # goto disabled, see nogoto.py
import json, socket, sys, time, random
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import pauseguard  # HclX/RePal#53
from collections import Counter
tgt = int(sys.argv[1]); limit = float(sys.argv[2]) if len(sys.argv) > 2 else 120
sock = socket.create_connection(("127.0.0.1", 9999), timeout=60); f = sock.makefile("r", encoding="utf-8"); f.readline()
def send(c):
    sock.sendall((c+"\n").encode()); r = json.loads(f.readline())
    t=time.time()
    while r.get("mode") == "cutscene" and time.time()-t < 15:
        sock.sendall(b"wait 30\n"); r = json.loads(f.readline())
    return r
used = Counter(); t0 = time.time(); rides = 0; r = send("look")
while time.time() - t0 < limit:
    if r.get("scene", {}).get("id") != 17 or r.get("mode") != "explore":
        break
    if True:
        p0 = r["party"][0]
        r = send(f"goto {tgt}")
        if r.get("scene", {}).get("id") != 17 or r.get("mode") != "explore" or not r.get("error"):
            # verify close
            te = {e["id"]: e for e in r.get("events") or []}.get(tgt); p = r["party"][0]
            if r.get("scene", {}).get("id") != 17 or r.get("mode") != "explore" or (te and abs(te["x"]-p["x"])+abs(te["y"]-p["y"]) <= 48):
                break
    pads = [e["id"] for e in r.get("events") or [] if e.get("trigger_mode") == 4 and e["id"] != tgt and e.get("dist", 99) <= 26]
    if not pads: r = send(random.choice(["ne 3", "nw 3", "se 3", "sw 3"])); continue
    m = min(used[p] for p in pads); p = random.choice([x for x in pads if used[x] == m])
    used[p] += 1; rides += 1
    r = send(f"goto {p}")
p = r["party"][0]
print(f"rides={rides} t={time.time()-t0:.0f}s scene={r.get('scene',{}).get('name')} mode={r.get('mode')} pos=({p['x']},{p['y']}) log={[l for l in r.get('log',[]) if not l.startswith('[')][:3]}")
