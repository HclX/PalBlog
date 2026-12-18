import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import nogoto  # goto disabled, see nogoto.py
# duo3.py (s99): duo.py with a 3-hero policy (Li + Ling'er + Yueru) for the Hellwarden King. Why: duo.py had no healer role
# for Ling'er (it healed with Li/Yueru 299/298 and buffed with Vajra, which is gone). Counts of revive/heal items come from env (MENG/LAN/INC/HOLY/PEACH/DEW).
# Turn units are hero actions (3 per round): Battle Qi 311 re-cast every 21 (~7 rounds), Drunken Moonstep 390 every 15 (~5 rounds).
# duo.py [act ...]: two-hero boss driver with a per-turn log (s73, Black Spider Fiend). Generalizes duel.py (Li solo) to the
# Yueru+Li party: plays the given actions first, then POLICY; presses `next` on barks; logs every feed event to
# maps/duo_<LOGTAG>.jsonl and prints one line per action. 100 s cap per call (rerun to continue). Stops when the battle ends.
# Why: duel.py only knew one hero; boss rule (老邢 2026-12-12) needs per-turn logs + an enemy-HP lower bound for any party.
# Policy: revive (Meng Po 97) > cure poison (Calamus 89) > heal lowest below HEAL_PCT (Yueru/Li 299, else 298, else pork 93)
#         > keep Vajra 63 up on self > Li: Celestial Battle Qi 311 every 7 of his turns > attack 0 (ATK_Y / ATK_L override).
import json, os, socket, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import pauseguard  # HclX/RePal#53
TAG = os.environ.get("LOGTAG", "s73"); LOG = os.path.join(HERE, "maps", f"duo_{TAG}.jsonl"); ST = os.path.join(HERE, "maps", f"duo_{TAG}_state.json")
HEAL = float(os.environ.get("HEAL_PCT", "0.55")); TRY = os.environ.get("TRY", "?")
ATK = {1: os.environ.get("ATK_G", "attack 0"), 2: os.environ.get("ATK_Y", "attack 0"), 0: os.environ.get("ATK_L", "attack 0")}
s = socket.create_connection(("127.0.0.1", 9999), timeout=30); f = s.makefile("r", encoding="utf-8")
def q(c): s.sendall((c + "\n").encode()); return json.loads(f.readline())
fresh = {"turn": 0, "dealt": 0, "taken": 0, "meng": int(os.environ.get("MENG", "1")), "cal": int(os.environ.get("CAL", "3")), "vine": int(os.environ.get("VINE", "0")), "pork": 9, "vaj": {}, "cel": {}, "lan": int(os.environ.get("LAN", "2")), "inc": int(os.environ.get("INC", "2")), "holy": int(os.environ.get("HOLY", "3")), "peach": int(os.environ.get("PEACH", "3")), "dew": int(os.environ.get("DEW", "0"))}
st = json.load(open(ST)) if os.path.exists(ST) and not os.environ.get("RESET") else fresh
acts = sys.argv[1:]; t0 = time.time(); seen = set()
def policy(hs, me):
    # s99 duo3: Ling'er (role 1) is the healer; Li/Yueru heal only in emergencies (<35%) or when she is down.
    rid, mp = me["role_id"], me["mp"]; T = st["turn"]; k = str(me["idx"])
    ko = [h for h in hs if h["ko"]]; up = [h for h in hs if not h["ko"]]
    for it, key in ((97, "meng"), (96, "lan"), (95, "inc")):
        if ko and st.get(key, 0): st[key] -= 1; return f"item {it} {ko[0]['idx']}"
    low = sorted(up, key=lambda h: h["hp"] / h["max_hp"]); fr = lambda h: h["hp"] / h["max_hp"]
    hurt = [h for h in up if fr(h) < 0.6]
    ling = next((h for h in up if h["role_id"] == 1), None)
    if rid == 1:
        miss = sum(h["max_hp"] - h["hp"] for h in up)  # s99 try1: Five-Qi 300 healed 300 x3, Guanyin 297 only 150
        if (len(hurt) >= 2 or miss >= int(os.environ.get("MISS", "500")) or (low and fr(low[0]) < HEAL)) and mp >= 40: return "magic 300"
        if low and fr(low[0]) < HEAL and mp >= 10: return f"magic 297 {low[0]['idx']}"
        if len(hurt) >= 2 and st.get("holy", 0): st["holy"] -= 1; return "item 62"
        if low and fr(low[0]) < HEAL and st.get("peach", 0): st["peach"] -= 1; return f"item 102 {low[0]['idx']}"
        if mp < 60 and st.get("dew", 0): st["dew"] -= 1; return f"item 109 {me['idx']}"
        return ATK.get(1, "attack 0")
    emerg = 0.35 if ling else HEAL
    if low and fr(low[0]) < emerg:
        t = low[0]["idx"]
        if not ling and len(hurt) >= 2 and st.get("holy", 0): st["holy"] -= 1; return "item 62"
        if mp >= 40: return f"magic 299 {t}"
        if mp >= 18: return f"magic 298 {t}"
        if st.get("peach", 0): st["peach"] -= 1; return f"item 102 {t}"
    if rid == 0 and not os.environ.get("NOBUFF"):
        if mp >= 13 and T >= st["cel"].get(k, 0): st["cel"][k] = T + 21; return f"magic 311 {me['idx']}"
        if mp >= 22 and T >= st.setdefault("drunk", {}).get(k, 0): st["drunk"][k] = T + 15; return f"magic 390 {me['idx']}"
    return ATK.get(rid, "attack 0")
while time.time() - t0 < 100:
    r = q("look"); m = r["mode"]; b = r.get("battle") or {}; p = r.get("prompt") or {}
    for e in b.get("feed") or []:
        key = json.dumps(e, sort_keys=True)
        if key in seen: continue
        seen.add(key)
        open(LOG, "a").write(json.dumps(dict(e, try_=TRY, turn=st["turn"], gtick=r["tick"]), ensure_ascii=False) + "\n")
        if e.get("kind") == "dmg" and e.get("value"):
            if str(e.get("actor", "")).startswith("hero"): st["dealt"] += e["value"]
            elif str(e.get("target", "")).startswith("hero"): st["taken"] += e["value"]
        print(f"   {str(e.get('actor',''))[:22]:22} {e.get('kind')} {e.get('name') or e.get('action')} -> {e.get('target','')} {e.get('value','')} {e.get('text') or ''}")
    if m == "dialog" and r.get("battle") and not p.get("choices"):
        print(f"BARK t{r['tick']} {p.get('speaker')}: {p.get('text')}"); open(LOG, "a").write(json.dumps({"bark": p.get("text"), "gtick": r["tick"], "try_": TRY}) + "\n"); q("next"); time.sleep(0.3); continue
    if m != "battle": print("END mode", m, p.get("speaker") or "", (p.get("text") or "")[:120], p.get("choices") or ""); break
    if b.get("prompting") is None: time.sleep(0.3); continue
    hs = b["heroes"]; me = hs[b["prompting"]]; st["turn"] += 1
    c = acts.pop(0) if acts else policy(hs, me)
    rr = q(c); open(LOG, "a").write(json.dumps({"act": c, "who": me["name"], "hps": [(h["hp"], h["mp"]) for h in hs], "turn": st["turn"], "try_": TRY, "gtick": r["tick"], "err": rr.get("error")}) + "\n")
    print(f"T{st['turn']} t{r['tick']} " + " ".join(f"{h['name'].split()[-1]}{h['hp']}/{h['mp']}{[x['name'] for x in h.get('statuses') or []] or ''}{'P' if h.get('poisons') else ''}" for h in hs) + f" | {me['name'].split()[-1]} > {c} {rr.get('error') or ''}", flush=True)
    time.sleep(0.4)
json.dump(st, open(ST, "w")); print("STATE dealt", st["dealt"], "taken", st["taken"], "turn", st["turn"])
