# mw.py SCENE X Y [rounds]: loop: BFS on mm from current pos, walk first run via wk.sh (fights+heal); a run that moves 0 cells marks that edge blocked (/tmp/blocked_SC.json)
import subprocess,sys,re,shlex,json,os
sc,X,Y=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); R=int(sys.argv[4]) if len(sys.argv)>4 else 20
T='~/Projects/test/blog/tools/pal.py'; BF='/tmp/blocked_%s.json'%sc
D={'se':(16,8),'ne':(16,-8),'sw':(-16,8),'nw':(-16,-8)}
def pos():
    o=subprocess.run(['python3','-I',T,'look'],capture_output=True,text=True,timeout=30).stdout
    m=re.search(r'\((\d+),(\d+)\)',o); return (int(m[1]),int(m[2]))
for i in range(R):
    p=pos()
    if p==(X,Y): print('ARRIVED',p);break
    r=subprocess.run(['python3','-I','mmrun.py',sc,*map(str,p),str(X),str(Y)],capture_output=True,text=True).stdout.splitlines()[0]
    if r.startswith('no path'): print('no path from',p);break
    run=shlex.split(r)[0]; d,n=run.split(); n=int(n)
    subprocess.run(['bash','wk.sh',run],capture_output=True,text=True,timeout=300)
    q=pos(); print(p,run,'->',q)
    if q==p and 'FIGHT' not in subprocess.run(['grep','-c','FIGHT','/dev/null'],capture_output=True,text=True).stdout and open('~/Projects/test/blog/tools/play_log.jsonl').read()[-3000:].count('battle')==0:
        B=json.load(open(BF)) if os.path.exists(BF) else []
        B.append([p[0],p[1],*D[d]]); json.dump(B,open(BF,'w')); print('blocked',B[-1])
