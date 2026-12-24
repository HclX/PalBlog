import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import nogoto  # goto disabled, see nogoto.py
import json, socket, sys, time, os
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import pauseguard  # HclX/RePal#53
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pal
# dfs.py [timeout] [step]: explore current scene by DFS walking; stop on scene change/timeout
T = float(sys.argv[1]) if len(sys.argv) > 1 else 120; ST = int(sys.argv[2]) if len(sys.argv) > 2 else 2
sock = socket.create_connection(("127.0.0.1", 9999), timeout=120); f = sock.makefile("r", encoding="utf-8"); f.readline()
def raw(c):
    sock.sendall((c + "\n").encode()); return json.loads(f.readline())
def send(c): return pal.paced(raw, c)
ALLOW_EXIT = len(sys.argv) > 3 and sys.argv[3] == "exits"
TGT = int(sys.argv[4]) if len(sys.argv) > 4 else None
ORDER = (os.environ.get("ORDER") or "nw,ne,sw,se").split(",")
BOX = [int(v) for v in os.environ["BOX"].split(",")] if os.environ.get("BOX") else None  # s34: x0,y0,x1,y1 keep the sweep in one area
NOFIGHT = os.environ.get("NOFIGHT", "") not in ("", "0")  # s93: dfs's auto pal.fight lost to Earth Flood Dragon (s92); stop at battles instead
TRYALL = os.environ.get("TRYALL", "") not in ("", "0")  # s34: walkable_dist reads 0 on stair cells (s32); try every direction for real
vx0 = {"ne": (16, -8), "nw": (-16, -8), "se": (16, 8), "sw": (-16, 8)}
REV = {"ne": "sw", "sw": "ne", "nw": "se", "se": "nw"}
r = raw("look"); scene0 = r["scene"]["id"]
pos = lambda r: (r["party"][0]["x"], r["party"][0]["y"])
SF = f"seen_{scene0}.json"
seen = set(map(tuple, json.load(open(SF)))) if os.path.exists(SF) else set()
seen.add(pos(r)); stack = []; t0 = time.time(); evs = {}
STF = f"dfs_state_{scene0}.json"  # s55: a timed-out run can be resumed (RESUME=1) from where it stopped; before, the frontier was lost
if os.environ.get("RESUME") and os.path.exists(STF):
    st = json.load(open(STF))
    if tuple(st["at"]) == pos(r): stack = [(d, tuple(c)) for d, c in st["stack"]]; print(f"resumed: {len(stack)} stack entries", flush=True)
    else: print(f"!!! RESUME refused: party at {pos(r)}, state saved at {st['at']}", flush=True)
clip = {}  # s38: (cell, dir) -> walkable reading, for steps the BOX refused; BOX edges hid the way on 3 times (s36, s37 x2)
def step(d):
    global r
    r = raw(f"{d} {ST}" if d != "look" else "look")
    while r.get("mode") == "cutscene": r = raw("wait 30")
    for _ in range(8):
        m = r.get("mode")
        if m in ("battle", "battle_victory", "dialog"):
            if NOFIGHT and m == "battle": break  # s93: stop, fight by hand (duo.py)
            r = pal.fight(send, r, auto=True)
        elif m != "explore": r = raw("wait 30")
        else: break
    for e in r.get("events") or []: evs[e["id"]] = (e.get("hint") or "")[:24], e["x"], e["y"]
    return r
done = False
while time.time() - t0 < T:
    if r.get("mode") != "explore": step("look")
    if r["scene"]["id"] != scene0 or r.get("mode") not in ("explore",): break
    if TGT and any(e["id"] == TGT and e.get("dist", 99) <= 30 for e in r.get("events") or []): print("[target visible]"); break
    p = pos(r); moved = False
    for d in ORDER:
        if not TRYALL and not r["walkable"].get(d): continue
        if BOX and not (BOX[0] <= p[0] + vx0[d][0] <= BOX[2] and BOX[1] <= p[1] + vx0[d][1] <= BOX[3]):
            w = r["walkable"].get(d, 0)
            if (p, d) not in clip and w: print(f"!!! BOX CLIP: ({p[0]},{p[1]}) {d} walk={w} leads OUTSIDE the box", flush=True)
            clip[(p, d)] = w; continue
        vx, vy = {"ne": (16, -8), "nw": (-16, -8), "se": (16, 8), "sw": (-16, 8)}[d]
        exits = [(e["x"], e["y"]) for e in r.get("events") or [] if e.get("kind") in ("exit", "portal") and not ALLOW_EXIT]
        exits += [tuple(int(v) for v in c.split(",")) for c in os.environ.get("AVOID", "").split(";") if c]  # s141: lift plates/stair triggers are not visible exit events
        if any(abs(p[0] + vx * k - ex) + abs(p[1] + vy * k - ey) <= 40 for k in range(1, ST + 1) for ex, ey in exits) or any(abs(p[0] - ex) + abs(p[1] - ey) <= 44 and abs(p[0] + vx - ex) + abs(p[1] + vy - ey) < abs(p[0] - ex) + abs(p[1] - ey) for ex, ey in exits): continue
        step(d)
        if r["scene"]["id"] != scene0 or r.get("mode") != "explore": moved = True; break
        q = pos(r)
        if q != p and abs(q[0]-p[0]) + abs(q[1]-p[1]) > 80: print(f"JUMP {p} {d} -> {q} mode={r.get('mode')}", flush=True)  # s103: teleports/cutscene hops were invisible
        if q != p and q not in seen:
            seen.add(q); stack.append((d, p)); moved = True; break
        if q != p:  # already seen: go back
            step(REV[d])
            pass
    if r["scene"]["id"] != scene0 or r.get("mode") != "explore": break
    if not moved:
        if not stack: done = True; break
        d, back = stack.pop(); step(REV[d])
json.dump(sorted(seen), open(SF, "w"))
json.dump({"at": pos(r), "stack": stack}, open(STF, "w"))
xs = [p[0] for p in seen]; ys = [p[1] for p in seen]
print(f"dfs: {len(seen)} cells x{min(xs)}..{max(xs)} y{min(ys)}..{max(ys)} done={done} t={time.time()-t0:.0f}s scene={r['scene']} mode={r.get('mode')} at {pos(r)}")
print("events:", "; ".join(f"{k}:{v[0]}@{v[1]},{v[2]}" for k, v in sorted(evs.items())))
cols = {}
for x, y in seen: cols[(y // 16, x // 32)] = 1
r0, r1 = min(k[0] for k in cols), max(k[0] for k in cols); c0, c1 = min(k[1] for k in cols), max(k[1] for k in cols)
P = pos(r); E = {(v[2] // 16, v[1] // 32): "E" for v in evs.values()}
for row in range(r0, r1 + 1):
    print(f"{row*16:5d} " + "".join("@" if (row, c) == (P[1] // 16, P[0] // 32) else E.get((row, c), "." if (row, c) in cols else " ") for c in range(c0, c1 + 1)))
print(f"x0={c0*32} per col 32")
op = sorted((k, w) for k, w in clip.items() if w); z = sorted(k for k, w in clip.items() if not w)
if op:
    print(f"!!! WARNING: {len(op)} OPEN step(s) left the BOX and were NOT explored (BOX={BOX}). The way on may be there:")
    for (c, d), w in op: print(f"!!!   ({c[0]},{c[1]}) {d} walk={w}")
if z and TRYALL: print(f"BOX also clipped {len(z)} untested walk=0 step(s) (stairs read 0, s32): " + " ".join(f"({c[0]},{c[1]}){d}" for c, d in z[:40]))
if not clip and BOX: print("BOX: no edge cell tried to leave the box")
