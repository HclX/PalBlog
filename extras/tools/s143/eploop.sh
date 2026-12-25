#!/bin/bash
# eploop.sh DIR N: run edgeprobe.py in DIR, fighting (fw.py + heal) whenever it stops on a battle; stop on scene change/dialog.
# Why (s143): s247's exit was only found by edgeprobe; s250 has trash fights every few steps that stop edgeprobe (rc 2).
T=~/Projects/test/blog/tools; cd $1
for i in $(seq ${2:-30}); do
 BOX=${BOX:-} timeout 900 python3 -I $T/edgeprobe.py 850 > last.txt 2>&1; rc=$?
 grep -E 'SCENE|MODE' last.txt | tail -1
 if [ $rc = 2 ]; then timeout 150 python3 -I $T/fw.py >/dev/null 2>&1; timeout 30 python3 -I $T/pal.py next >/dev/null; timeout 90 python3 -I $T/heal.py >/dev/null; continue; fi
 echo "rc=$rc"; tail -2 last.txt; break
done
