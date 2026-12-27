# boss.py: hand-play a hard fight (Ox Demon etc.): Ling'er War God 351 / Five-Qi 300 heal, Li Sword God 363, A-Nu Blast Gu 374 / Vital Restoration 299.
# Why (s150): pal.py auto choose() lost to a roaming Ox Demon after draining MP; the hand plan beat the altar Ox in 2 rounds.
import json, socket, time
s = socket.create_connection(("127.0.0.1", 9999), timeout=60); f = s.makefile("r", encoding="utf-8")
def raw(c): s.sendall((c + "\n").encode()); return json.loads(f.readline())
t0 = time.time(); last = None
while time.time() - t0 < 240:
    r = raw("look"); b = r.get("battle") or {}
    if r.get("mode") != "battle": print("end", r.get("mode")); break
    p = b.get("prompting")
    if p is None or p == last and False: time.sleep(0.5); continue
    hs = b.get("heroes") or []
    low = [h for h in hs if not h.get("ko") and h["hp"] < h["max_hp"] * 0.45]
    ko = [h for h in hs if h.get("ko")]
    h = next((x for x in hs if x["idx"] == p), None)
    if h is None: time.sleep(0.5); continue
    if p == 0: c = "magic 300" if (low or ko) and h["mp"] >= 40 else ("magic 351 0" if h["mp"] >= 88 else "magic 328 0")
    elif p == 1: c = (f"magic 299 {low[0]['idx']}" if low else "magic 363 0") if h["mp"] >= 64 else "attack 0"
    else: c = (f"magic 302 {ko[0]['idx']}" if ko else f"magic 299 {low[0]['idx']}" if low else "magic 374 0") if h["mp"] >= 49 else "use 131 2"
    r = raw(c); print(p, c, " ".join(f"{x['hp']}/{x['mp']}" for x in hs), (r.get("error") or "")[:80], flush=True)
    time.sleep(1.0)
