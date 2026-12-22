# fightloop.py: s104 solo Li battle loop (magic 345 on first live enemy, 296 when HP<60%). WARNING: 296 heals only 75 HP, two Birdmen deal ~130/turn, so heal-spam lost 2 fights (retry OK): heal to full BEFORE walking into a trigger, and use Immortal Peach in fights.
import json,socket,sys,time
sys.path.insert(0,'/home/xuan/Projects/test/blog/tools'); import nogoto
s=socket.create_connection(("127.0.0.1",9999),timeout=60);f=s.makefile("r");f.readline()
def q(c): s.sendall((c+"\n").encode()); return json.loads(f.readline())
t0=time.time()
while time.time()-t0<120:
    r=q('look'); m=r.get('mode')
    if m=='battle':
        b=r['battle']; h=r['party'][0]
        if h['hp']<h['max_hp']*0.6: print('LOWHP',h['hp']); q('magic 296 0'); time.sleep(1.2); continue
        al=[e['slot'] for e in b['enemies'] if e['alive']]
        if al: q(f'magic 345 {al[0]}')
        time.sleep(1.2)
    elif m=='battle_victory' or (m and 'battle' in m): q('next'); time.sleep(.5)
    else: break
r=q('look'); print(r['mode'],r['party'][0]['hp'],r['party'][0]['x'],r['party'][0]['y'])
