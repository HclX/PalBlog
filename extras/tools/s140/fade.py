# fade.py cmd...: send commands; during a cutscene take small shots every few ticks and print mode/pos/prompt per step
import json,socket,sys,time
s=socket.create_connection(("127.0.0.1",9999),timeout=30);f=s.makefile("r");f.readline()
def q(c): s.sendall((c+"\n").encode()); return json.loads(f.readline())
for c in sys.argv[1:]:
    r=q(c.replace('_',' ')); n=0
    p=r['party'][0]; print(c,'->',r['mode'],r['scene']['id'],p['x'],p['y'],r.get('walkable_dist'),(r.get('prompt') or {}).get('text'),[e['id'] for e in r['events']],flush=True)
    while r['mode']!='explore' and n<12:
        q(f"shot --small fade_{n}.png"); r=q('wait 15'); n+=1
        p=r['party'][0]; print('  ',n,r['mode'],r['scene']['id'],p['x'],p['y'],(r.get('prompt') or {}).get('text'),r.get('tick'),flush=True)
