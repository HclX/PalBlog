#!/usr/bin/env python3
# scrub.py: strip local/personal details from PalBlog/extras before committing (the repo is PUBLIC).
# Why: 老邢 (2026-12-04): "这个repo是public的，不要泄露信息". Copies of notes/RESUME/briefs carried home paths
# with the local user name. Replaces them with ~ forms; fails loudly if an email or a key-looking string is left.
# Usage: python3 -I scrub.py [repo_root]   (default: the PalBlog checkout this file lives in)
import os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.dirname(os.path.realpath(__file__))))
home = os.path.expanduser("~")
user = os.path.basename(home)
subs = [(home + "/", "~/"), (home, "~"), ("-home-" + user + "-", "-home-USER-")]
bad = re.compile(r"[\w.+-]+@(gmail|outlook|hotmail|yahoo|qq|163)\.com|ghp_\w{20,}|github_pat_\w{20,}|sk-ant-[\w-]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY", re.I)
changed, flagged = [], []
for d in ("extras", "_posts"):
    for dp, _, fs in os.walk(os.path.join(root, d)):
        if "/maps" in dp or "__pycache__" in dp: continue
        for f in fs:
            if not f.endswith((".md", ".jsonl", ".txt", ".csv", ".sh", ".py")): continue
            p = os.path.join(dp, f)
            s = open(p, encoding="utf-8", errors="ignore").read(); t = s
            for a, b in subs: t = t.replace(a, b)
            if t != s: open(p, "w", encoding="utf-8").write(t); changed.append(os.path.relpath(p, root))
            for m in bad.finditer(t): flagged.append(f"{os.path.relpath(p, root)}: {m.group(0)[:12]}...")
print("scrubbed:", ", ".join(changed) or "nothing")
if flagged: print("LEAK? fix by hand before committing:\n  " + "\n  ".join(flagged)); sys.exit(1)
