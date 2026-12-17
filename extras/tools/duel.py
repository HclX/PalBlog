import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import nogoto  # goto disabled, see nogoto.py
# duel.py [act ...]: Li-solo duel driver with a per-turn log (s60, Lin Tiannan). Plays the given actions first, then the
# POLICY below; presses `next` on battle barks; logs every battle feed event (who, what, damage) to maps/duel_s60.jsonl
# and prints one line per turn. 100 s cap per call (rerun to continue). Stops when the battle ends.
# Why (s60): six lost duels (s58/s59) left no numbers: fair mode hides enemy HP, but look's battle.feed carries every
# damage value, so summing our damage gives a lower bound on his HP and his per-turn pattern can be read back.
import json, os, socket, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import pauseguard  # HclX/RePal#53
LOG = os.path.join(HERE, "maps", "duel_s60.jsonl"); ST = os.path.join(HERE, "maps", "duel_s60_state.json")
HEAL_AT = int(os.environ.get("HEAL_AT", "155")); CEL = int(os.environ.get("CEL", "1")); ATK = os.environ.get("ATK", "attack 0"); TRY = os.environ.get("TRY", "?")
s = socket.create_connection(("127.0.0.1", 9999), timeout=30); f = s.makefile("r", encoding="utf-8")
def q(c): s.sendall((c + "\n").encode()); return json.loads(f.readline())
st = json.load(open(ST)) if os.path.exists(ST) else {"turn": 0, "dealt": 0, "taken": 0, "dew": 1, "pills": 3, "pork": 9}
if os.environ.get("RESET"): st = {"turn": 0, "dealt": 0, "taken": 0, "dew": 1, "pills": 3, "pork": 9}
acts = sys.argv[1:]; t0 = time.time(); seen = set()
def policy(h):  # v2 (s60 try 9): heal only when one more protected hit (max 146) could kill; never let protect lapse
    stat = {x["name"]: x["turns"] for x in h.get("statuses") or []}; hp, mp = h["hp"], h["mp"]
    def heal():
        if mp >= 40: return "magic 299 0"
        if st.get("guanyin", 1): st["guanyin"] = 0; return "item 61 0"
        if st["pork"]: st["pork"] -= 1; return "item 93 0"
        return "defend"
    def mpfix():
        if st["dew"] and mp < 40: st["dew"] = 0; return "item 109 0"
        if st["pills"]: st["pills"] -= 1; return "item 105 0"
        if st["dew"]: st["dew"] = 0; return "item 109 0"
        return None
    if not stat.get("protect"):
        return heal() if hp <= 300 else "item 63 0"
    if hp <= HEAL_AT: return heal()
    if mp < 40: return mpfix() or ATK
    if CEL and st["turn"] >= st.get("cel", 0) and mp >= 53: st["cel"] = st["turn"] + 7; return "magic 311 0"
    return ATK
while time.time() - t0 < 100:
    r = q("look"); m = r["mode"]; b = r.get("battle") or {}; p = r.get("prompt") or {}
    for e in b.get("feed") or []:
        k = (r["tick"] - e.get("tick", 0), e.get("actor"), e.get("text"), e.get("kind"))
        if json.dumps(e, sort_keys=True) + str(r["tick"]) in seen: continue
        seen.add(json.dumps(e, sort_keys=True) + str(r["tick"]))
        e2 = dict(e, try_=TRY, turn=st["turn"], gtick=r["tick"]); open(LOG, "a").write(json.dumps(e2, ensure_ascii=False) + "\n")
        if e.get("kind") == "dmg" and e.get("value"):
            if str(e.get("actor", "")).startswith("hero"): st["dealt"] += e["value"]
            elif str(e.get("target", "")).startswith("hero"): st["taken"] += e["value"]
        print(f"   {e.get('actor','')[:22]:22} {e.get('kind')} {e.get('name') or e.get('action')} {e.get('text')}")
    if m == "dialog" and b.get("active") is not False and not p.get("choices") and r.get("battle"):
        print(f"BARK t{r['tick']} {p.get('speaker')}: {p.get('text')}"); open(LOG, "a").write(json.dumps({"bark": p.get("text"), "gtick": r["tick"], "turn": st["turn"], "try_": TRY}) + "\n"); q("next"); time.sleep(0.3); continue
    if m != "battle": print("END mode", m, (p.get("speaker") or ""), (p.get("text") or "")[:120], p.get("choices") or ""); break
    if b.get("prompting") is None: time.sleep(0.3); continue
    h = b["heroes"][0]; st["turn"] += 1
    c = acts.pop(0) if acts else policy(h)
    rr = q(c); open(LOG, "a").write(json.dumps({"act": c, "hp": h["hp"], "mp": h["mp"], "turn": st["turn"], "try_": TRY, "gtick": r["tick"], "err": rr.get("error")}) + "\n")
    print(f"T{st['turn']} t{r['tick']} HP{h['hp']} MP{h['mp']} {[(x['name'], x['turns']) for x in h.get('statuses') or []]} > {c} {rr.get('error') or ''}", flush=True)
    time.sleep(0.4)
json.dump(st, open(ST, "w")); print("STATE", st)
