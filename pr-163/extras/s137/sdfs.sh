#!/bin/bash
# sdfs.sh [rounds] [secs]: dfs (NOFIGHT, RESUME) in the current scene; on a battle fw.py + field heal, then resume. Why (s136): bare dfs lost to a Fire Flood Dragon without healing.
T=~/Projects/test/blog/tools; N=${1:-6}; S=${2:-100}; R=${RESUME0:-0}
for i in $(seq 1 $N); do
  out=$(cd $T; NOFIGHT=1 RESUME=$R timeout $((S+15)) python3 -I $T/dfs.py $S ${STEP:-2} 2>&1); R=1
  echo "$out" | grep -E "NEW|refused|^dfs:|^events:|JUMP" | cut -c1-300
  m=$(timeout 20 python3 -I $T/pal.py look)
  if echo "$m" | grep -q "== battle"; then
    timeout 110 python3 -I $T/fw.py 2>&1 | grep -E "END|ALERT|NEW" | cut -c1-200
    timeout 20 python3 -I $T/pal.py next >/dev/null 2>&1; timeout 60 python3 -I $T/heal.py | tail -1
  elif echo "$out" | grep -q "done=True"; then break
  elif ! echo "$m" | grep -q "== explore"; then echo "STOP: $m"; break; fi
done
timeout 20 python3 -I $T/pal.py -e look | cut -c1-600
