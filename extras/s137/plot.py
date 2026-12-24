# plot.py SCENE: ascii plot of seen_<scene>.json (dfs-visited cells), 32px cols, 16px rows; @ = party
import json,sys,socket
d=json.load(open(f"~/Projects/test/blog/tools/seen_{sys.argv[1]}.json"))
c=set((p[0],p[1]) for p in d)
s=socket.create_connection(("127.0.0.1",9999),timeout=30);f=s.makefile("r");f.readline()
s.sendall(b"look\n");r=json.loads(f.readline());me=(r['party'][0]['x'],r['party'][0]['y'])
xs=[p[0] for p in c];ys=[p[1] for p in c]
for y in range(min(ys),max(ys)+1,8):
    row=''.join('@' if abs(x-me[0])<16 and y==me[1] else ('.' if (x,y) in c or (x+16,y) in c else ' ') for x in range(min(xs)//32*32,max(xs)+1,16))
    if y%16==0 or '.' in row: print(f"{y:5} {row}")
print('x0',min(xs)//32*32,'per col 16')
