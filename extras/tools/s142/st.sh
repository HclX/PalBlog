#!/bin/bash
# st.sh "cmd"...: run each move; auto-fight (snake policy / fw), heal, print position+events
cd /home/xuan/Projects/test/blog/tools
for c in "$@"; do
 timeout 60 python3 -I pal.py "$c" >/dev/null 2>&1
 L=$(timeout 30 python3 -I pal.py look 2>&1)
 if echo "$L" | grep -q '八头蛇'; then echo "SNAKE"; timeout 220 python3 -I /home/xuan/Projects/test/blog/tools/s142/snake.py | tail -2 | cut -c1-120; timeout 30 python3 -I pal.py next >/dev/null; timeout 60 python3 -I heal.py
 elif echo "$L" | grep -q 'BATTLE'; then timeout 110 python3 -I fw.py | tail -1 | cut -c1-120; timeout 30 python3 -I pal.py next >/dev/null; timeout 60 python3 -I heal.py; fi
 timeout 30 python3 -I pal.py -e look 2>&1 | grep -E '^==|^ev|ALERT|★' | sed 's/\$[0-9]* //' | cut -c1-260
done
