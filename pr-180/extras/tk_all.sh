#!/bin/bash
# tk_all.sh id...: talk to each npc, advance up to 8 lines, print STORY lines
T=~/Projects/test/blog/tools
for i in "$@"; do
  echo "## $i"
  timeout 60 python3 -I $T/pal.py "talk $i" 2>&1 | grep -E "STORY|BATTLE|menu|choice" | cut -c1-350
  for k in 1 2 3 4 5 6 7 8; do
    o=$(timeout 20 python3 -I $T/pal.py next 2>&1)
    echo "$o" | grep -E "STORY|BATTLE|choice|menu" | cut -c1-350
    echo "$o" | grep -q "== dialog" || break
  done
done
