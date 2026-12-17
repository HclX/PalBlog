import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import nogoto  # goto disabled, see nogoto.py
# route.py "sw 7" "nw 2" ... : walk a known route with single steps; fights are handed to fw.py and the walk
# resumes; every step's minimap is stitched into maps/mm_<scene>.json (same store as mmpath.py).
# Stops on: dialogue/story, a step that doesn't move (prints where), scene change, 150 s wall clock.
# Why: replaying an old route through a high-encounter maze took 3 tool calls per segment with cf.py + fw.py.
import json, os, socket, subprocess, sys, time
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import pauseguard  # HclX/RePal#53
HERE = os.path.dirname(os.path.realpath(__file__))
sys.argv, args = sys.argv[:1] + ["look"], sys.argv[1:]
import importlib.util
spec = importlib.util.spec_from_file_location("mmp", os.path.join(HERE, "mmpath.py"))
src = open(os.path.join(HERE, "mmpath.py")).read().replace("\nmain()\n", "\n")
mmp = {"__file__": os.path.join(HERE, "mmpath.py"), "__name__": "mmp"}; exec(compile(src, "mmpath.py", "exec"), mmp)
D = mmp["D"]

FIGHTER = os.environ.get("ROUTE_FIGHTER", "fw.py")
def req(f, c): f.write(c + "\n"); f.flush(); return json.loads(f.readline())
s = socket.create_connection(("127.0.0.1", 9999), timeout=20); f = s.makefile("rw")
r = req(f, "look"); sc = r["scene"]["id"]; M = mmp["Map"](sc); M.absorb(r)
t0 = time.time(); steps = [d for a in args for d in [a.split()[0]] * int(a.split()[1])]
i = 0
while i < len(steps) and time.time() - t0 < 150:
    p = r["party"][0]; b4 = (p["x"], p["y"])
    req(f, steps[i]); r = req(f, "look")
    if r.get("mode") != "explore":
        if r.get("mode") == "dialog" and any(e.get("alive") for e in (r.get("battle") or {}).get("enemies") or []):
            print("  battle line:", (r.get("prompt") or {}).get("text", "")[:60]); r = req(f, "next")  # e.g. Cleaver Hag's taunt opens the fight
        if "battle" in (r.get("mode") or "") or r.get("mode") == "choice":
            for _try in range(4):  # ROUTE_FIGHTER=flee.py: run from every fight; on a wipe take the in-game retry and run again
                s.close(); out = subprocess.run([sys.executable, "-I", os.path.join(HERE, FIGHTER)], capture_output=True, text=True, timeout=110).stdout
                print("  fight:", out.strip().splitlines()[-1][:110] if out.strip() else "?")
                s = socket.create_connection(("127.0.0.1", 9999), timeout=20); f = s.makefile("rw")
                r = req(f, "look")
                if "try again" in ((r.get("prompt") or {}).get("text") or ""): r = req(f, "next")  # defeat line comes before the retry choice
                if r.get("mode") != "choice": break
                print("  wipe -> retry:", (r.get("prompt") or {}).get("text")); req(f, "yes")
            for _ in range(3):
                r = req(f, "look")
                if r.get("mode") == "explore": break
                req(f, "ok")
            if r.get("mode") != "explore": print("STOP mode", r.get("mode")); break
            q = r["party"][0]
            if (q["x"], q["y"]) != b4: i += 1  # the step happened before the fight
            continue  # otherwise retry this step (the fight ate it)
        print("STOP mode", r.get("mode")); break
    if r["scene"]["id"] != sc: print("SCENE", r["scene"]); break
    M.absorb(r); p = r["party"][0]
    if (p["x"], p["y"]) == b4: print("blocked", steps[i], "at", b4, "step", i); break
    i += 1
M.save(); p = r["party"][0]; print("done", i, "/", len(steps), "at", (p["x"], p["y"]))
