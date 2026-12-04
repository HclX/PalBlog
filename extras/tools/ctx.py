#!/usr/bin/env python3
# ctx.py TAG : print the current context size (tokens) of the agent whose transcript contains TAG.
# Why: 老邢 wants a main agent that runs a player and a blog writer as subagents and restarts them
# when their context grows (~200k). A subagent can't see its own token count, so it puts a unique
# tag in its first message (the main agent writes it into the spawn prompt) and calls this script.
import glob, json, os, sys, time

tag = sys.argv[1]
root = os.path.expanduser("~/.claude/projects")  # all projects: the tag is unique; no user name in a public repo
best = None
for p in glob.glob(root + "/**/*.jsonl", recursive=True):
    if time.time() - os.path.getmtime(p) > 12 * 3600: continue
    try:
        with open(p, errors="ignore") as f: head = f.read(60000)  # the tag sits in the subagent's FIRST message; the main agent's transcript has it much later
    except OSError: continue
    if tag in head and (best is None or os.path.getmtime(p) > os.path.getmtime(best)): best = p
if not best: print("ctx: no transcript with", tag); sys.exit(1)
tot = 0
for line in reversed(open(best, errors="ignore").read().splitlines()):
    try: u = json.loads(line).get("message", {}).get("usage")
    except Exception: continue
    if u:
        tot = u.get("input_tokens", 0) + u.get("cache_read_input_tokens", 0) + u.get("cache_creation_input_tokens", 0)
        break
print(f"ctx {tot // 1000}k tokens ({os.path.basename(best)})")
