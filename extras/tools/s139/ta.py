# ta.py id [id...]: talk to each event id (talk walks there), print dialogue "s t speaker: text"; stops on choice/battle/scene change. Appends to s139/dlg.txt.
import json,socket,sys,time,os
s=socket.create_connection(("127.0.0.1",9999),timeout=30);f=s.makefile("r",encoding="utf-8"); f.readline()
def raw(c): s.sendall((c+"\n").encode()); return json.loads(f.readline())
L=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'dlg.txt'),'a')
t0=time.time(); sc=raw('look')['scene']['id']
for i in sys.argv[1:]:
    if time.time()-t0>100: print('timeout'); break
    r=raw(f'talk {i}')
    if r.get('error'): print(i,'!',r['error'][:70]); continue
    n=0
    while r.get('mode')=='dialog' and n<40:
        p=r.get('prompt') or {}; line=f"s{r['scene']['id']} t{r.get('tick')} {p.get('speaker') or ''}: {p.get('text')}"
        print(i,line,flush=True); L.write(line+'\n'); n+=1
        if p.get('choices'): print('CHOICES',p['choices']); sys.exit()
        r=raw('next')
    if r.get('mode') not in ('explore','dialog') or r['scene']['id']!=sc: print('STOP',r.get('mode'),r['scene']); break
    if n==0: print(i,'(nothing)',r.get('mode'))
p=r['party'][0]; print('at',p['x'],p['y'],r['mode'])
