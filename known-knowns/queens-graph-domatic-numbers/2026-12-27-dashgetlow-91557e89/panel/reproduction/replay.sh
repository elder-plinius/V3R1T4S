#!/bin/sh
set -eu
src="$PWD"
out="$PWD"/../panel/reproduction
py=${PYTHON:-python3.12}
"$py" -B -c 'import sys; print(sys.version); assert sys.version_info[:2]==(3,12); assert __debug__'
c++ --version | head -1
for run in 1 2; do
  dest="$out"/run"$run"
  mkdir "$dest"
  cp -R literal.py lines.py attempts candidates "$dest"/
  (
    cd "$dest"
    mkdir data
    "$py" -B literal.py 12 19 candidates/half19.txt
    "$py" -B lines.py 12 19 candidates/half19.txt
    c++ -O3 -std=c++17 attempts/packing/code/rows.cpp -o rows
    ./rows 12 8 7 8
    for name in data/n12-k7.bin data/n12-k8.bin; do cmp "$src"/"$name" "$name"; done
    c++ -O3 -std=c++17 attempts/cover/code/rotate.cpp -o rotate
    ./rotate 2 943 25000 19 100000 regenerated.txt
    cmp candidates/half19.txt regenerated.txt
    shasum -a 256 data/* candidates/half19.txt regenerated.txt
  ) > "$out"/run"$run".log
  cp "$dest"/regenerated.txt "$out"/regenerated"$run".txt
done
cmp "$out"/run1.log "$out"/run2.log
cat "$out"/run1.log
echo 'Both fresh builds, both tables, both boards and run logs match.'
