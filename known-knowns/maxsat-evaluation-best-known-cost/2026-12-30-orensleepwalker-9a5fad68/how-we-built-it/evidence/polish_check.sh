#!/bin/bash
# Re-run the polish test on the published MSE 2026 assignments kept here. Run from inside claim/: bash evidence/polish_check.sh POLISH2
# POLISH2: the compiled tool (g++ -O2 -o <somewhere>/polish2 evidence/polish2.cpp); needs xz. Prints final=... ours=... for each log.
P=${1:?give the path of the compiled polish2}
for f in evidence/mselogs/*.xz; do h=$(basename $f | grep -o '[0-9a-f]\{32\}'); t=$(mktemp); xz -dc $f > $t
  echo "$(basename $f) $($P data/inst/$h.wcnf.xz $t object/$h.sol.xz | tail -1)"; rm -f $t; done
