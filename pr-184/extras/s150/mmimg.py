# mmimg.py SCENE X Y: colour the stitched minimap: green = component of (X,Y), yellow = other walkable components, red = exits. Prints big other components.
import json,sys
from collections import deque
from PIL import Image
sc,X,Y=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
G={tuple(map(int,k.split(','))):v for k,v in json.load(open(f'~/Projects/test/blog/tools/mm_{sc}.json')).items()}
N=((16,8),(16,-8),(-16,8),(-16,-8))
def comp(s):
    seen={s};q=deque([s])
    while q:
        c=q.popleft()
        for d in N:
            n=(c[0]+d[0],c[1]+d[1])
            if n not in seen and G.get(n)=='.': seen.add(n);q.append(n)
    return seen
A=comp((X,Y)); done=set(A); comps=[]
for c,v in G.items():
    if v=='.' and c not in done: k=comp(c); done|=k; comps.append(k)
print(len(A),[(len(k),min(k),max(k)) for k in sorted(comps,key=len,reverse=True)[:8]])
xs=[c[0] for c in G];ys=[c[1] for c in G]; x0,y0=min(xs),min(ys)
im=Image.new('RGB',((max(xs)-x0)//8+2,(max(ys)-y0)//4+2))
col={'#':(90,60,60),'~':(30,30,90),'X':(255,0,0)}
for c,v in G.items(): im.putpixel(((c[0]-x0)//8,(c[1]-y0)//4),(0,200,0) if c in A else (255,255,0) if v=='.' else col.get(v,(100,100,100)))
im.putpixel(((X-x0)//8,(Y-y0)//4),(255,255,255))
im.resize((im.size[0]*3,im.size[1]*3),Image.NEAREST).save(f'/tmp/mm{sc}.png')
