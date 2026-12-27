# mm.py SCENE X0 Y0 X1 Y1 [marks x,y=c ...]: print mm_<scene> region, 8px per char, x ruler every 128px; '@' = current pos via marks
import json,sys
sc=sys.argv[1];x0,y0,x1,y1=map(int,sys.argv[2:6])
G={tuple(map(int,k.split(','))):v for k,v in json.load(open(f'~/Projects/test/blog/tools/mm_{sc}.json')).items()}
M={}
for a in sys.argv[6:]:
    p,c=a.split('=');x,y=map(int,p.split(','));M[(x,y)]=c
x0-=x0%16;y0-=y0%8
lab=[' ']*((x1-x0)//8+12)
for x in range(x0,x1+1,8):
    if x%128==0:
        for i,ch in enumerate(str(x)): lab[(x-x0)//8+i]=ch
print('     '+''.join(lab))
hdr=''
for x in range(x0,x1+1,8):
    hdr+= '|' if x%128==0 else ' '
print('     '+hdr)
for y in range(y0,y1+1,8):
    s=''.join(M.get((x,y),G.get((x,y),' ')) for x in range(x0,x1+1,8))
    print('%4d '%y+s)
