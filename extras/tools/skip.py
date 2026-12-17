import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import nogoto  # goto disabled, see nogoto.py
# skip.py [talk_id]: (talk) then `next` through already-read dialogue/victory screens until battle/explore/choice
import json,socket,time,sys
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import pauseguard  # HclX/RePal#53
s=socket.create_connection(('127.0.0.1',9999),timeout=30);f=s.makefile('r')
def raw(c): s.sendall((c+"\n").encode()); return json.loads(f.readline())
r=raw('look')
if len(sys.argv)>1:
    r=raw('talk '+sys.argv[1])
    if r['mode']!='dialog': time.sleep(.5); r=raw('talk '+sys.argv[1])
for i in range(60):
    if r['mode'] not in('dialog','battle_victory','victory'): break
    r=raw('next'); time.sleep(0.25)
print('skip ->',r['mode'])
