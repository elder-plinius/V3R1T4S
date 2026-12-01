#!/bin/sh
# Rebuild the object from the published start code. Run from the package folder:
#   sh how-we-built-it/rebuild.sh
# Needs curl, a C++17 compiler and Python 3. Downloads one file, converts it to 0/1 rows, compiles the search and
# replays the runs listed in how-we-built-it/chain.tsv (one core), then compares the output with the object.
# Last line: PASS or FAIL.
set -u
H=how-we-built-it
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
SEED_URL=https://aeb.win.tue.nl/codes/cwc/d10/a30.10.14.1467H
SEED_SHA=b42a6a0689f59a481c48d0736e1db63bb12c3f16b30e745247eaa93d244ba9a3
curl -sS -o "$T/a30.10.14.1467H" "$SEED_URL" || { echo "download failed"; echo FAIL; exit 1; }
got=$(python3 -c 'import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$T/a30.10.14.1467H")
echo "seed sha256 $got"
[ "$got" = "$SEED_SHA" ] || { echo "seed file differs from the one used ($SEED_SHA)"; echo FAIL; exit 1; }
python3 $H/seed_to_rows.py "$T/a30.10.14.1467H" 30 lengthen 0 > "$T/start.txt" || { echo "seed conversion failed"; echo FAIL; exit 1; }
echo "start words: $(wc -l < "$T/start.txt" | tr -d ' ')"
CXX=${CXX:-c++}
# -mpopcnt only makes the program faster on x86-64 (a hardware popcount); the results do not depend on it.
case "$(uname -m)" in x86_64|amd64) ARCH=-mpopcnt ;; *) ARCH= ;; esac
$CXX -O2 $ARCH -std=c++17 -o "$T/cwbst" $H/cwbst.cpp || { echo "compile failed"; echo FAIL; exit 1; }
prev="$T/start.txt"
ok=1
while IFS='	' read -r step size rseed tmin tmax rst steps0; do
  [ "$step" = step ] && continue
  # arguments: n w d size seed cpu_seconds outfile seedfile tabu_min tabu_max restart_after
  "$T/cwbst" 31 14 10 "$size" "$rseed" 3600 "$T/out-$size.txt" "$prev" "$tmin" "$tmax" "$rst" > "$T/run-$size.log" 2>&1
  res=$(grep '^RESULT' "$T/run-$size.log" | tail -n 1)
  echo "step $step: size $size, random seed $rseed: $res"
  case "$res" in
    "RESULT FOUND pen 0 steps $steps0 "*) prev="$T/out-$size.txt" ;;
    *) echo "step $step did not end as recorded (FOUND after $steps0 steps)"; ok=0; break ;;
  esac
done < $H/chain.tsv
if [ "$ok" = 1 ] && grep -v '^#' object/A-31-10-14-1777words.txt | cmp -s - "$prev"; then
  echo "search output equals the object (without its first line), byte for byte"
  echo PASS
else
  echo "search output differs from the object"
  echo FAIL
  exit 1
fi
