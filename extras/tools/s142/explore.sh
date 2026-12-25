#!/bin/bash
# loop: dfs (NOFIGHT, RESUME) -> fight (snake policy or fw) -> heal -> repeat. Stops on scene change.
cd /home/xuan/Projects/test/blog/tools
SC0=$1; BOXV=$2; N=${3:-8}
for i in $(seq 1 $N); do
  NOFIGHT=1 RESUME=1 BOX=$BOXV timeout 320 python3 -I dfs.py 300 > /tmp/dfs_last.txt 2>&1
  head -2 /tmp/dfs_last.txt | cut -c1-250
  L=$(timeout 30 python3 -I pal.py look 2>&1)
  echo "$L" | grep -E '^==' | cut -c1-120
  if echo "$L" | grep -q '八头蛇'; then timeout 220 python3 -I /home/xuan/Projects/test/blog/tools/s142/snake.py | tee -a /tmp/snake_log.txt | tail -2 | cut -c1-160; timeout 30 python3 -I pal.py next >/dev/null; timeout 60 python3 -I heal.py
  elif echo "$L" | grep -q 'BATTLE'; then timeout 110 python3 -I fw.py | tail -1 | cut -c1-150; timeout 30 python3 -I pal.py next >/dev/null; timeout 60 python3 -I heal.py
  fi
  L=$(timeout 30 python3 -I pal.py look 2>&1)
  echo "$L" | grep -q "explore s$SC0:" || { echo "SCENE/MODE CHANGE"; echo "$L" | grep -E '^==' ; break; }
  grep -q 'done=True' /tmp/dfs_last.txt && { echo DONE; break; }
done
