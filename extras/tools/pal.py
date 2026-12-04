#!/usr/bin/env python3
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
                if r.get("mode") in ("battle", "battle_victory"): r = fight(send, r); continue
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
NOITEM = set()  # item ids the engine refused (none left); s21: choose() kept sending Meng Po's Soup with 0 in the bag
def choose(b):
    heroes = b.get("heroes") or []; idx = b.get("prompting")
    h = next((x for x in heroes if x.get("idx") == idx), None)
    ens = [e for e in b.get("enemies") or [] if e.get("alive")]
    tgt = min(ens, key=lambda e: ((e.get("hp") or 0), e["slot"]))["slot"] if ens else 0  # fair mode: hp None -> focus lowest slot
    low = sorted([x for x in heroes if not x.get("ko") and x["hp"] < x["max_hp"] * 0.45], key=lambda x: x["hp"] / x["max_hp"])
    if not h: return f"attack {tgt}"
    ko = [x for x in heroes if x.get("ko")]
    rev = next((i for i in (97, 95) if i not in NOITEM), None)  # Meng Po's Soup (50% HP), then Soul-Reviving Incense (10%)
    if ko and rev: return f"item {rev} {ko[0]['idx']}"
    tough = any((e.get("max_hp") or 0) >= 250 for e in ens) or len(ens) >= 4 or any(k in (e.get("name") or "") for e in ens for k in BOSS)
    if h.get("role_id") == 1:
        if low and h["mp"] >= 10: return f"magic 297 {low[0]['idx']}"
        isboss = any(k in (e.get("name") or "") for e in ens for k in BOSS)
        # s24: her 297 heal is the party's ONLY healing (no shops/beds in reach): no attack spells at all
        return f"attack {tgt}"
    if h.get("role_id") == 2:
        if low and h["mp"] >= 18 and low[0]["hp"] < low[0]["max_hp"] * 0.4: return f"magic 298 {low[0]['idx']}"
        if h["mp"] >= 18 and any(k in (e.get("name") or "") for e in ens for k in BOSS): return f"magic 340 {tgt}"
        if h["mp"] >= 180 and len(ens) >= 4: return "magic 337"  # s19: no shops near the tomb, MP is the only healing
        if h["mp"] >= 40 and tough: return f"magic 344 {tgt}"  # s24: Coin Dart = 1 MP + 500 Wen; we have $18k and nothing to buy
        return f"attack {tgt}"
    boss = any(k in (e.get("name") or "") for e in ens for k in BOSS) or any((e.get("max_hp") or 0) >= 250 for e in ens)
    if boss and h["mp"] >= 28 and not low: return f"magic 349 {tgt}"
    if len(ens) >= 4 and not low and BEE[0] > 0: BEE[0] -= 1; return "item 115"
    if low and h["mp"] >= 40 and low[0]["hp"] < low[0]["max_hp"] * 0.35: return f"magic 296 {low[0]['idx']}"
    if low and not any(x.get("role_id") == 1 and x["mp"] >= 10 and not x.get("ko") for x in heroes):
        return "ITEMHEAL"
    if boss and h["mp"] >= 10: return f"magic 345 {tgt}"
    return f"attack {tgt}"
def fight(send, r):
    import os
    if os.environ.get("PAL_NOFIGHT"):  # s22: a bare `look` auto-fought (and lost) a zombie that bumped into us
        print("  [BATTLE started: PAL_NOFIGHT set, leaving it to bt.py]"); return r
    names = [e.get("name") for e in (r.get("battle") or {}).get("enemies", [])]
    import track; track.enemies(names)
    LV0.clear(); LV0.update({p["name"]: p.get("level") for p in r.get("party") or []})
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
        act = choose(b)
        if act == "ITEMHEAL":
            r2 = None
            for it in ("金創藥", "蜂王蜜", "鼠兒果", "醃肉", "止血草", "水果"):
                r2 = send(f"item {it}")
                if not r2.get("error"): break
            if r2.get("error"): r2 = send("attack")
            r = r2; continue
        r2 = send(act)
        if r2.get("error") and act.startswith("item "): NOITEM.add(int(act.split()[1])) if act.split()[1].isdigit() else None
        if r2.get("error") and act != "attack":
            r2 = send("attack")
        if r2.get("error") and "attack" in (r2.get("cmd") or ""):
            r2 = send("continue")
            if r2.get("error"): r2 = send("wait 10")
        r = r2
        for l in r.get("log") or []:
            if isinstance(l, str) and any(k in l for k in LOOT): msgs.append(l.replace("\n", ""))
    for _ in range(4):
        if r.get("mode") != "explore": break
        low = [p for p in r.get("party") or [] if p["hp"] < p["max_hp"] * 0.55]
        li = next((p for p in r.get("party") or [] if p.get("role_id") == 0), None)
        if not low or not li: break
        if li.get("mp", 0) >= 60: r = send(f"magic 296 {low[0]['idx']} {li['idx']}")
        else: r = send(f"use 99 {low[0]['idx']}")
    if r.get("mode") == "explore":
        import track; r0 = r; track.bag_diff(send("bag")); r = r0
    hp = " ".join(f"{p['name']}:{p['hp']}/{p['max_hp']}" for p in r.get("party") or [])
    print(f"  [FIGHT vs {names}] -> {r.get('mode')} {hp} {' | '.join(dict.fromkeys(msgs))[:400]}")
    return r

if __name__ == "__main__":
    main()
