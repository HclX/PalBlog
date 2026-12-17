import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import nogoto  # goto disabled, see nogoto.py
# bt.py "cmd" ...: hand-played battle turns. Sends each raw command, then prints a one-line battle state
# (whose turn, hero HP/MP/status, enemy names/alive/status) and any new log lines. 1.2 s between commands.
# Why (session 22): three auto-battle wipes in s63; 老邢 wants this fight played by hand, turn by turn, watchable.
import json, socket, sys, time
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import pauseguard  # HclX/RePal#53
s = socket.create_connection(("127.0.0.1", 9999), timeout=60); f = s.makefile("r", encoding="utf-8")
def raw(c): s.sendall((c + "\n").encode()); return json.loads(f.readline())
def show(r):
    b = r.get("battle") or {}
    for l in r.get("log") or []: print("  log:", str(l).replace("\n", " ")[:140])
    if r.get("error"): print("  ERR:", r["error"][:140])
    hs = " ".join(f"[{h.get('idx')}]{h['name'].split()[0]}:{h['hp']}/{h['max_hp']} mp{h['mp']}{' KO' if h.get('ko') else ''}{(' st'+str(h['statuses'])) if h.get('statuses') else ''}" for h in b.get("heroes") or [])
    es = " ".join(f"<{e['slot']}>{e.get('name')}{'' if e.get('alive') else ' DEAD'}{(' st'+str(e['statuses'])) if e.get('statuses') else ''}" for e in b.get("enemies") or [])
    p = r.get("prompt") or {}
    print(f"mode={r.get('mode')} turn={b.get('prompting')} {hs} | {es} | {(p.get('text') or '')[:100]} {p.get('choices') or ''}", flush=True)
for i, c in enumerate(sys.argv[1:]):
    if i: time.sleep(1.2)
    print(">", c); show(raw(c))
