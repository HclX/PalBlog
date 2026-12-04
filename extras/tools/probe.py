#!/usr/bin/env python3
# probe.py "pre cmd" ... -- DIR N
#   Run the pre commands (e.g. "se 1"), then single-step DIR up to N times, `look` after every step,
#   and STOP the moment the scene changes. Prints the start, every position and the landing.
# Why (session 15): testing a staircase cell by cell, my bash loop kept stepping after the scene
# changed and walked off the landing on the other floor. One probe = one stair cell, no overshoot.
import os, subprocess, sys, json, re

HERE = os.path.dirname(os.path.realpath(__file__))
PAL = os.path.join(HERE, "pal.py")

def pal(*cmds):
    out = subprocess.run([sys.executable, "-I", PAL, *cmds, "look"], capture_output=True, text=True, timeout=60).stdout
    line = [l for l in out.splitlines() if l.startswith("==")]
    if not line:
        print(out[-600:]); sys.exit(1)
    m = re.search(r"s(\d+):(.*?) \((\d+),(\d+)\)", line[-1])
    return int(m.group(1)), m.group(2), (int(m.group(3)), int(m.group(4))), out

args = sys.argv[1:]
i = args.index("--")
pre, (d, n) = args[:i], (args[i + 1], int(args[i + 2]))
sc0, name0, p0, _ = pal(*pre) if pre else pal()
print(f"start s{sc0} {p0}")
prev = p0
for k in range(n):
    sc, name, p, out = pal(f"{d} 1")
    if "STORY:" in out or "battle" in out.lower() and "victory" not in out.lower():
        print(out[-400:])
    if sc != sc0:
        print(f"LANDED after {d} {k+1} from {prev}: s{sc} {name} {p}")
        break
    print(f"  {d}{k+1}: {p}" + ("  (no move)" if p == prev else ""))
    if p == prev and "battle" not in out.lower():
        break
    prev = p
