import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import nogoto  # goto disabled, see nogoto.py
# grind.py [secs] [dir] [n] : pace back and forth (dir n / opposite n) to meet random encounters; each fight goes to
# pal.py's auto-battle (pal.choose); a wipe takes the in-game retry and fights again. Stops on a level-up, story
# dialogue, scene change, or the wall clock (default 150 s). Prints one line per fight.
# Why: session 20 came out of the tomb at 1/1/18 HP with no herbs and no shop in reach; level-ups refill HP/MP,
# so the only way back to strength is winning easy fights on the graveyard.
import json, os, socket, subprocess, sys, time
HERE = os.path.dirname(os.path.realpath(__file__)); sys.path.insert(0, HERE); import pauseguard  # HclX/RePal#53
secs = float(sys.argv[1]) if len(sys.argv) > 1 else 150; d = sys.argv[2] if len(sys.argv) > 2 else "se"; n = int(sys.argv[3]) if len(sys.argv) > 3 else 4
MAXFIGHT = int(os.environ.get("GRIND_MAX", "9"))  # GRIND_MAX=1: flee from packs of 2+
OPP = {"ne": "sw", "sw": "ne", "nw": "se", "se": "nw"}
def conn():
    s = socket.create_connection(("127.0.0.1", 9999), timeout=30); return s, s.makefile("rw")
def req(f, c): f.write(c + "\n"); f.flush(); return json.loads(f.readline())
if pauseguard.is_paused():
    s, f = conn(); req(f, "resume"); pauseguard.set_paused(False); s.close()
s, f = conn(); r = req(f, "look"); sc = r["scene"]["id"]; lv0 = [p["level"] for p in r["party"]]
t0 = time.time(); leg = 0; fights = 0
while time.time() - t0 < secs:
    m = r.get("mode")
    if m == "explore":
        if r["scene"]["id"] != sc: print("SCENE", r["scene"]); break
        lv = [p["level"] for p in r["party"]]
        if lv != lv0: print("LEVEL UP", lv0, "->", lv); break
        dd = d if (leg // n) % 2 == 0 else OPP[d]; pos = (r["party"][0]["x"], r["party"][0]["y"]); req(f, dd + " 1"); leg += 1; r = req(f, "look")
        if r.get("mode") == "explore" and (r["party"][0]["x"], r["party"][0]["y"]) == pos:
            print("STUCK", dd, "at", pos, "walk", r.get("walkable_dist")); break  # s21: paced into walls for 4.5 min
        continue
    if m == "choice" and "Retry" in ((r.get("prompt") or {}).get("text") or ""):
        print("  wipe -> retry"); req(f, "yes"); time.sleep(0.3); r = req(f, "look"); continue
    if m == "dialog" and "try again" in ((r.get("prompt") or {}).get("text") or ""):
        r = req(f, "next"); continue
    if (m or "").startswith("battle") or (m == "dialog" and (r.get("battle") or {}).get("enemies")):
        names = [e.get("name") for e in (r.get("battle") or {}).get("enemies") or []]
        tool = ["flee.py"] if len(names) > MAXFIGHT else ["pal.py", "look"]  # at 1 HP only lone enemies are winnable
        s.close(); out = subprocess.run([sys.executable, "-I", os.path.join(HERE, *tool[:1])] + tool[1:], capture_output=True, text=True, timeout=120, env=dict(os.environ, PAL_FIGHT="1")).stdout
        fights += 1; s, f = conn(); r = req(f, "look")
        print(f"  {tool[0][:-3]} {fights} {names} -> {r.get('mode')}", [(p['name'], p['hp'], p['mp']) for p in r['party']], flush=True)
        continue
    print("STOP", m, (r.get("prompt") or {}).get("text")); break
r = req(f, "look"); print("END", r.get("mode"), [(p["name"], p["level"], p["hp"], p["mp"]) for p in r["party"]], round(time.time() - t0), "s")
