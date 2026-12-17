import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import nogoto  # goto disabled, see nogoto.py
# flee.py: try to run from the current battle. Each turn sends `flee`; stops on explore/dialog/choice. 60 s cap.
# Why: with no MP and no herbs, a zombie pack wiped the party (s19); the retry is only worth taking if we run.
import json, socket, time, sys
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import pauseguard  # HclX/RePal#53
s = socket.create_connection(('127.0.0.1', 9999), timeout=30); f = s.makefile('r')
def raw(c): s.sendall((c + "\n").encode()); return json.loads(f.readline())
r = raw('look'); t0 = time.time(); n = 0
while time.time() - t0 < 60:
    m = r.get('mode')
    if m == 'battle':
        r = raw('flee'); n += 1
        print(f"T{n} flee | {' / '.join(str(l)[:80] for l in (r.get('log') or []))[:300]}", flush=True)
        if r.get('error'): print('  err', r['error']); time.sleep(0.5); r = raw('look')
        time.sleep(0.3); continue
    if m == 'dialog' and (r.get('battle') or {}).get('active'):
        print('  ', (r.get('prompt') or {}).get('text')); r = raw('next'); continue
    break
print('END', r.get('mode'), (r.get('prompt') or {}).get('text'), [(p['name'], p['hp']) for p in r['party']])
