#!/bin/zsh
# flood a scene, auto-fighting battles (boss.py), stop on dialog or scene change. usage: sweep.sh SECONDS [rounds]
D=/home/xuan/Projects/test/blog/s159; T=$1; N=${2:-6}
for i in $(seq $N); do
  out=$(timeout $((T+20)) python3 -I $D/flood.py $T 2>&1 | grep -v "^ *[0-9]* [# ]*$")
  echo "$out" | grep -v "flame\|'exit'\|soldier\|Spearman\|Maiden" ; last=$(echo "$out" | tail -1)
  case "$last" in
    *battle*) timeout 200 python3 -I /home/xuan/Projects/test/blog/s158/boss.py 180 | tail -1; for k in 1 2 3; do python3 -I $D/../tools/pal.py look | grep -q "== explore" && break; python3 -I $D/../tools/pal.py next >/dev/null; done; python3 -I $D/../tools/pal.py look | tail -1 | cut -c1-90;;
    done*) echo "$last" | cut -c1-120; break;;
    *) echo "STOP: $last" | cut -c1-300; break;;
  esac
done
