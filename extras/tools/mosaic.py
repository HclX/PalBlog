#!/usr/bin/env python3
"""mosaic.py SEEN.json OUT.png [STEP_X STEP_Y]: stitch small shots of the whole current scene into one 1:1 world image,
with every cell of a dfs seen file drawn as a green dot.
Why (s48): on s85 single HD shots never showed how the walkable set related to the painted map; the stitched overlay showed at once that
void and wall faces were walkable while the painted wall-top walkway (cat + NE exit) was not. Walks only over seen cells (seenwalk.py)."""
import json, os, subprocess, sys
from PIL import Image, ImageDraw
T = os.path.dirname(os.path.abspath(__file__)); O = os.path.expanduser("~/Projects/test/repal_profile/RePal/agent_out")  # scrub-safe (no home path)
SF, OUT = sys.argv[1], sys.argv[2]; SX = int(sys.argv[3]) if len(sys.argv) > 3 else 320; SY = int(sys.argv[4]) if len(sys.argv) > 4 else 200
seen = [tuple(p) for p in json.load(open(SF))]
xs = [p[0] for p in seen]; ys = [p[1] for p in seen]
W = Image.new("RGB", (max(xs) + 400, max(ys) + 300))
pts = [(x, y) for y in range(min(ys), max(ys) + SY, SY) for x in range(min(xs), max(xs) + SX, SX)]
for i, (x, y) in enumerate(pts):
    tx, ty = min(seen, key=lambda p: abs(p[0] - x) + abs(p[1] - y))
    subprocess.run(["timeout", "60", "python3", "-I", f"{T}/seenwalk.py", str(tx), str(ty), SF], capture_output=True)
    out = subprocess.run(["timeout", "20", "python3", "-I", f"{T}/pal.py", "-f", f"shot --small mosaic_{i}.png"], capture_output=True, text=True).stdout
    c = json.loads(out.splitlines()[0])["view"]["camera"]
    W.paste(Image.open(f"{O}/mosaic_{i}.png").resize((c["w"], c["h"])), (c["x"], c["y"]))
d = ImageDraw.Draw(W)
for x, y in seen: d.point((x, y), fill=(0, 255, 0))
W.save(OUT); print("wrote", OUT, W.size, len(pts), "shots")
