import json,sys
from collections import deque
G={tuple(map(int,k.split(','))):v for k,v in json.load(open('/tmp/s97/mm_%s.json'%__import__('os').environ.get('SC','168'))).items()}
s=(int(sys.argv[1]),int(sys.argv[2])); NB=((16,8),(16,-8),(-16,8),(-16,-8))
seen={s};q=deque([s]);fr=[]
while q:
    c=q.popleft()
    for dx,dy in NB:
        n=(c[0]+dx,c[1]+dy)
        if n not in G: fr.append(c); continue
        if G[n]=='.' and n not in seen: seen.add(n);q.append(n)
print(len(seen),"reachable; frontier:",sorted(set(fr)))
xs=[p[0] for p in seen];ys=[p[1] for p in seen];print(min(xs),max(xs),min(ys),max(ys))
