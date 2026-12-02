import json,sys
G={tuple(map(int,k.split(','))):v for k,v in json.load(open(sys.argv[1])).items()}
s=int(sys.argv[2]) if len(sys.argv)>2 else 32
xs=[p[0] for p in G]; ys=[p[1] for p in G]
x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys); print(x0,x1,y0,y1)
for y in range(y0,y1+1,s):
    row=''
    for x in range(x0,x1+1,s):
        vs=[G.get((x+dx,y+dy)) for dx in range(0,s,16) for dy in range(0,s,8)]
        vs=[v for v in vs if v]
        row+= 'X' if 'X' in vs else ('.' if '.' in vs else ('#' if '#' in vs else ('~' if vs else ' ')))
    print(row)
