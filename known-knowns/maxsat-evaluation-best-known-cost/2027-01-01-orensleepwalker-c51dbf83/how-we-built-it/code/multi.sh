#!/bin/bash
# multi.sh FIRST COUNT SECS : fresh starts, one after another; one line per start
cd "$(dirname "$0")"; for ((s=$1;s<$1+$2;s++)); do [ -e STOP ] && exit; r=$(../code/rwls2 red.wcnf $3 $s m$s.v 2>&1 | grep best | tail -n1); echo "seed $s $r" >> multi.txt; b=${r##* }; [ "$b" -ge 345 ] && rm -f m$s.v; done
