import subprocess, sys
T = [tuple(map(int, a.split(','))) for a in sys.argv[1:]]
side = [((-32,16),"ne"),((32,16),"nw"),((32,-16),"sw"),((-32,-16),"se"),((-16,8),"ne"),((16,8),"nw"),((16,-8),"sw"),((-16,-8),"se")]
for tx,ty in T:
    pass
    cmds = []
    for (dx,dy),d in side:
        cmds += [f"goto {tx+dx} {ty+dy}", f"{d} 1", "search", "continue"]
    out = subprocess.run(["timeout","100","python3","-I","pal.py"]+cmds, capture_output=True, text=True).stdout
    hits = [l[:160] for l in out.splitlines() if l.startswith(("[search]","[continue]","[goto"))]
    print((tx,ty), hits[-3:] if hits else "-", out.strip().splitlines()[-1][:90])
