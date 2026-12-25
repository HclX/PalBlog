# boss.py [maxturns]: hand-written boss policy for 2-hero A-Nu+Li. Logs every turn (HP, action, battle log). Stops at victory/defeat/dialog, 300 s cap.
# A-Nu: heal (299) the lowest if <50%, revive (302) a KO'd Li, else coop. Li: heal if someone <40%, else FIN (env FIN=1 or after N turns) Wine God 370, else Sword God 363.
import json,socket,time,sys,os
s=socket.create_connection(('127.0.0.1',9999),timeout=60);f=s.makefile('r');f.readline()
def raw(c): s.sendall((c+"\n").encode()); return json.loads(f.readline())
N=int(sys.argv[1]) if len(sys.argv)>1 else 40; FINT=int(os.environ.get('FINT','99'))
L=open('~/Projects/test/blog/s137/boss_log.txt','a'); t0=time.time(); n=0; r=raw('look')
while time.time()-t0<300 and n<N:
    m=r.get('mode'); b=r.get('battle') or {}
    if m!='battle':
        if m=='dialog' and b.get('active'): print('  ',(r.get('prompt') or {}).get('text')); r=raw('next'); continue
        break
    pi=b.get('prompting')
    if pi is None: time.sleep(0.4); r=raw('look'); continue
    H=b['heroes']; me=H[pi]; ko=[h for h in H if h['ko']]; low=min((h for h in H if not h['ko']),key=lambda h:h['hp']/h['max_hp'])
    if me['role_id']==4:
        if ko and me['mp']>=30: act=f"magic 302 {ko[0]['idx']}"
        elif low['hp']<low['max_hp']*0.5 and me['mp']>=40: act=f"magic 299 {low['idx']}"
        elif not ko and all(h['hp']>=h['max_hp']*0.4 for h in H): act='coop'
        else: act='magic 329 0'
    else:
        if ko and me['mp']>=40: act=f"item 96 {ko[0]['idx']}"
        elif low['hp']<low['max_hp']*0.4 and me['mp']>=40: act=f"magic 299 {low['idx']}"
        elif n>=FINT or os.environ.get('FIN'): act='magic 370 0'
        else: act='magic 363 0'
    hp=' '.join(f"{h['name'].split()[0]}:{h['hp']}/{h['mp']}{'KO' if h['ko'] else ''}{h['statuses'] or ''}" for h in H)
    en=[(e['name'],e['alive'],e['statuses']) for e in b['enemies']]
    r=raw(act)
    if r.get('error'): print('  ERR',r['error'][:100]); r=raw('attack 0')
    n+=1; line=f"T{n} {hp} {en} -> {act} | {' / '.join(str(l)[:90] for l in (r.get('log') or []))[:400]}"
    print(line,flush=True); L.write(line+'\n'); time.sleep(0.3)
print('END',r.get('mode'),(r.get('prompt') or {}).get('text'),[(p['name'],p['hp']) for p in r['party']])
