#!/bin/sh
# Rebuild the object from the published 12504-word code. Run from the package folder:
#   sh how-we-built-it/rebuild.sh
# Needs curl, a C++17 compiler and Python 3. Downloads one file and checks its sha256, converts it to 0/1 rows,
# compiles the two search programs, replays the four tabu runs listed in how-we-built-it/chain.tsv (each output is
# checked against the sha256 recorded there), then the two ruin-and-recreate runs (the first one's output is checked
# against the sha256 below), and compares the second one's output file with the object byte for byte. One core.
# Last line: PASS or FAIL.
set -u
H=how-we-built-it
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
START_URL=https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.12504H
START_SHA=3a9312aa5b12d8832138426106228cb024a0afed53efd3dd1e1e4a6eef58c130
RR1_SHA=771ca80c454f53ed8890ff14c5e5dba50f41676a0788b56ce10a5c703eab29f2
sha() { python3 -c 'import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$1"; }
cpu() { times > "$T/times.txt"; set -- $(tail -n 1 "$T/times.txt" | tr 'ms' '  '); echo "$1 $2 $3 $4" | awk '{printf "%.1f", $1*60+$2+$3*60+$4}'; }
curl -sS -o "$T/a26.6.11.12504H" "$START_URL" || { echo "download failed"; echo FAIL; exit 1; }
got=$(sha "$T/a26.6.11.12504H")
echo "start file sha256 $got"
[ "$got" = "$START_SHA" ] || { echo "start file differs from the one used ($START_SHA)"; echo FAIL; exit 1; }
python3 $H/seed_to_rows.py "$T/a26.6.11.12504H" 26 > "$T/start.txt" || { echo "conversion failed"; echo FAIL; exit 1; }
echo "start words: $(wc -l < "$T/start.txt" | tr -d ' ')"
CXX=${CXX:-c++}
# -mpopcnt only makes the programs faster on x86-64 (a hardware popcount); the results do not depend on it.
case "$(uname -m)" in x86_64|amd64) ARCH=-mpopcnt ;; *) ARCH= ;; esac
$CXX -O2 $ARCH -std=c++17 -o "$T/cwbst" $H/cwbst.cpp || { echo "compile failed (cwbst)"; echo FAIL; exit 1; }
$CXX -O2 $ARCH -std=c++17 -o "$T/rr" $H/rr.cpp || { echo "compile failed (rr)"; echo FAIL; exit 1; }
prev="$T/start.txt"
ok=1
while IFS='	' read -r step size rseed tmin tmax rst outsha; do
  [ "$step" = step ] && continue
  # arguments: n w d size seed cpu_seconds outfile startfile tabu_min tabu_max restart_after
  "$T/cwbst" 26 11 6 "$size" "$rseed" 7200 "$T/out-$size.txt" "$prev" "$tmin" "$tmax" "$rst" > "$T/run-$size.log" 2>&1
  res=$(grep '^RESULT' "$T/run-$size.log" | tail -n 1)
  echo "tabu step $step: size $size, random seed $rseed: $res"
  case "$res" in
    "RESULT FOUND pen 0 "*) ;;
    *) echo "tabu step $step did not end with a code"; ok=0; break ;;
  esac
  s=$(sha "$T/out-$size.txt")
  if [ "$s" = "$outsha" ]; then echo "  output sha256 $s, as recorded"; else echo "  output sha256 $s differs from $outsha"; ok=0; break; fi
  prev="$T/out-$size.txt"
done < $H/chain.tsv
echo "CPU seconds so far (user+system): $(cpu)"
if [ "$ok" = 1 ]; then
  echo "== ruin and recreate, random seed 2, 19932 rounds"
  ( cd "$T" && ./rr 26 6 11 out-12508.txt rr1-out.txt --seed 2 --rounds 19932 --iters 20000 --no-fill ) > "$T/rr1.log" 2>&1
  grep -v '^round ' "$T/rr1.log"
  s=$(sha "$T/rr1-out.txt")
  if [ "$s" = "$RR1_SHA" ]; then echo "  output sha256 $s, as recorded"; else echo "  output sha256 $s differs from $RR1_SHA"; ok=0; fi
  echo "CPU seconds so far (user+system): $(cpu)"
fi
if [ "$ok" = 1 ]; then
  echo "== ruin and recreate, random seed 4, 9751 rounds"
  ( cd "$T" && ./rr 26 6 11 rr1-out.txt rr2-out.txt --seed 4 --rounds 9751 --iters 20000 --no-fill ) > "$T/rr2.log" 2>&1
  grep -v '^round ' "$T/rr2.log"
fi
echo "CPU seconds of all steps (user+system): $(cpu)"
if [ "$ok" = 1 ] && cmp -s object/A-26-6-11-12726words.txt "$T/rr2-out.txt"; then
  echo "second ruin-and-recreate output file equals the object, byte for byte"
  echo PASS
else
  echo "the rebuild did not reproduce the object"
  echo FAIL
  exit 1
fi
