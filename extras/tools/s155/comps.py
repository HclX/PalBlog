# comps.py SCENE: list '.'/'X' connected components of mm_<scene> (size, bbox, sample), plus events per comp
import json,sys
from collections import deque
sc=sys.argv[1]
G={tuple(map(int,k.split(','))):v for k,v in json.load(open(f'~/Projects/test/blog/tools/mm_{sc}.json')).items()}
E=json.load(open(f'/tmp/ev_{sc}.json')) if len(sys.argv)<3 else {}
N=((16,8),(16,-8),(-16,8),(-16,-8));seen={};cs=[]
for s in G:
    if G[s] not in '.X' or s in seen: continue
    A=[s];seen[s]=len(cs);q=deque(A)
    while q:
        c=q.popleft()
        for d in N:
            n=(c[0]+d[0],c[1]+d[1])
            if n not in seen and G.get(n,'') in ('.','X'): seen[n]=len(cs);A.append(n);q.append(n)
    cs.append(A)
for i,A in enumerate(cs):
    xs=[a[0] for a in A];ys=[a[1] for a in A]
    ev=[k for k,v in E.items() if any(abs(v[1]-a[0])<=16 and abs(v[2]-a[1])<=8 for a in A)]
    print(i,len(A),(min(xs),min(ys),max(xs),max(ys)),A[0],ev)
