# boss2.py (S158 attempt 2 vs Moon Cult Leader): T1 Ling'er Serpent's Dream 295 (Nuwa form, all stats up);
# heals: Ling'er Five-Qi 300 when anyone <55%, A-Nu Vital Restoration 299 on the lowest <40%, A-Nu revive 302 on KO;
# damage: Li Sword God 363, A-Nu All-or-Nothing Toss 394 (1 MP, costs Wen; we hold ~298k), Ling'er War God 351.
import json, socket, time, sys
s = socket.create_connection(("127.0.0.1", 9999), timeout=60); f = s.makefile("r", encoding="utf-8")
def raw(c): s.sendall((c + "\n").encode()); return json.loads(f.readline())
t0 = time.time(); T=float(sys.argv[1]) if len(sys.argv)>1 else 300; dreamt=False; rnd=0; shield={}; li_turns=0
while time.time() - t0 < T:
    r = raw("look"); b = r.get("battle") or {}
    if r.get("mode") == "dialog" and b.get("heroes"):
        print("  dlg:", (r.get("prompt") or {}).get("text")); raw("next"); time.sleep(0.4); continue
    if r.get("mode") != "battle": print("end", r.get("mode"), (r.get("prompt") or {}).get("text"), "cash", r.get("cash")); break
    p = b.get("prompting"); hs = b.get("heroes") or []
    h = next((x for x in hs if x["idx"] == p), None)
    if h is None: time.sleep(0.4); continue
    es=[e for e in b.get("enemies") or [] if e.get("alive")]
    boss = next((e['slot'] for e in es if 'Leader' in e['name'] or 'Demon Beast' in e['name']), es[0]['slot'] if es else 0)
    alive=[x for x in hs if not x.get("ko")]
    low = sorted([x for x in alive if x["hp"] < x["max_hp"] * 0.55], key=lambda x:x['hp'])
    vlow = [x for x in low if x["hp"] < x["max_hp"] * 0.40]
    ko = [x for x in hs if x.get("ko")]
    n = h["name"]
    if n.startswith("Zhao"):
        if not dreamt and h['mp']>=99: c="magic 295"; dreamt=True
        elif h['mp'] < 130: c=f"use 109 {p}"
        elif len(low)>=2 or (low and low[0]['hp']<0.35*low[0]['max_hp']): c="magic 300"
        else: c=f"magic 351 {boss}"
    elif n.startswith("Li"):
        li_turns+=1
        conf=[x for x in alive if any(st.get('name') in ('confused','mad','sleep','bind','silence') for st in (x.get('statuses') or [])) and not x['name'].startswith('Li')]
        need=[x for x in alive if li_turns-shield.get(x['idx'],-99) >= 8]
        need.sort(key=lambda x: {'Zhao':0,'A-Nu':1}.get(x['name'][:4] if x['name'].startswith('Zhao') else x['name'][:4],2))
        if h['mp'] < 70: c=f"use 131 {p}"
        elif conf: c=f"magic 307 {conf[0]['idx']}"
        elif need: c=f"magic 310 {need[0]['idx']}"; shield[need[0]['idx']]=li_turns
        elif len(vlow)>=1 and not low[0]['name'].startswith('A-Nu'): c=f"magic 299 {vlow[0]['idx']}"
        elif len(low)>=2 and any(x['name'].startswith('Zhao') and x.get('ko') for x in hs): c="use 62"
        else: c=f"magic 363 {boss}"
    else:
        if ko and h['mp']>=30: c=f"magic 302 {ko[0]['idx']}"
        elif vlow and h['mp']>=40: c=f"magic 299 {vlow[0]['idx']}"
        elif h['mp'] < 45: c=f"use 131 {p}"
        else: c=f"magic 394 {boss}"
    r = raw(c)
    print(n[:5], c, "|", " ".join(f"{x['name'][:3]}{x['hp']}/{x['mp']}{'KO' if x.get('ko') else ''}{x.get('statuses') or ''}" for x in hs), "|", " ".join(f"{e['slot']}{e['name']}{e.get('statuses') or ''}" for e in es), "$",r.get('cash'), (r.get("error") or "")[:80], flush=True)
    time.sleep(0.5)
