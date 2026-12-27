#!/bin/bash
# srloop.sh: srchall on the altar platform, adding each stair-jump cell that breaks it to EXITS and retrying (s149)
T=../../tools; EX="1040,1128 1024,1152 1056,1120"
for k in 1 2 3 4 5; do
  for c in "nw 1" "ne 4" "ne 4"; do timeout 30 python3 -I $T/pal.py "$c" >/dev/null; sleep 1; done
  timeout 9 python3 -I $T/pal.py look|tail -1|cut -c40-60
  o=$(LOG=srch.txt timeout 1300 python3 -I $T/srchall.py seen_u.json $EX 2>&1 | tail -3 | cut -c1-300); echo "$o"
  b=$(echo "$o" | grep -o "BACK FAILED ([0-9]*, [0-9]*) [a-z]*" | head -1); [ -z "$b" ] && break
  set -- $(echo "$b" | sed 's/BACK FAILED (\([0-9]*\), \([0-9]*\)) \(..\)/\1 \2 \3/')
  case $3 in ne) dx=16;dy=-8;; nw) dx=-16;dy=-8;; se) dx=16;dy=8;; sw) dx=-16;dy=8;; esac
  EX="$EX $(($1+dx)),$(($2+dy))"; echo "EX=$EX"
done
