# hand-policy for the 八头蛇 fight (v2: re-look after every command so the actor is right)
# Usage: in the Eight-headed Snake fight (s231/s233) run it; won 15+ fights in s142 (Li 310 shield on Wu first, then Li 363 + Wu 320, heals at 70-75%). Li Wine God 370 needs wine (酒不足) = useless now.
import json,socket,time
s=socket.create_connection(('127.0.0.1',9999),timeout=30);f=s.makefile('r')
def raw(c): s.sendall((c+"\n").encode()); return json.loads(f.readline())
st={'wu0':0,'li0':1,'dew':1,'li370b':0}
def decide(me,H):
    ko=[h for h in H if h['ko'] or h['hp']<=0]; alive=[h for h in H if h not in ko]
    low=min(alive,key=lambda h:h['hp']/h['max_hp'])
    if me['role_id']==3:
        if st['wu0']: st['wu0']=0; return 'magic 295'
        if ko and me['mp']>=30: return 'magic 302 %d'%ko[0]['idx']
        if me['hp']<me['max_hp']*0.75 and me['mp']>=40: return 'magic 299 %d'%me['idx']
        if low['hp']<low['max_hp']*0.6 and me['mp']>=40: return 'magic 299 %d'%low['idx']
        if me['mp']<120: return 'item 107 %d'%me['idx']
        if me['mp']>=250: return 'magic 320'
        return 'attack 0'
    if ko and st.get('lant',1): st['lant']=0; return 'item 96 %d'%ko[0]['idx']
    if ko and st.get('pup',1): st['pup']=0; return 'item 152 %d'%ko[0]['idx']
    if st['li0']: st['li0']=0; return 'magic 310 0'
    wu=[h for h in H if h['role_id']==3]
    if wu and not ko and wu[0]['hp']<wu[0]['max_hp']*0.7 and me['mp']>=40: return 'magic 299 %d'%wu[0]['idx']
    if low['hp']>=low['max_hp']*0.45: return 'magic 363'
    if low['hp']<low['max_hp']*0.4: return 'item 115 %d'%low['idx'] if False else 'magic 299 %d'%low['idx'] if me['mp']>=40 else 'item 蜂王蜜 %d'%low['idx']
    if st['dew'] and me['mp']<70: st['dew']=0; st['li370b']=1; return 'item 109 %d'%me['idx']
    
    return 'attack 0'
r=raw('look'); t0=time.time()
while time.time()-t0<200:
    m=r.get('mode'); b=r.get('battle') or {}
    if m!='battle':
        if m=='dialog' and b.get('active') and 'sedate' not in str(r.get('prompt')) and '胜败' not in str(r.get('prompt')): r=raw('next'); continue
        break
    who=b.get('prompting')
    if who is None: time.sleep(0.25); r=raw('look'); continue
    H=b['heroes']; me=H[who]; act=decide(me,H)
    r2=raw(act)
    print(f"{me['name'][:2]} {act} | "+" ".join(f"{h['name'][:2]}:{h['hp']}/{h['mp']}" for h in H)+(" ERR "+r2['error'][:60] if r2.get('error') else "")+" | "+" / ".join(str(l)[:50] for l in r2.get('log') or [])[:150],flush=True)
    if r2.get('error'): raw('attack 0')
    time.sleep(0.25); r=raw('look')
print('END',r.get('mode'),(r.get('prompt') or {}).get('text'))
