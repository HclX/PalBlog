"""Shared bookkeeping for pal.py / nav.py: nothing the game shows should get lost.
- graph.json: scene graph. edges "scene:exit_id" -> {to_scene, to_name, x, y}; exits seen per scene.
- seen_enemies.json: every enemy name ever fought. A new name gets a loud ★ NEW ENEMY line (likely a boss/event fight).
- bag_snapshot.json: last known bag; bag_diff() prints ★ NEW ITEM / ★ LOST ITEM lines.
All files live in blog/tools/maps (durable), whatever directory the tools run from."""
import json, os
ALERTS = []  # every ★/graph line this process printed; nav.py repeats them at the end
def _say(m): print(m, flush=True); ALERTS.append(m.strip())
MAPS = __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.realpath(__file__)), "maps")  # no home path: repo is public
def _load(n, d):
    p = os.path.join(MAPS, n)
    try: return json.load(open(p))
    except Exception: return d
def _save(n, v): json.dump(v, open(os.path.join(MAPS, n), "w"), ensure_ascii=False, indent=0)

def observe(prev, r, cmd=""):
    """Call after every command with the previous and new response."""
    if not prev or not r or not r.get("scene") or not prev.get("scene"): return
    g = _load("graph.json", {"edges": {}, "exits": {}, "names": {}})
    s0, s1 = prev["scene"]["id"], r["scene"]["id"]
    g["names"][str(s0)] = prev["scene"].get("name"); g["names"][str(s1)] = r["scene"].get("name")
    ch = False
    for e in r.get("events") or []:
        if e.get("kind") == "exit":
            ex = g["exits"].setdefault(str(s1), {})
            if str(e["id"]) not in ex: ex[str(e["id"])] = [e["x"], e["y"]]; ch = True
    if s0 != s1 and r.get("party") and prev.get("party"):
        p = prev["party"][0]; tgt = None
        parts = cmd.split()
        if len(parts) == 2 and parts[0] in ("goto", "talk") and parts[1].isdigit(): tgt = int(parts[1])
        exits = [e for e in prev.get("events") or [] if e.get("kind") == "exit"]
        cand = [e for e in exits if e["id"] == tgt] or sorted(
            [e for e in exits if abs(e["x"] - p["x"]) + abs(e["y"] - p["y"]) <= 128],
            key=lambda e: abs(e["x"] - p["x"]) + abs(e["y"] - p["y"]))
        q = r["party"][0]
        key = f"{s0}:{cand[0]['id']}" if cand else f"{s0}:@{p['x']},{p['y']}"
        new = {"to": s1, "to_name": r["scene"].get("name"), "x": q["x"], "y": q["y"]}
        if g["edges"].get(key, {}).get("to") != s1:
            g["edges"][key] = new; ch = True
            _say(f"  [graph] {g['names'].get(str(s0))} {key} -> s{s1} {new['to_name']} ({q['x']},{q['y']})")
        else: g["edges"][key] = new
        ch = True
    if ch: _save("graph.json", g)

def enemies(names):
    seen = set(_load("seen_enemies.json", []))
    new = [n for n in names if n and n not in seen]
    if new:
        _say(f"  ★ NEW ENEMY {new}: possibly a boss or story fight. Read the log, check the bag.")
        _save("seen_enemies.json", sorted(seen | set(new)))
    return new

def bag_diff(r):
    """r = response to a 'bag' / 'items' command."""
    bag = (r.get("artifacts") or {}).get("bag")
    if bag is None: return
    cur = {str(i["id"]): [i["name"], i["count"]] for i in bag}
    old = _load("bag_snapshot.json", None)
    if old is not None:
        for k, (n, c) in cur.items():
            oc = old.get(k, [n, 0])[1]
            if c > oc: _say(f"  ★ NEW ITEM {n} #{k} x{c - oc}" + (" (key item!)" if not next((i for i in bag if str(i['id']) == k), {}).get('consumable', True) else ""))
        for k, (n, c) in old.items():
            if k not in cur: _say(f"  ★ ITEM GONE {n} #{k}")
    _save("bag_snapshot.json", cur)
