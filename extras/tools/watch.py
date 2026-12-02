import json,socket,sys,time
s=socket.create_connection(("127.0.0.1",9999),timeout=30);f=s.makefile("r",encoding="utf-8")
def raw(c): s.sendall((c+"\n").encode()); return json.loads(f.readline())
t0=time.time();last=None
while time.time()-t0<float(sys.argv[1]):
    r=raw("look"); ev=[(e['x'],e['y']) for e in r.get('events') or [] if e['id']==797]
    if ev!=last: print(round(time.time()-t0,1),ev,flush=True); last=ev
    time.sleep(0.2)
