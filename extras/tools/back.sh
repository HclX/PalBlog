# back.sh X Y EV : nav toward (X,Y) until exit EV visible, then goto EV
S=$(dirname "$0"); timeout 95 python3 -I $S/nav.py $1 $2 85 $3 2>&1 | grep -E "^nav|ALERT|STORY" | tail -3
timeout 40 python3 -I $S/pal.py "goto $3" look 2>&1 | grep -E "^==|graph|!" | tail -2
