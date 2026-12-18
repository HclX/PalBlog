import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import nogoto  # goto disabled, see nogoto.py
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
ATK = {2: os.environ.get("ATK_Y", "attack 0"), 0: os.environ.get("ATK_L", "attack 0")}
s = socket.create_connection(("127.0.0.1", 9999), timeout=30); f = s.makefile("r", encoding="utf-8")
def q(c): s.sendall((c + "\n").encode()); return json.loads(f.readline())
fresh = {"turn": 0, "dealt": 0, "taken": 0, "meng": 5, "cal": int(os.environ.get("CAL", "3")), "vine": int(os.environ.get("VINE", "0")), "pork": 9, "vaj": {}, "cel": {}}
st = json.load(open(ST)) if os.path.exists(ST) and not os.environ.get("RESET") else fresh
acts = sys.argv[1:]; t0 = time.time(); seen = set()
def policy(hs, me):
    rid, mp = me["role_id"], me["mp"]; T = st["turn"]
    ko = [h for h in hs if h["ko"]]
    if ko and st["meng"]: st["meng"] -= 1; return f"item 97 {ko[0]['idx']}"
    po = [h for h in hs if not h["ko"] and h.get("poisons")]
    if po and st["cal"]: st["cal"] -= 1; return f"item 89 {po[0]['idx']}"
    if po and st.get("vine", 0): st["vine"] -= 1; return f"item 129 {po[0]['idx']}"  # Ghost Wither Vine, same cures, HP-30
    low = sorted([h for h in hs if not h["ko"]], key=lambda h: h["hp"] / h["max_hp"])
    if low and low[0]["hp"] / low[0]["max_hp"] < HEAL:
        t = low[0]["idx"]
        if st.get("lh") == [t, T - 1]: low = low[1:]  # s73: partner just healed this target this round: heal the next-lowest instead
        t = low[0]["idx"] if low else t
    if low and low[0]["hp"] / low[0]["max_hp"] < HEAL:
        st["lh"] = [t, T]
        if mp >= 40 and low[0]["max_hp"] - low[0]["hp"] > 300: return f"magic 299 {t}"
        if mp >= 18: return f"magic 298 {t}"
        if st["pork"]: st["pork"] -= 1; return f"item 93 {t}"
    k = str(me["idx"]); stat = {x["name"]: x["turns"] for x in me.get("statuses") or []}
    if os.environ.get("NOBUFF"): pass  # s88: map-monster fights burned all 12 Vajra; buffs are for bosses only
    elif not any("protect" in n.lower() or "def" in n.lower() for n in stat) and T >= st["vaj"].get(k, 0):
        st["vaj"][k] = T + 12; return f"item 63 {me['idx']}"
    if rid == 0 and mp >= 13 and not os.environ.get("NOBUFF") and T >= st["cel"].get(k, 0): st["cel"][k] = T + 13; return f"magic 311 {me['idx']}"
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
