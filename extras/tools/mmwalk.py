# mmwalk.py GX GY: walk the mmp.py path with direction steps (no goto), fights via fw.py. Why (s84): reach mm cells that seenwalk can't plan to.
# mmwalk.py GX GY: follow the mm_165 BFS path with direction steps (single steps), stop on block/fight
import json,sys,subprocess
T=__import__('os').path.dirname(__import__('os').path.abspath(__file__))
def look():
    for _ in range(4):
        o=subprocess.run(['timeout','20','python3','-I',T+'/pal.py','-f','look'],capture_output=True,text=True).stdout
        d=json.loads([l for l in o.splitlines() if l.startswith('{')][0])
        if d.get('mode')=='explore': break
        if d.get('mode')!='battle': subprocess.run(['timeout','20','python3','-I',T+'/pal.py','next'],capture_output=True); continue
        print(subprocess.run(['timeout','120','python3','-I',T+'/fw.py'],capture_output=True,text=True).stdout.strip().splitlines()[-1][:100])
    return (d['party'][0]['x'],d['party'][0]['y']),d
p,_=look()
o=subprocess.run(['python3',''+T+'/mmp.py',str(p[0]),str(p[1]),sys.argv[1],sys.argv[2]],capture_output=True,text=True).stdout.split('\n')[1].split()
path=[tuple(map(int,c.rstrip('*').split(','))) for c in o]
D={(16,8):'se',(16,-8):'ne',(-16,8):'sw',(-16,-8):'nw'}
i=0
while i<len(path)-1:
    a,b=path[i],path[i+1];d=D[(b[0]-a[0],b[1]-a[1])];n=1
    while i+n<len(path)-1 and D[(path[i+n+1][0]-path[i+n][0],path[i+n+1][1]-path[i+n][1])]==d: n+=1
    out=subprocess.run(['timeout','60','python3','-I',T+'/pal.py',f'{d} {n}'],capture_output=True,text=True).stdout
    q,_=look()
    if q in path[i+1:] and q!=path[i+n]: i=path.index(q); continue
    if q!=path[i+n]:
        print('BLOCK at',q,'wanted',path[i+n],d,n,out.strip().splitlines()[-1][:200]);sys.exit()
    i+=n
print('arrived',look()[0])
