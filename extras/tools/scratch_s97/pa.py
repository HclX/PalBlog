# pa.py X0 Y0 X1 Y1 -> direction run-lengths over stitched '.' cells
import json,sys
from collections import deque
G={tuple(map(int,k.split(','))):v for k,v in json.load(open('/tmp/s97/mm_%s.json'%__import__('os').environ.get('SC','168'))).items()}
import os
EV=json.load(open('/tmp/s97/ev_%s.json'%os.environ.get('SC','168'))) if os.path.exists('/tmp/s97/ev_%s.json'%os.environ.get('SC','168')) else {}
for k,e in EV.items():
    if e[0]=='exit':
        for c in list(G):
            if abs(c[0]-e[1])<=32 and abs(c[1]-e[2])<=24: G[c]='X'
a=tuple(map(int,sys.argv[1:3]));b=tuple(map(int,sys.argv[3:5]))
D={(16,8):'se',(16,-8):'ne',(-16,8):'sw',(-16,-8):'nw'}
prev={a:None};q=deque([a])
while q:
    c=q.popleft()
    if c==b: break
    for d in D:
        n=(c[0]+d[0],c[1]+d[1])
        if G.get(n)=='.' and n not in prev: prev[n]=c;q.append(n)
if b not in prev: print("NOPATH");sys.exit(1)
p=[];c=b
while c: p.append(c);c=prev[c]
p=p[::-1];out=[]
for u,v in zip(p,p[1:]):
    d=D[(v[0]-u[0],v[1]-u[1])]
    if out and out[-1][0]==d: out[-1][1]+=1
    else: out.append([d,1])
print(" ".join("%s %d"%(d,n) for d,n in out))
