import json,sys
from collections import deque
sc=sys.argv[1]
G={tuple(map(int,k.split(','))):v for k,v in json.load(open('~/Projects/test/blog/tools/mm_%s.json'%sc)).items()}
N=((16,8),(16,-8),(-16,8),(-16,-8))
def comp(s):
    seen={s};q=deque([s])
    while q:
        c=q.popleft()
        for d in N:
            n=(c[0]+d[0],c[1]+d[1])
            if n not in seen and G.get(n)=='.': seen.add(n);q.append(n)
    return seen
A=comp((int(sys.argv[2]),int(sys.argv[3]))); done=set(A); comps=[]
for c,v in G.items():
    if v=='.' and c not in done: k=comp(c); done|=k; comps.append(k)
exits=[c for c,v in G.items() if v=='X']; print('exits',exits)
for k in sorted(comps,key=len,reverse=True)[:8]:
    best=min(((abs(a[0]-b[0])+2*abs(a[1]-b[1])),a,b) for a in k for b in A) if len(k)>20 else None
    print(len(k),min(k),max(k),best)
