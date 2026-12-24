# st.py cmd...: send each command; if mode is cutscene, press next until explore. Prints pos per cmd.
import json,socket,sys,time
s=socket.create_connection(("127.0.0.1",9999),timeout=30);f=s.makefile("r");f.readline()
def q(c): s.sendall((c+"\n").encode()); return json.loads(f.readline())
for c in sys.argv[1:]:
    r=q(c.replace('_',' ')); n=0
    while r['mode']=='cutscene' and n<20: time.sleep(0.2); r=q('next'); n+=1
    p=r['party'][0]; print(c,'->',r['mode'],r['scene']['id'],p['x'],p['y'],r.get('walkable_dist'),(r.get('prompt') or {}).get('text'),[e['id'] for e in r['events']])
    if r['mode']!='explore': break
