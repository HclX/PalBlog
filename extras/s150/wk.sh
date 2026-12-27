#!/bin/bash
# wk.sh "cmd" ...: hand-walk steps; after each: look (pos/walk), auto-fight + heal on battle, stop on scene change
T=~/Projects/test/blog/tools
for c in "$@"; do
  r=$(PAL_FIGHT=1 timeout 150 python3 -I $T/pal.py "$c" look 2>&1)
  echo "$r" | grep -E "FIGHT|ITEM|graph|STORY" | cut -c1-200
  echo "$c: $(echo "$r" | grep '^== ' | tail -1 | grep -oE '^== [a-z]+ s[0-9]+|\([0-9]+,[0-9]+\)|walk=.*' | tr '\n' ' ')"
  echo "$r" | grep -q FIGHT && timeout 60 python3 -I $T/heal.py >/dev/null
  echo "$r" | grep -qE "graph|STORY" && break
done
