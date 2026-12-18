import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import nogoto  # goto disabled, see nogoto.py
import json, socket, sys, os, time
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import pauseguard  # HclX/RePal#53
from collections import deque
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pal
# nav.py X Y [timeout] [ev_id]: stitch minimaps into a world grid (mm_<scene>.json), BFS on known walkable
# cells, click-walk (goto x y) to the farthest on-screen path cell; if target unknown, head for the frontier
# cell closest to it. Stops on arrival, scene change, or when ev_id becomes visible.
X, Y = int(sys.argv[1]), int(sys.argv[2]); T = float(sys.argv[3]) if len(sys.argv) > 3 else 100
EV = int(sys.argv[4]) if len(sys.argv) > 4 else None
D = os.path.dirname(os.path.abspath(__file__))
sock = socket.create_connection(("127.0.0.1", 9999), timeout=120); f = sock.makefile("r", encoding="utf-8"); f.readline()
import track
PREV = [None]
def raw(c):
    sock.sendall((c + "\n").encode()); r = json.loads(f.readline())
    try: track.observe(PREV[0], r, c)
    except Exception as ex: print("  [track error]", ex)
    PREV[0] = r; return r
def send(c): return pal.paced(raw, c)
NB = ((16, 8), (16, -8), (-16, 8), (-16, -8))
r = raw("look"); sc = r["scene"]["id"]; fn = os.path.join(D, f"mm_{sc}.json")
G = {tuple(map(int, k.split(","))): v for k, v in json.load(open(fn)).items()} if os.path.exists(fn) else {}
for k in [k for k, v in G.items() if v == "X"]: G[k] = "."  # old saves fenced neighbours too; re-fence from live data
xfn = os.path.join(D, f"exits_{sc}.json"); EX = json.load(open(xfn)) if os.path.exists(xfn) else {}
for k in EX:
    ex, ey = map(int, k.split(","))
    if abs(ex - X) + abs(ey - Y) > 24:  # fence known exits (and a small ring: exit triggers are wider than one cell)
        FX = int(os.environ.get("NAV_FENCE", "48")); [G.__setitem__(c, "X") for c in G if abs(c[0] - ex) <= FX and abs(c[1] - ey) <= FX * 2 // 3]  # NAV_FENCE: s89 6F exit 2577 caught nav at 64 px
def absorb(r):
    for e in r.get("events") or []:
        if e.get("kind") == "exit":
            k = f"{e['x']},{e['y']}"
            if k not in EX: EX[k] = e["id"]; print("  exit seen:", e["id"], k, flush=True); json.dump(EX, open(xfn, "w"))
            if abs(e["x"] - X) + abs(e["y"] - Y) > 24: G[(e["x"], e["y"])] = "X"
    m0 = (r.get("minimap") or {}); o0 = m0.get("origin")
    for ri, row in enumerate(m0.get("grid") or []):
        for i, ch in enumerate(row):
            if ch == ">":
                k = f"{o0['x'] + i * 16},{o0['y'] + ri * 8}"
                if k not in EX: EX[k] = ">"; print("  exit cell seen:", k, flush=True); json.dump(EX, open(xfn, "w"))
    m = (r.get("minimap") or {}); o = m.get("origin")
    if not o: return
    for ri, row in enumerate(m["grid"]):
        for i, ch in enumerate(row):
            if ch == " ": continue
            p = (o["x"] + i * 16, o["y"] + ri * 8)
            v = "." if ch in ".E@>" else ch
            if ch == ">" and abs(p[0] - X) + abs(p[1] - Y) > 24:
                G[p] = "X"  # fence only the exit cell itself (fencing its neighbours hid corridors for 3 sessions)
                continue
            if G.get(p) == "X" and v != ".": continue
            if v == "." or p not in G or G[p] != ".": G[p] = v
def bfs(s):
    prev = {s: None}; q = deque([s])
    while q:
        c = q.popleft()
        for dx, dy in NB:
            n = (c[0] + dx, c[1] + dy)
            if n not in prev and G.get(n) == "." and (c, n) not in BLK: prev[n] = c; q.append(n)
    return prev
def snap(p): return min((c for c in G if G[c] == "."), key=lambda c: abs(c[0] - p[0]) + abs(c[1] - p[1]))
TRIED = set(); BLK = set()  # edges the engine refused (0 steps moved): mm can show '.' across a wall edge (s86)
t0 = time.time(); hops = 0; stall = 0; last = None; why = "timeout"
while time.time() - t0 < T:
    if r.get("mode") == "dialog" and not (r.get("battle") or {}).get("active") and not ((r.get("prompt") or {}).get("text") or "").startswith("["):
        pr = r.get("prompt") or {}; print(f"STORY DIALOG: {pr.get('speaker') or ''}: {pr.get('text')}"); why = "dialog"; break
    if r.get("mode", "").startswith("battle") and not os.environ.get("NAV_FIGHT"):
        why = "battle"; break  # s89: auto-fight burned 2 Soul-Reviving Incense + lost a fight; caller fights (NOBUFF=1 duo.py)
    while r.get("mode") != "explore" and time.time() - t0 < T:
        r = pal.fight(send, r, auto=True) if r.get("mode") in ("battle", "battle_victory", "dialog") else raw("wait 30")
    if r["scene"]["id"] != sc: why = "scene"; break
    r = raw("map"); absorb(r)
    if EV and any(e["id"] == EV for e in r.get("events") or []): why = f"ev{EV} visible"; break
    p = (r["party"][0]["x"], r["party"][0]["y"]); G[p] = "." if G.get(p) != "X" or hops else "."; TRIED.add((p[0] // 16, p[1] // 8))
    if abs(p[0] - X) + abs(p[1] - Y) <= 24: why = "arrived"; break
    prev = bfs(snap(p))
    def h(c): return abs(c[0] - X) / 16 + abs(c[1] - Y) / 8
    near = [c for c in prev if abs(c[0] - X) + abs(c[1] - Y) <= 24]
    goal = min(near, key=lambda c: abs(c[0] - X) + abs(c[1] - Y)) if near else None
    if not goal:
        front = [c for c in prev if (c[0] // 16, c[1] // 8) not in TRIED and any((c[0] + dx, c[1] + dy) not in G for dx, dy in NB)]
        if not front: why = "no frontier"; break
        goal = min(front, key=lambda c: h(c) * 3 + (abs(c[0] - p[0]) / 16 + abs(c[1] - p[1]) / 8))
    path = []; c = goal
    while c: path.append(c); c = prev[c]
    path.reverse()
    cam = r["view"]["camera"]; m = 12
    vis = [c for c in path if cam["x"] + m <= c[0] <= cam["x"] + cam["w"] - m and cam["y"] + m <= c[1] <= cam["y"] + cam["h"] - m]
    tgt = path[min(len(path) - 1, 4)]  # short hops only
    # direction steps instead of engine goto (disabled, see nogoto.py): one run per direction
    DIRS = {(16, -8): "ne", (-16, -8): "nw", (16, 8): "se", (-16, 8): "sw"}
    pts = path[:path.index(tgt) + 1]
    if pts[0] != p: pts = [p] + pts
    runs = []
    for a, b in zip(pts, pts[1:]):
        d = DIRS.get((b[0] - a[0], b[1] - a[1]))
        if not d: break  # p not one step from the snapped start: walk what we can, re-plan next hop
        if runs and runs[-1][0] == d: runs[-1][1] += 1
        else: runs.append([d, 1])
    i0 = 0
    for d, k in runs:
        r = raw(f"{d} {k}")
        if r.get("mode") != "explore" or (r.get("scene") or {}).get("id") != sc: break
        i0 += k; at = (r["party"][0]["x"], r["party"][0]["y"]) if r.get("party") else None
        if at != pts[i0]:  # run cut short: block the edge it stopped at (s86: ping-pong at (592,1144) without this)
            if at in pts[:i0]: j = pts.index(at); BLK.add((pts[j], pts[j + 1]))
            break
    hops += 1
    if os.environ.get("DBG"): print(p, "goal", goal, "tgt", tgt, "->", r["party"][0]["x"], r["party"][0]["y"], (r.get("error") or "")[:60], len(G))
    q = (r["party"][0]["x"], r["party"][0]["y"]) if r.get("party") else p
    if q == p and r.get("mode") == "explore":
        TRIED.add((goal[0] // 16, goal[1] // 8)); stall += 1
        if len(pts) > 1: BLK.add((pts[0], pts[1]))
        if stall > 6: why = "stuck"; break
    else: stall = 0
json.dump({f"{k[0]},{k[1]}": v for k, v in G.items()}, open(fn, "w"))
r = raw("look") if r.get("mode") == "explore" else r
ev = "; ".join(f"{e['id']}{e['kind'][0]}@{e['x']},{e['y']}" for e in r.get("events") or [])
for a in track.ALERTS: print("ALERT:", a)
print(f"nav: {why} hops={hops} t={time.time()-t0:.0f}s {r['scene']['name']} ({r['party'][0]['x']},{r['party'][0]['y']}) cells={len(G)} ev: {ev}")
