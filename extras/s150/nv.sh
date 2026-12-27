#!/bin/bash
# nv.sh X Y [rounds]: nav toward X Y; on battle auto-fight (PAL_FIGHT=1) + heal; stop on scene change/story/no frontier
T=~/Projects/test/blog/tools
sc0=$(timeout 9 python3 -I $T/pal.py look | grep "^== " | tail -1 | sed 's/^== [a-z]* s\([0-9]*\):.*/\1/')
for i in $(seq ${3:-8}); do
  out=$(PAL_FIGHT=1 timeout 200 python3 -I $T/nav.py $1 $2 2>&1 | grep -v '^\s*$' | tail -3 | cut -c1-300); echo "$out"
  st=$(timeout 9 python3 -I $T/pal.py look 2>&1 | grep "^== " | tail -1)
  case "$st" in "== battle"*) timeout 9 python3 -I $T/pal.py look 2>&1 | grep -q "Ox Demon" && { timeout 250 python3 -I ~/Projects/test/blog/s150/boss.py | tail -1; }; PAL_FIGHT=1 timeout 150 python3 -I $T/pal.py look 2>&1 | grep -E "FIGHT|ITEM|ENEMY" | cut -c1-250; timeout 60 python3 -I $T/heal.py | tail -1; python3 -I ~/Projects/test/blog/s150/mp.py; continue;; esac
  sc=$(echo "$st" | sed 's/^== [a-z]* s\([0-9]*\):.*/\1/')
  echo "$st" | cut -c1-200
  [ "$sc" != "$sc0" ] && { echo "SCENE CHANGE $sc0 -> $sc"; break; }
  case "$st" in "== explore"*) ;; *) echo "MODE STOP"; break;; esac
  echo "$out" | grep -q "battle" || break
done
