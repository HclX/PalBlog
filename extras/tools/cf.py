import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import nogoto  # goto disabled, see nogoto.py
# cf.py DIR [N] : corridor follower for wall mazes where the minimap can't see walls.
# Walks single steps in DIR (one socket, smooth on screen) until blocked or N steps,
# and after every step prints the engine's walkable_dist, so side openings show up
# (a perpendicular count jumping from 0 to >0 = a side passage). Stops on battle,
# dialogue or scene change and says so. Records every cell + its open directions
# to maps/maze_<scene>.json so I can draw the maze afterwards (cfmap.py).
import json, os, socket, sys, time
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import pauseguard  # HclX/RePal#53
D = sys.argv[1]; N = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 40
HERE = os.path.dirname(os.path.realpath(__file__))
s = socket.create_connection(("127.0.0.1", 9999), timeout=30); f = s.makefile("r", encoding="utf-8")
def raw(c): s.sendall((c + "\n").encode()); return json.loads(f.readline())
def pos(r): p = r["party"][0]; return p.get("x"), p.get("y")
r = raw("look"); sc = r["scene"]["id"]
mp = os.path.join(HERE, "maps", f"maze_{sc}.json")
maze = json.load(open(mp)) if os.path.exists(mp) else {}
def rec(r):
    x, y = pos(r); maze[f"{x},{y}"] = r.get("walkable_dist")
t0 = time.time(); rec(r); prev = r.get("walkable_dist") or {}
print("start", pos(r), prev)
for i in range(N):
    if time.time() - t0 > 60: print("timeout"); break
    if (r.get("walkable_dist") or {}).get(D, 0) == 0: print("blocked", pos(r)); break
    STEP = {"ne": (16, -8), "nw": (-16, -8), "se": (16, 8), "sw": (-16, 8)}[D]
    nxt = (pos(r)[0] + STEP[0], pos(r)[1] + STEP[1])
    plate = [e["id"] for e in r.get("events") or [] if "plate" in (e.get("hint") or "") and abs(e["x"] - nxt[0]) <= 8 and abs(e["y"] - nxt[1]) <= 8]
    if plate and "--plate" not in sys.argv: print("PLATE ahead", plate, "at", nxt, "(toggle! add --plate to step on it)"); break
    before = pos(r); r = raw(f"{D} 1"); r = raw("look")
    if r.get("mode") != "explore" or r["scene"]["id"] != sc:
        print("STOP mode", r.get("mode"), "scene", r["scene"]["id"], pos(r)); break
    if pos(r) == before:
        near = [(e["id"], e.get("hint")) for e in r.get("events") or [] if abs(e["x"] - before[0]) <= 48 and abs(e["y"] - before[1]) <= 32]
        print("no move at", before, "(walkable_dist ignores doors/objects) near:", near); break
    rec(r); w = r.get("walkable_dist") or {}
    side = {k: v for k, v in w.items() if k != D and v != prev.get(k)}
    if side: print(i + 1, pos(r), w)
    prev = w; time.sleep(0.12)
print("end", pos(r), r.get("walkable_dist"))
json.dump(maze, open(mp, "w"))
