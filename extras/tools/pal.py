#!/usr/bin/env python3
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import nogoto  # goto disabled, see nogoto.py
"""RePal socket client. Usage: pal.py [-e] [-f] [-m] cmd1 cmd2 ...
 -e  print events of final state   -f full json   -m minimap
Compact by default: dialog lines, errors, and final status line."""
import json, socket, sys, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # -I drops the script dir; track.py lives here
import pauseguard; pauseguard.LAZY = True  # resume per command below (HclX/RePal#53)
# Commands that don't advance the game: safe while paused. Anything else resumes first.
SAFE_PAUSED = {"look", "l", "map", "minimap", "shot", "screenshot", "ss", "think", "items", "bag",
               "save", "replay-export", "lang", "pause", "help", "status", "log"}

def main():
    flags = {a for a in sys.argv[1:] if a in ("-e", "-f", "-m")}
    cmds = [a for a in sys.argv[1:] if a not in flags]
    for _ in range(30):
        try:
            sock = socket.create_connection(("127.0.0.1", 9999), timeout=600); break
        except OSError:
            time.sleep(1)
    else:
        sys.exit("cannot connect")
    f = sock.makefile("r", encoding="utf-8")
    last = json.loads(f.readline())
    import os
    logf = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "play_log.jsonl"), "a")
    def raw(cmd):
        verb = cmd.split()[0] if cmd.split() else ""
        if pauseguard.is_paused() and verb not in SAFE_PAUSED and verb != "resume":
            sock.sendall(b"resume\n"); json.loads(f.readline()); pauseguard.set_paused(False)
            print("  [auto-resume before", repr(cmd) + "]")
        if verb in ("pause", "resume"): pauseguard.set_paused(verb == "pause")
        sock.sendall((cmd + "\n").encode())
        r = json.loads(f.readline())
        sc = r.get("scene") or {}
        logf.write(json.dumps({"ts": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "cmd": cmd,
                               "scene": sc.get("id"), "scene_name": sc.get("name"), "mode": r.get("mode")},
                              ensure_ascii=False) + "\n"); logf.flush()
        assert r.get("cmd") == cmd, f"out-of-sync: {cmd!r} vs {r.get('cmd')!r}"
        try:
            import track; track.observe(PREV[0], r, cmd)
            if cmd.split()[0] in ("bag", "items"): track.bag_diff(r)
        except Exception as ex: print("  [track error]", ex)
        PREV[0] = r
        return r
    PREV = [last]
    def send(cmd):
        return paced(raw, cmd)
    expanded = []
    for cmd in cmds:
        expanded.append(cmd)
    cmds = expanded
    i = 0
    while i < len(cmds):
        cmd = cmds[i]; i += 1
        if cmd.startswith("@reach"):
            import random
            from collections import Counter
            tgt = int(cmd.split()[1]); verb = cmd.split()[2] if len(cmd.split()) > 2 else "goto"
            used = Counter(); n = 0; r = last; t0 = time.time()
            for step in range(150):
                if time.time() - t0 > 60: print("[reach] TIMEOUT 60s"); break
                r = send(f"{verb} {tgt}")
                while r.get("mode") == "cutscene": r = send("wait 40")
                if r.get("mode") in ("battle", "battle_victory"):
                    r = fight(send, r)
                    if r.get("mode") == "battle": break  # not auto-fighting: stop, leave it to bt.py
                    continue
                te = {e["id"]: e for e in r.get("events") or []}.get(tgt); p0 = r["party"][0]
                g = (r.get("artifacts") or {}).get("goto") or {}
                if r.get("mode") != "explore" or (te and abs(te["x"]-p0["x"]) + abs(te["y"]-p0["y"]) <= 64) or g.get("adjacent"):
                    break
                hops = [h["id"] if isinstance(h, dict) else h for h in g.get("reachable_hops") or []]
                if not hops:
                    hops = [e["id"] for e in r.get("events") or [] if e.get("trigger_mode") == 4 and e.get("kind") == "trigger" and e.get("dist", 99) <= 24]
                if not hops:
                    r = send(random.choice(["ne 2", "nw 2", "se 2", "sw 2"])); continue
                m = min(used[h] for h in hops)
                h = random.choice([h for h in hops if used[h] == m])
                used[h] += 1; n += 1
                r = send(f"goto {h}")
                while r.get("mode") == "cutscene": r = send("wait 40")
                if r.get("mode") in ("battle", "battle_victory"): r = fight(send, r)
            print(f"[reach {tgt}] rides={n} steps={step} err={r.get('error') and r['error'][:100]}")
            last = r
            continue
        if cmd.startswith("@sweep"):
            import os
            vf = os.path.join(os.path.dirname(os.path.abspath(__file__)), "visited.json")
            visited = json.load(open(vf)) if os.path.exists(vf) else {}
            key = str((last.get("scene") or {}).get("id"))
            seen = set(visited.get(key, []))
            skip = set(int(x) for x in cmd.split()[1:])
            todo = []
            for e in last.get("events") or []:
                if e.get("interactable") and e["id"] not in seen and e["id"] not in skip and e.get("kind") != "portal":
                    todo.append(e["id"]); seen.add(e["id"])
            visited[key] = sorted(seen); json.dump(visited, open(vf, "w"))
            new = []
            for t in todo:
                new += [f"talk {t}", "continue"]
            new = [c + " #sw" if c.startswith("talk") else "continue #sw" for c in new]
            cmds[i:i] = new
            print(f"[sweep] {todo}")
            continue
        if cmd.endswith(" #retry"): cmd = cmd[:-7]
        sweeping = cmd.endswith(" #sw")
        if sweeping: cmd = cmd[:-4]
        r = paced(raw, cmd)
        if sweeping and r.get("mode") in ("choice", "shop", "pawnshop", "battle", "menu"):
            rest = [c for c in cmds[i:] if c.endswith(" #sw")]
            ids = [int(c.split()[1]) for c in rest if c.startswith("talk")]
            cmds = cmds[:i] + [c for c in cmds[i:] if not c.endswith(" #sw")]
            import os
            vf = os.path.join(os.path.dirname(os.path.abspath(__file__)), "visited.json")
            v = json.load(open(vf))
            for k in v: v[k] = [x for x in v[k] if x not in ids]
            json.dump(v, open(vf, "w"))
            print(f"[sweep paused: {r.get('mode')}; unvisited {ids}]")
        assert r.get("cmd") == cmd, f"out-of-sync: {cmd!r} vs {r.get('cmd')!r}"
        if r.get("error") and cmd.startswith("talk ") and r.get("error_code") in ("unreachable", "no_target"):
            import os
            vf = os.path.join(os.path.dirname(os.path.abspath(__file__)), "visited.json")
            if os.path.exists(vf):
                v = json.load(open(vf)); tid = int(cmd.split()[1])
                for k in v: v[k] = [x for x in v[k] if x != tid]
                json.dump(v, open(vf, "w"))
            if i < len(cmds) and cmds[i] == "continue": i += 1
            last = r; continue
        if cmd.split()[0] in ("talk", "goto") and not cmd.startswith("goto -") and (r.get("mode") in ("battle", "battle_victory")) and not cmd.endswith(" #retry"):
            r = fight(send, r)
            if r.get("mode") == "explore":
                cmds.insert(i, cmd + " #retry")
        if cmd.endswith(" #retry"): pass
        if r.get("mode") in ("battle", "battle_victory") or ((r.get("battle") or {}).get("active") and r.get("mode") == "dialog"):
            r = fight(send, r)
        if r.get("mode") == "dialog" and not (r.get("battle") or {}).get("active") and ((r.get("prompt") or {}).get("speaker") or not ((r.get("prompt") or {}).get("text") or "").startswith("[")) and not (i < len(cmds) and cmds[i].split()[0] in ("continue", "next", "n", "c")):
            print(f"STORY: {r['prompt']['speaker']}: {r['prompt'].get('text')}  (use tk.py / next)"); del cmds[i:]
        elif r.get("mode") == "dialog" and not (i < len(cmds) and cmds[i].split()[0] in ("continue", "next", "n", "c")):
            cmds.insert(i, "continue")
        if "-f" in flags:
            print(json.dumps(r, ensure_ascii=False)); continue
        out = []
        if r.get("error"):
            out.append(f"!{r.get('error_code')}: {r['error'][:300]}")
        for line in r.get("log") or []:
            s = line if isinstance(line, str) else json.dumps(line, ensure_ascii=False)
            if s.startswith(("[AI]", "[key]", "[shot]", "[walk]", "[goto]")) and not r.get("error"):
                continue
            out.append(s.replace("\n", ""))
        for n in r.get("notices") or []:
            if n.get("kind") not in ("toast",):
                out.append(f"*{n.get('text')}")
            elif any(k in n.get("text", "") for k in ("獲得", "获得", "得到", "升級", "升级", "Obtained", "obtained", "Got ")):
                out.append(f"*{n['text']}")
        p = r.get("prompt")
        if p and p.get("choices"):
            out.append(f"?CHOICE {p.get('text','').replace(chr(10),'')} {p['choices']}")
        if r.get("mode") == "battle" and r.get("battle"):
            b = r["battle"]
            en = [f"{e.get('name')}{e.get('hp','?')}" for e in b.get("enemies", []) if e.get("alive", True)]
            out.append(f"BATTLE enemies={en}")
        out = [o for o in out if "no dialogue/victory prompt active" not in o]
        if out:
            print(f"[{cmd}] " + " | ".join(out))
        last = r
    r = last
    sc = r.get("scene") or {}
    party = " ".join(f"{p['name']}L{p['level']}:{p['hp']}/{p['max_hp']},{p['mp']}/{p['max_mp']}" for p in r.get("party") or [])
    p0 = (r.get("party") or [{}])[0]
    print(f"== {r.get('mode')} s{sc.get('id')}:{sc.get('name')} ({p0.get('x')},{p0.get('y')}) ${r.get('cash')} {party} walk={r.get('walkable_dist')}")
    if r.get("menu") and r.get("mode") in ("menu", "title", "shop"):
        print("menu:", json.dumps(r["menu"], ensure_ascii=False)[:600])
    if r.get("battle"):
        print("battle:", json.dumps(r["battle"], ensure_ascii=False)[:1200])
    if "-e" in flags:
        print("ev: " + "; ".join(f"{e['id']}{'*' if e.get('interactable') else ''}{e.get('kind')[0]}:{(e.get('hint') or '').replace('sprite=','s')[:22]}@{e.get('dir')}{e.get('dist')}" for e in (r.get("events") or [])[:18]))
    if "-m" in flags and r.get("minimap"):
        mm = r["minimap"]
        print("\n".join(mm["grid"]) if isinstance(mm, dict) else mm)

PACE = 1.6   # base seconds per dialogue page
PER_CHAR = 0.07
def paced(raw, cmd):
    """Replace 'continue' with line-by-line 'next' so spectators can read."""
    if cmd.split()[0] not in ("continue", "c"):
        return raw(cmd)
    logs = []; r = None; t0 = time.time()
    for _ in range(80):
        cur = raw("look") if r is None else r
        p = cur.get("prompt") or {}
        if cur.get("mode") != "dialog" or p.get("choices") or time.time() - t0 > 240:
            break
        text = p.get("page_text") or p.get("text") or ""
        sp = p.get("speaker") or ""
        logs.append((f"{sp}: " if sp else "") + text.replace("\n", " "))
        time.sleep(PACE + PER_CHAR * len(text))
        r = raw("next")
        logs += [l for l in r.get("log") or [] if not l.startswith("[") and "：" not in l[:0]]
    if r is None:
        r = raw(cmd)  # victory screens / nothing to read
    else:
        r = dict(r); r["log"] = logs; r["cmd"] = cmd
    return r

LOOT = ("經驗", "经验", "升", "得到", "獲得", "获得", "學會", "学会", "金錢", "金钱", "文錢", "EXP", "Exp", "exp", "Obtain", "obtain", "Got ", "got ", "Learn", "learn", "Level", "level up", "Wen", "item", "Item")
SEENUI = []; LV0 = {}; SHOT = set()
BOSS = ("Half-Serpent", "Demon", "Hydra", "Ling'er", "King", "Queen", "Zhixiu", "Master")
BEE = [12]
# s26 (老邢: "basically auto-attack"): per-enemy tactics. focus = kill first; avoid = flee on sight; spell = Ling'er's best single spell.
# Weaknesses are filled in from maps/battles.jsonl (every action + its feed lines, recorded by rec()).
# danger=N: in frugal mode, flee when N or more of these are in the pack (no MP to kill them, poison costs more than the EXP).
ENEMY = {"Cleaver Hag": dict(focus=1, avoid=1, danger=1, note="~400 HP cost to beat"),
         "Zombie": dict(danger=3, note="poisons on every hit (551/552/553): kill fast with group spells, Purify after"),
         "Crouching Arhat": dict(note="Wind Spell 26-51, HP 400-500, no poison: cheap fight"),
         "Flying Head": dict(danger=2, note="s64 packs of 3, hit hard, poison"),
         "Ghost Lantern": dict(focus=0, note="free kill")}
# s27: the game was in Chinese mode and the English keys never matched (frugal mode fought a Cleaver Hag pack). Chinese aliases:
for _zh, _en in (("菜刀婆婆", "Cleaver Hag"), ("僵尸", "Zombie"), ("殭屍", "Zombie"), ("灯笼", "Ghost Lantern"), ("燈籠", "Ghost Lantern")): ENEMY[_zh] = ENEMY[_en]
STOLE = set()  # (enemy slot) already stolen from this battle; reset in fight()
def tactic(e): return next((v for k, v in ENEMY.items() if k in (e.get("name") or "")), {})
def rec(b, act, r2):  # append one battle action + result to maps/battles.jsonl
    import os
    try:
        en = [e.get("name") for e in b.get("enemies") or [] if e.get("alive")]
        with open(os.path.join(os.path.dirname(os.path.realpath(__file__)), "maps", "battles.jsonl"), "a") as fh:
            fh.write(json.dumps({"t": int(time.time()), "en": en, "who": b.get("prompting"), "act": act,
                                 "log": [l for l in (r2.get("log") or []) if isinstance(l, str)][:12], "err": r2.get("error")}, ensure_ascii=False) + "\n")
    except Exception: pass
NOITEM = set()  # item ids the engine refused (none left); s21: choose() kept sending Meng Po's Soup with 0 in the bag
POISON_ITEM = {552: 75}  # s26: Glutinous Rice cures Corpse (552); Cleansing Talisman (64) cures Crimson/Corpse/Miasma
POISON_TICK = {551: 7, 552: 12, 553: 20}  # s25: HP lost per hero per BATTLE round (no drain in the field)
def frugal():  # s27: frugal far from restock. s26's choose() spent all MP on group spells in 4 trash fights.
    # s36: frugal is the DEFAULT (PAL_FRUGAL=0 turns it off). Forgetting PAL_FRUGAL=1 burned Li's MP on trash twice (s26, s35).
    import os; return os.environ.get("PAL_FRUGAL", "1") != "0"
def aoe_ok(heroes, ens):  # s36: frugal still clears a DANGEROUS pack in one round (Samadhi Fire 328 / Sword-Qi Finger 337, s25/s34):
    # one round of group spells is cheaper than a long poison fight or a flee that costs 100-290 HP (s24).
    if len(ens) < 3: return False
    danger = len(ens) >= 4 or any(v.get("danger") and sum(k in (e.get("name") or "") for e in ens) >= v["danger"] for k, v in ENEMY.items())
    can = any(not x.get("ko") and ((x.get("role_id") == 1 and x["mp"] >= 26) or (x.get("role_id") == 2 and x["mp"] >= 25)) for x in heroes)
    return danger and can
SCAN = [False]  # s42: set by fight(auto=True) = a fight started inside a dfs/nav/go/path scan
def scan_choose(h, heroes, low, hurt, pois, tgt):
    # s42 (main agent / 老邢): scan-time fights in s41 still burned 40 of Ling'er's MP in frugal mode (Guanyin 297 on one
    # low hero, Samadhi Fire on 3-packs, post-fight 297). Ling'er's MP is the party bottleneck far from a shop, so a fight
    # met by an explorer gets plain attacks only; Li's cheap Qi Heal 296 (6 MP) covers a low hero; Ling'er spends MP only
    # on Five-Qi (2+ heroes low) or Purify. Everything else (bosses, real packs) is played by hand with bt.py/hb.py.
    rid = h.get("role_id")
    if rid == 1:
        if len(low) >= 2 and h["mp"] >= 40: return "magic 300"
        if pois and h["mp"] >= 7: return f"magic 306 {pois[0]['idx']}"
    if rid == 0 and low and h["mp"] >= 6: return f"magic 296 {low[0]['idx']}"
    return f"attack {tgt}"
COOP = [os.environ.get('PAL_COOP', '1') != '0']
def choose(b, party=None):
    heroes = b.get("heroes") or []; idx = b.get("prompting")
    pz = {p.get("idx"): p.get("poisons") or [] for p in party or []}
    for x in heroes: x.setdefault("poisons", pz.get(x.get("idx"), []))
    h = next((x for x in heroes if x.get("idx") == idx), None)
    ens = [e for e in b.get("enemies") or [] if e.get("alive")]
    tgt = min(ens, key=lambda e: ((e.get("hp") or 0), e["slot"]))["slot"] if ens else 0  # fair mode: hp None -> focus lowest slot
    fo = [e for e in ens if tactic(e).get("focus")]
    if fo: tgt = fo[0]["slot"]  # s26: everyone hits the same dangerous enemy first
    alive = [x for x in heroes if not x.get("ko")]
    low = sorted([x for x in alive if x["hp"] < x["max_hp"] * 0.45], key=lambda x: x["hp"] / x["max_hp"])
    hurt = [x for x in alive if x["hp"] < x["max_hp"] * 0.6]
    pois = sorted([x for x in alive if x["poisons"]], key=lambda x: -sum(POISON_TICK.get(q, 10) for q in x["poisons"]))
    if not h: return f"attack {tgt}"
    ko = [x for x in heroes if x.get("ko")]
    rev = next((i for i in (97, 95) if i not in NOITEM), None)  # Meng Po's Soup (50% HP), then Soul-Reviving Incense (10%)
    if ko and rev: return f"item {rev} {ko[0]['idx']}"
    if any(tactic(e).get("avoid") for e in ens) and not any(k in (e.get("name") or "") for e in ens for k in BOSS): return "flee"  # all three flee
    isboss = any(k in (e.get("name") or "") for e in ens for k in BOSS)
    aoe = frugal() and not isboss and aoe_ok(heroes, ens) and not SCAN[0]
    if frugal() and not isboss and not aoe:
        for k, v in ENEMY.items():
            if v.get("danger") and sum(k in (e.get("name") or "") for e in ens) >= v["danger"]: return "flee"
    tough = any((e.get("max_hp") or 0) >= 250 for e in ens) or len(ens) >= 4 or isboss
    if SCAN[0] and not isboss: return scan_choose(h, heroes, low, hurt, pois, tgt)
    if h.get("role_id") == 4 and COOP[0] and not low and sum(1 for x in alive) >= 2 and h["hp"] >= h["max_hp"] * 0.35 and (tough or len(ens) >= 2): return "coop"  # s120: Earth pearl on A-Nu + Wind pearl on Li: Mountain God coop = 1150 to ALL enemies, no MP (costs ~66 HP each)
    if h.get("role_id") == 3:  # s141: Empress Wu (role 3): heal 299 (500 HP), revive 302, cure 308, AoE gods 320/315/325/389/336 (~65 MP), Dream Snake 295 (99 MP, party buff)
        if low and h["mp"] >= 40: return f"magic 299 {low[0]['idx']}"
        if pois and h["mp"] >= 10: return f"magic 308 {pois[0]['idx']}"
        if (isboss or tough or len(ens) >= 2) and h["mp"] >= 68 + 80: return "magic 320"
        if h["mp"] >= 68 + 200: return "magic 320"
        return f"attack {tgt}"
    if h.get("role_id") == 4:  # s120: A-Nu (role 4): heal 299 (500 HP), cure 308, Wasp Swarm 353 AoE, Inferno 329 / Skybolt 318 single
        if low and h["mp"] >= 40: return f"magic 299 {low[0]['idx']}"
        if pois and h["mp"] >= 10: return f"magic 308 {pois[0]['idx']}"
        if (len(ens) >= 2) and h["mp"] >= 18 + 40: return "magic 353"
        if (isboss or tough) and h["mp"] >= 33 + 40: return f"magic 329 {tgt}"
        if h["mp"] >= 28 + 80: return f"magic 318 {tgt}"
        return f"attack {tgt}"
    if h.get("role_id") == 1:
        # s25: poison ticks were 80% of tomb damage and her heals/fire are the party's real weapons (s24 "heals only" rule was wrong)
        if len(hurt) >= 2 and h["mp"] >= 40: return "magic 300"
        if low and h["mp"] >= 10: return f"magic 297 {low[0]['idx']}"
        if pois and len(ens) <= 2 and h["mp"] >= 7: return f"magic 306 {pois[0]['idx']}"
        if aoe and h["mp"] >= 26: return "magic 328"
        if frugal() and not isboss:  # heals and cures only
            if pois and h["mp"] >= 7: return f"magic 306 {pois[0]['idx']}"
            return f"attack {tgt}"
        if len(ens) >= 3 and h["mp"] >= 16 + 10: return "magic 328"
        if (len(ens) >= 2 or isboss) and h["mp"] >= 7 + 10: return f"magic 316 {tgt}"
        if pois and h["mp"] >= 7: return f"magic 306 {pois[0]['idx']}"
        return f"attack {tgt}"
    if h.get("role_id") == 2:
        if low and h["mp"] >= 18 and low[0]["hp"] < low[0]["max_hp"] * 0.4: return f"magic 298 {low[0]['idx']}"
        if aoe and h["mp"] >= 25: return "magic 337"
        if frugal() and not isboss: return f"attack {tgt}"
        if h["mp"] >= 18 and isboss: return f"magic 340 {tgt}"
        if len(ens) >= 3 and h["mp"] >= 7 + 18: return "magic 337"  # s25: Sword-Qi Finger 7 MP hits all; old >=180 gate never fired
        if h["mp"] >= 40 and tough: return f"magic 344 {tgt}"  # s24: Coin Dart = 1 MP + 500 Wen
        return f"attack {tgt}"
    boss = isboss or any((e.get("max_hp") or 0) >= 250 for e in ens)
    if frugal() and not isboss: boss = False; BEE[0] = 0  # Li: no Sword Control / bees / steal, keep MP for Qi Heal
    if boss and h["mp"] >= 28 and not low: return f"magic 349 {tgt}"
    if len(ens) >= 4 and not low and BEE[0] > 0: BEE[0] -= 1; return "item 115"
    if low and h["mp"] >= 40 and low[0]["hp"] < low[0]["max_hp"] * 0.35: return f"magic 296 {low[0]['idx']}"
    # s45: Ling'er left the party (story); Li knows Spirit Renewal 298 (220 HP, 18 MP) now. Without this line Li fell
    # through to ITEMHEAL and burned the last Wound Salve and a Royal Jelly on trash fights in s80.
    if low and h["mp"] >= 18: return f"magic 298 {low[0]['idx']}"
    if low and not any(x.get("role_id") == 1 and x["mp"] >= 10 and not x.get("ko") for x in heroes):
        return "ITEMHEAL"
    # s26: Li has ~3 MP; with no Ling'er MP to Purify, he spends cure items on heavy poison (>=19 HP/round on one hero)
    lingmp = any(x.get("role_id") == 1 and x["mp"] >= 7 and not x.get("ko") for x in heroes)
    heavy = [x for x in pois if sum(POISON_TICK.get(q, 10) for q in x["poisons"]) >= 19]
    if heavy and not lingmp:
        q = heavy[0]["poisons"]; it = POISON_ITEM.get(q[0]) if len(q) == 1 else None
        for i in ([it] if it else []) + [64]:
            if i not in NOITEM: return f"item {i} {heavy[0]['idx']}"
    if boss and h["mp"] >= 10: return f"magic 345 {tgt}"
    # s26: Cloud-Stealing Hand once per enemy when nobody is hurt (loot table goes into items.md)
    st = next((e for e in ens if e["slot"] not in STOLE), None)
    if st and h["mp"] >= 9 and not low and not frugal() and len(ens) <= 2:
        STOLE.add(st["slot"]); return f"magic 377 {st['slot']}"
    return f"attack {tgt}"
def fight(send, r, auto=False):
    import os
    # s33: auto-fight is OPT-IN. Forgetting PAL_NOFIGHT made a bare pal.py call fight on its own in s22, s24 and s32
    # (s32 burned half of Ling'er's MP). Now pal.py only fights with PAL_FIGHT=1, or when a walker that is meant to
    # fight (nav/dfs/go/path) passes auto=True. PAL_NOFIGHT=1 still overrides everything.
    if os.environ.get("PAL_NOFIGHT") or not (auto or os.environ.get("PAL_FIGHT")):
        print("  [BATTLE started: not auto-fighting (set PAL_FIGHT=1 to opt in); play it with bt.py]"); return r
    names = [e.get("name") for e in (r.get("battle") or {}).get("enemies", [])]
    SCAN[0] = bool(auto) and frugal() and not os.environ.get("PAL_SCANFULL")  # s42: scan fights = plain attacks (scan_choose)
    import track; track.enemies(names)
    STOLE.clear(); LV0.clear(); LV0.update({p["name"]: p.get("level") for p in r.get("party") or []})
    msgs = []
    t0 = time.time()
    for _ in range(120):
        if time.time() - t0 > 90: print("[fight] TIMEOUT"); break
        m = r.get("mode")
        if m == "dialog" and not (r.get("battle") or {}).get("active") and ((r.get("prompt") or {}).get("speaker") or not ((r.get("prompt") or {}).get("text") or "").startswith("[")):
            msgs.append("STOP at story dialog: " + (r["prompt"]["speaker"] + ": " + (r["prompt"].get("text") or ""))[:120]); break
        if m in ("dialog", "victory", "battle_victory"):
            # level-up UI hunt (老邢 wants a screenshot): note every victory-phase view, shoot once per new level
            uv = (m, r.get("ui_view"), ((r.get("prompt") or {}).get("text") or "")[:40].replace("\n", " "))
            if uv not in SEENUI: SEENUI.append(uv); msgs.append(f"[ui {uv}]")
            lv = {p["name"]: p.get("level") for p in r.get("party") or []}
            up = [n for n, l in lv.items() if l and LV0.get(n) and l > LV0[n] and (n, l) not in SHOT]
            txt = json.dumps(r.get("log") or [], ensure_ascii=False) + json.dumps(r.get("prompt") or {}, ensure_ascii=False)
            if up or any(k in txt for k in ("升級", "升级", "Level up", "level up", "Level Up", "LEVEL")):
                for n in up or ["?"]: SHOT.add((n, lv.get(n)))
                fn = f"levelup_{'_'.join(x.split()[0] for x in up) or 'x'}_{time.strftime('%H%M%S')}.png"
                send(f"shot {fn}"); msgs.append(f"★ LEVEL UP {up} shot {fn} (copy to blog/shots/)")
            r = send("next")
            for l in r.get("log") or []:
                if isinstance(l, str) and any(k in l for k in LOOT): msgs.append(l.replace("\n", ""))
            continue
        if m != "battle":
            break
        b = r.get("battle") or {}
        act = choose(b, r.get("party"))
        if act == "ITEMHEAL":
            r2 = None
            for it in ("金創藥", "蜂王蜜", "鼠兒果", "醃肉", "止血草", "水果"):
                r2 = send(f"item {it}")
                if not r2.get("error"): break
            if r2.get("error"): r2 = send("attack")
            r = r2; continue
        r2 = send(act); rec(b, act, r2)
        if r2.get("error") and act.startswith("item "): NOITEM.add(int(act.split()[1])) if act.split()[1].isdigit() else None
        if r2.get("error") and act != "attack":
            r2 = send("attack")
        if r2.get("error") and "attack" in (r2.get("cmd") or ""):
            r2 = send("continue")
            if r2.get("error"): r2 = send("wait 10")
        r = r2
        for l in r.get("log") or []:
            if isinstance(l, str) and any(k in l for k in LOOT): msgs.append(l.replace("\n", ""))
    for _ in range(4):  # s26 field heal: Li has no MP; ask Ling'er (300 all / 297) and Yueru (298). Never Li.
        if r.get("mode") != "explore": break
        pt = r.get("party") or []
        # s45 (v0.6.12): every victory now restores 50% of missing HP/MP (verified: Li MP 128->211/294), so the next
        # win tops the party up for free; field-heal only a hero below 45% (was 60%) and keep MP for real emergencies.
        low = sorted([p for p in pt if p["hp"] < p["max_hp"] * 0.45], key=lambda p: p["hp"] / p["max_hp"])
        if not low: break
        ling = next((p for p in pt if p.get("role_id") == 1 and p["hp"] > 0), None)
        yue = next((p for p in pt if p.get("role_id") == 2 and p["hp"] > 0), None)
        li = next((p for p in pt if p.get("role_id") == 0 and p["hp"] > 0), None)
        if SCAN[0]:  # s42: after a scan fight, Li's 296 (6 MP) or Yueru's 298; Ling'er only for Five-Qi on 2+ low heroes
            if li and li["mp"] >= 6: c = f"magic 296 {low[0]['idx']} {li['idx']}"
            elif yue and yue["mp"] >= 18: c = f"magic 298 {low[0]['idx']} {yue['idx']}"
            elif len(low) >= 2 and ling and ling["mp"] >= 40: c = f"magic 300 {low[0]['idx']} {ling['idx']}"
            else: break
        elif li and li["mp"] >= 60: c = f"magic 296 {low[0]['idx']} {li['idx']}"  # s30: Li has MP now; spare Ling'er (the MP bottleneck)
        elif len(low) >= 2 and ling and ling["mp"] >= 40: c = f"magic 300 {low[0]['idx']} {ling['idx']}"
        elif ling and ling["mp"] >= 10 + 7: c = f"magic 297 {low[0]['idx']} {ling['idx']}"
        elif yue and yue["mp"] >= 18: c = f"magic 298 {low[0]['idx']} {yue['idx']}"
        else: break
        r2 = send(c); msgs.append(f"[heal {c}{' ERR ' + str(r2.get('error')) if r2.get('error') else ''}]")
        if r2.get("error"): break
        r = r2
    if r.get("mode") == "explore":
        import track; r0 = r; track.bag_diff(send("bag")); r = r0
    hp = " ".join(f"{p['name']}:{p['hp']}/{p['max_hp']}" for p in r.get("party") or [])
    print(f"  [FIGHT vs {names}] -> {r.get('mode')} {hp} {' | '.join(dict.fromkeys(msgs))[:400]}")
    return r

if __name__ == "__main__":
    main()
