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
SEED_URL=https://aeb.win.tue.nl/codes/cwc/d12/i26.11
SEED_SHA=e5b123755aac7dc760b69ad1d262b38cc832fac36f03862aeca038360ec24d92
curl -sS -o "$T/i26.11" "$SEED_URL" || { echo "download failed"; echo FAIL; exit 1; }
got=$(python3 -c 'import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$T/i26.11")
echo "seed sha256 $got"
[ "$got" = "$SEED_SHA" ] || { echo "seed file differs from the one used ($SEED_SHA)"; echo FAIL; exit 1; }
python3 $H/seed_to_rows.py "$T/i26.11" 26 lengthen 0 > "$T/derived.txt" || { echo "seed conversion failed"; echo FAIL; exit 1; }
# derived.txt lists the start words in increasing order; the search read them in the order recorded in
# start-positions.txt (line k gives the line number in derived.txt of the k-th word read).
python3 -c '
import sys
words = open(sys.argv[1]).read().split()
pos = [int(x) for x in open(sys.argv[2]).read().split()]
if sorted(pos) != list(range(1, len(words) + 1)):
    sys.exit("start-positions.txt is not an ordering of the derived start code")
sys.stdout.write("".join(words[p - 1] + "\n" for p in pos))
' "$T/derived.txt" $H/start-positions.txt > "$T/start.txt" || { echo "building the start file failed"; echo FAIL; exit 1; }
echo "start file built from the derived start code in the order of start-positions.txt"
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
  "$T/cwbst" 27 11 12 "$size" "$rseed" 3600 "$T/out-$size.txt" "$prev" "$tmin" "$tmax" "$rst" > "$T/run-$size.log" 2>&1
  res=$(grep '^RESULT' "$T/run-$size.log" | tail -n 1)
  echo "step $step: size $size, random seed $rseed: $res"
  case "$res" in
    "RESULT FOUND pen 0 steps $steps0 "*) prev="$T/out-$size.txt" ;;
    *) echo "step $step did not end as recorded (FOUND after $steps0 steps)"; ok=0; break ;;
  esac
done < $H/chain.tsv
if [ "$ok" = 1 ] && grep -v '^#' object/A-27-12-11-58words.txt | cmp -s - "$prev"; then
  echo "search output equals the object (without its first line), byte for byte"
  echo PASS
else
  echo "search output differs from the object"
  echo FAIL
  exit 1
fi
