# q.py CMD...: send raw commands, print error + log + mode + position (debug helper, s149)
import socket,json,sys
s=socket.create_connection(('127.0.0.1',9999),timeout=60);f=s.makefile('r');f.readline()
for c in sys.argv[1:]:
    s.sendall((c+'\n').encode()); r=json.loads(f.readline())
    p=r['party'][0] if r.get('party') else {}
    print(c,'| err',r.get('error'),'| mode',r.get('mode'),(p.get('x'),p.get('y')),'| log',str(r.get('log'))[:300],'| prompt',str((r.get('prompt') or {}).get('text',''))[:200])
