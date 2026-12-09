# Why (s50): in fast mode a script pressed through the post-boss dialogue printing ui_view (always "dialog") instead of prompt text, so the lines were lost. This prints speaker: text with scene + tick for notes.
# dlgrec.py N: press `next` up to N times, print each dialog line with scene + tick; stop on explore/battle/choice.
import json,socket,sys,time
s=socket.create_connection(("127.0.0.1",9999),timeout=30);f=s.makefile("r",encoding="utf-8");f.readline()
def raw(c): s.sendall((c+"\n").encode()); return json.loads(f.readline())
last=None
for i in range(int(sys.argv[1])):
    r=raw("look"); m=r["mode"]; ui=r.get("ui_view") or {}
    p=r.get("prompt") or {}; txt=(p.get("speaker") or "")+": "+(p.get("text") or "")+(" CHOICES "+str(p.get("choices")) if p.get("choices") else "")
    if txt!=last: print(m, "s%s t%s"%(r["scene"]["id"],r["tick"]), txt); last=txt
    if m in ("explore","battle") and i>0: break
    if p.get("choices"): print("CHOICE", r.get("menu")); break
    raw("next"); time.sleep(0.3)
