import json,sys
G={tuple(map(int,k.split(','))):v for k,v in json.load(open('/tmp/s97/mm_%s.json'%__import__('os').environ.get('SC','168'))).items()}
P=tuple(map(int,sys.argv[1:3])) if len(sys.argv)>2 else None
xs=[p[0] for p in G];ys=[p[1] for p in G];x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys)
print(x0,x1,y0,y1)
for y in range(y0,y1+1,8):
    print("%5d "%y+"".join(('@' if P==(x,y) else G.get((x,y),' ')) for x in range(x0-(x0%16),x1+1,8)))
