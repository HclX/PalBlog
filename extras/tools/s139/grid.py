# grid.py seen.json [x y]: ascii of walked cells in iso grid coords (u=x/32+y/16, v=y/16-x/32); '@' marks x,y
import json,sys
c=set(map(tuple,json.load(open(sys.argv[1])))); m=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else None
U=lambda p:(p[0]//16+p[1]//8, p[1]//8-p[0]//16)
pts={U(p):p for p in c}
us=[u for u,v in pts]; vs=[v for u,v in pts]
for v in range(min(vs),max(vs)+1):
    print(''.join('@' if m and U(m)==(u,v) else ('#' if (u,v) in pts else ' ') for u in range(min(us),max(us)+1)))
