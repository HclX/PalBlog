# mp.py: field MP top-up: any member under 40% MP drinks Royal Jelly #131 (HP&MP +150). Why (s150): auto fights drained MP to 9 and we lost to an Ox Demon.
import json, socket
s = socket.create_connection(("127.0.0.1", 9999), timeout=30); f = s.makefile("r", encoding="utf-8")
def raw(c): s.sendall((c + "\n").encode()); return json.loads(f.readline())
r = raw("look"); import re
st = r.get("status") or r.get("text") or json.dumps(r)
for i, (mp, mx) in enumerate(re.findall(r"L\d+:\d+/\d+,(\d+)/(\d+)", st)[:3]):
    for _ in range(4):
        if int(mp) >= int(mx) * 0.4: break
        raw(f"use 131 {i}"); mp = int(mp) + 150; print("royal jelly ->", i)
