#!/bin/bash
T=~/Projects/test/blog/tools
for i in "$@"; do
  r=$(PAL_FIGHT=1 timeout 90 python3 -I $T/pal.py "talk $i" 2>&1)
  echo "$i: $(echo "$r" | grep -E 'STORY|!|FIGHT|ITEM' | cut -c1-160 | tr '\n' '|') $(echo "$r" | grep '^== ' | tail -1 | grep -oE '^== [a-z]+ s[0-9]+|\([0-9]+,[0-9]+\)' | tr '\n' ' ')"
  m=$(echo "$r" | grep '^== ' | tail -1)
  case "$m" in "== dialog"*) for k in 1 2 3 4 5 6; do timeout 20 python3 -I $T/pal.py next 2>&1 | grep -E "STORY" | cut -c1-150; done;; esac
  echo "$r" | grep -q FIGHT && timeout 60 python3 -I $T/heal.py >/dev/null
done
