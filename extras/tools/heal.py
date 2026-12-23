# heal.py: field-heal the party to full after a fight. Why (s126): S125 lost twice because the auto-fight loop walked on with A-Nu at 76 HP.
# field heal both heroes to full using Li's (caster 0) 299/296 (A-Nu 299 if Li low on MP)
import json, socket
s = socket.create_connection(("127.0.0.1", 9999), timeout=30); f = s.makefile("r", encoding="utf-8")
def raw(c): s.sendall((c + "\n").encode()); return json.loads(f.readline())
for _ in range(30):
    p = raw("look")["party"]
    low = sorted([h for h in p if h["hp"] < h["max_hp"]], key=lambda h: h["hp"] - h["max_hp"])
    if not low: break
    h = low[0]
    if h["hp"] == 0:
        c = [x for x in p if x["hp"] > 0]
        if c and c[0].get("role_id") == 4 and c[0]["mp"] >= 30: raw(f"magic 302 {h['idx']} {c[0]['idx']}"); continue  # A-Nu's revive
        print("KO", h["idx"]); break
    li = next((x for x in p if x.get("role_id") == 0), p[0]); c = li["idx"]  # s127: party order flipped (A-Nu idx0), find Li by role
    if h["max_hp"] - h["hp"] > 300 and li["mp"] >= 40: sp = "299"
    elif li["mp"] >= 6: sp = "296"
    else: break
    raw(f"magic {sp} {h['idx']} {c}")
print(" ".join(f"{x['name'].split()[0]} {x['hp']}/{x['max_hp']} mp{x['mp']}/{x['max_mp']}" for x in raw("look")["party"]))
