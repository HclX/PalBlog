#!/bin/bash
# go231.sh BFS.json [rounds]: follow the scouted route to the exit; on a snake/trash fight, fight (s142/snake.py or fw.py), heal, re-route from here.
# Why (s143): in s231 the snake catches us every few steps; routefollow alone stops off-route after each fight.
T=~/Projects/test/blog/tools; B=$1; N=${2:-12}
for i in $(seq $N); do
 L=$(timeout 30 python3 -I $T/pal.py look 2>&1)
 if echo "$L" | grep -q '八头蛇'; then echo "SNAKE fight"; timeout 220 python3 -I $T/s142/snake.py | tail -2 | cut -c1-160; timeout 30 python3 -I $T/pal.py next >/dev/null; timeout 60 python3 -I $T/heal.py >/dev/null; continue
 elif echo "$L" | grep -q 'BATTLE'; then echo "fight"; timeout 110 python3 -I $T/fw.py | tail -1 | cut -c1-160; timeout 30 python3 -I $T/pal.py next >/dev/null; timeout 60 python3 -I $T/heal.py >/dev/null; continue; fi
 S=$(echo "$L" | grep -oE '== explore s[0-9]+' | grep -oE '[0-9]+$'); P=$(echo "$L" | grep -oE '\(([0-9]+),([0-9]+)\)' | head -1 | tr -d '()')
 echo "round $i s$S $P"; [ "$S" != "231" ] && { echo "LEFT s231"; echo "$L" | head -3; break; }
 python3 -I $T/s143/reroute.py $B ${P%,*} ${P#*,} /tmp/r231.txt || break
 timeout 900 python3 -I $T/routefollow.py /tmp/r231.txt NONE /tmp/rf231.log 2>&1 | tail -4 | cut -c1-300
done
timeout 30 python3 -I $T/pal.py look | tail -2
