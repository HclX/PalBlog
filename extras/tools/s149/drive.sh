#!/bin/bash
# drive.sh N: run sweep.py mm in the current scene, repeat in whatever scene it ends in (siege re-talk tour), N rounds
cd ~/Projects/test/blog/s149
for i in $(seq ${1:-6}); do
  sc=$(timeout 9 python3 -I ../tools/pal.py look | tail -1 | sed 's/^== [a-z]* s\([0-9]*\):.*/\1/'); echo "=== round $i scene $sc"
  case " $SKIP " in *" $sc "*) echo "skip scene $sc"; break;; esac
  timeout 1500 python3 -I sweep.py mm 192 1400 2>&1 | grep -v "^explore" | grep -v "NPC@([0-9,]*) *$" | cut -c1-400
done
