import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import nogoto  # goto disabled, see nogoto.py
import json, socket, sys, time
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import pauseguard  # HclX/RePal#53
# dlg.py cmd [cmd...]: send raw, print every log line + mode (no auto-continue). 1.5s pause between cmds.
s = socket.create_connection(("127.0.0.1", 9999), timeout=60); f = s.makefile("r", encoding="utf-8"); f.readline()
for i, c in enumerate(sys.argv[1:]):
    if i: time.sleep(1.5)
    s.sendall((c + "\n").encode()); r = json.loads(f.readline())
    for l in r.get("log") or []: print(" ", l.replace("\n", " "))
    if r.get("error"): print("  !", r["error"])
    pr = r.get("prompt") or {}
    if pr.get("text"): print(f"  {pr.get('speaker') or ''}: {pr['text']}" + (f"  choices={pr['choices']}" if pr.get("choices") else ""))
    print(f"[{c}] -> {r.get('mode')}")
