# sweep.py SEEN.json|mm (mm = waypoints from mm_<scene>.json '.' cells away from exits, walked with nav.py) [STEP] [SECS]: tour waypoints over a seen-cell set (seenwalk), talk to every visible non-exit event once
# (fight if it starts a battle, advance dialogue), print STORY lines. Done ids in sweep_done_<scene>.json. Why (s149): talk only works
# on events inside the viewport, so a re-talk sweep of a siege scene needs a walking tour.
import json,socket,sys,time,subprocess,os
T='~/Projects/test/blog/tools'; F='~/Projects/test/blog/s146/fl2.py'
MM=sys.argv[1]=='mm'
S=[] if MM else [tuple(c) for c in json.load(open(sys.argv[1]))]; STEP=int(sys.argv[2]) if len(sys.argv)>2 else 160; SECS=float(sys.argv[3]) if len(sys.argv)>3 else 1500
s=socket.create_connection(('127.0.0.1',9999),timeout=60);f=s.makefile('r');f.readline()
def q(c): s.sendall((c+'\n').encode()); return json.loads(f.readline())
def pal(*a,t=60): return subprocess.run(['timeout',str(t),'python3','-I',T+'/pal.py',*a],capture_output=True,text=True).stdout
r=q('look'); sc=r['scene']['id']
if MM:
    E=[tuple(map(int,k.split(','))) for k in json.load(open(T+'/exits_%d.json'%sc))]
    S=[tuple(map(int,k.split(','))) for k,v in json.load(open(T+'/mm_%d.json'%sc)).items() if v=='.']
    S=[c for c in S if all(abs(c[0]-a)>80 or abs(c[1]-b)>56 for a,b in E)]; S.sort()
DF='sweep_done_%d.json'%sc
done=set(json.load(open(DF))) if os.path.exists(DF) else set()
wp=[]; 
for c in S:
    if all(abs(c[0]-w[0])>STEP or abs(c[1]-w[1])>STEP//2 for w in wp): wp.append(c)
WF='sweep_wp_%d.json'%sc; wdone=set(map(tuple,json.load(open(WF)))) if os.path.exists(WF) else set()
wp=[w for w in wp if w not in wdone]
t0=time.time()
def pos(): r=q('look'); return (r['party'][0]['x'],r['party'][0]['y']),r
def settle():
    for _ in range(12):
        r=q('look'); m=r.get('mode')
        if m=='explore': return r
        if 'battle' in str(m): print('  FIGHT', subprocess.run(['timeout','120','python3','-I',F],capture_output=True,text=True).stdout.strip()[-150:]); subprocess.run(['timeout','90','python3','-I',T+'/heal.py'],capture_output=True)
        elif m=='dialog' or m=='cutscene':
            o=pal('next'); [print('  '+l[:300]) for l in o.splitlines() if 'STORY' in l or 'choice' in l]
            if m=='cutscene': q('wait 200')
        else: print('  mode',m); q('next')
    return q('look')
while wp and time.time()-t0<SECS:
    p,r=pos()
    if r['scene']['id']!=sc: print('SCENE CHANGE',r['scene']['id'],p); break
    wp.sort(key=lambda c:abs(c[0]-p[0])+2*abs(c[1]-p[1])); w=wp.pop(0); wdone.add(w); json.dump(sorted(wdone),open(WF,'w'))
    if MM: subprocess.run(['timeout','80','python3','-I',T+'/nav.py',str(w[0]),str(w[1]),'60'],capture_output=True,env=dict(os.environ,NAV_FENCE='64'))
    else: subprocess.run(['timeout','170','python3','-I',T+'/seenwalk.py',str(w[0]),str(w[1]),sys.argv[1]],capture_output=True)
    r=settle()
    if r['scene']['id']!=sc: print('SCENE CHANGE',r['scene']['id']); break
    for e in r.get('events',[]):
        if e['kind']=='exit' or e['id'] in done: continue
        done.add(e['id']); json.dump(sorted(done),open(DF,'w'))
        o=pal('talk %d'%e['id'])
        print('## %d %s@(%d,%d)'%(e['id'],e.get('kind_label'),e['x'],e['y']),' | '.join(l[:250] for l in o.splitlines() if 'STORY' in l or 'BATTLE' in l or '!' in l[:3]),flush=True)
        settle()
        r2=q('look')
        if r2['scene']['id']!=sc: print('SCENE CHANGE after talk',r2['scene']['id']); sys.exit(3)
print('left wp',len(wp),'done',len(done),'t',int(time.time()-t0))
