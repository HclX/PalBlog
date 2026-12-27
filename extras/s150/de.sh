#!/bin/bash
# de.sh X Y: nav there, bump+search each direction, shot
T=~/Projects/test/blog/tools
(cd ~/Projects/test/blog/s150; timeout 115 bash nv.sh $1 $2 2>&1 | tail -1 | cut -c1-110)
for d in se ne sw nw; do
  r=$(timeout 30 python3 -I $T/pal.py "$d 1" search look 2>&1)
  echo "$d: $(echo "$r" | grep -E 'STORY|blocked|FIGHT' | cut -c1-100 | tr '\n' '|') $(echo "$r" | grep '^== ' | tail -1 | grep -oE '\([0-9]+,[0-9]+\)')"
  echo "$r" | grep -q "== dialog" && timeout 20 python3 -I $T/pal.py next >/dev/null 2>&1
done
timeout 30 python3 -I $T/pal.py "shot s151_de_$1_$2.png" >/dev/null 2>&1
