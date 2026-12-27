# st.py dir n [dir n ...]: single steps by hand; on battle fw.py + heal.py, then continue; stops on scene change/dialog/blocked. Prints from->to per leg.
import json,socket,sys,time,subprocess
T='~/Projects/test/blog/tools'
s=socket.create_connection(("127.0.0.1",9999),timeout=30);f=s.makefile("r");f.readline()
def q(c): s.sendall((c+"\n").encode()); return json.loads(f.readline())
def P(r): return (r['party'][0]['x'],r['party'][0]['y'])
r=q('look'); sc=r['scene']['id']; t0=time.time(); a=sys.argv[1:]
for i in range(0,len(a),2):
    d,n=a[i],int(a[i+1]); p0=P(r)
    for k in range(n):
        if time.time()-t0>110: print('timeout'); break
        r=q(f"{d} 1")
        if r['mode']=='battle' or (r.get('battle') or {}).get('active'):
            o=subprocess.run(['timeout','110','python3','-I',T+'/fw.py'],capture_output=True,text=True).stdout
            print('  fight:',[l for l in o.splitlines() if 'END' in l or 'NEW' in l][-1:] )
            q('next'); subprocess.run(['timeout','60','python3','-I',T+'/heal.py'],capture_output=True); r=q('look')
        if r['mode']!='explore' or r['scene']['id']!=sc: print('STOP',r['mode'],r['scene'],(r.get('prompt') or {}).get('text')); break
    print(f"{p0} -{d}{n}-> {P(r)} walk={r.get('walkable_dist')}")
    if r['mode']!='explore' or r['scene']['id']!=sc: break
ev=[(e['id'],(e.get('hint') or '')[:14],e['x'],e['y']) for e in r['events'] if 'slime' not in (e.get('hint') or '') and 'bat' not in (e.get('hint') or '')]
print('ev',ev)
