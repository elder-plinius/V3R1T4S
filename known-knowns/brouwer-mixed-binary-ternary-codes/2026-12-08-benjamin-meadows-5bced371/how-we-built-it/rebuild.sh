#!/bin/sh
# Rebuild the object: rerun steps A to J. Run from the package folder:
#   sh how-we-built-it/rebuild.sh
# Needs a C compiler and Python 3 with numpy and networkx (used by freepoints.py). Compiles the search program,
# writes the group files again and compares them with the ones in how-we-built-it/, reruns every step, checks the
# sha256 of every intermediate code and compares the final code with the object byte for byte. Last line: PASS or FAIL.
set -u
H=how-we-built-it
P=$(pwd)
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
CC=${CC:-cc}
$CC -O2 -o "$T/orbit_ils" $H/orbit_ils.c || { echo "compile failed"; echo FAIL; exit 1; }
ok=1
echo "== step A"
(cd "$T" && python3 "$P/$H/vec3spec.py" spec-stepA.txt 7 1011100011122 0100011122111)
if cmp -s "$T/spec-stepA.txt" $H/spec-stepA.txt; then echo "group file equals how-we-built-it/spec-stepA.txt"; else echo "group file differs from how-we-built-it/spec-stepA.txt"; ok=0; fi
ILS_ALG=3 ILS_STALL=4000 "$T/orbit_ils" $H/spec-stepA.txt 1 40000 "$T/stepA.txt" 162 > "$T/logA.txt" 2>&1
cat "$T/logA.txt"
S=$(python3 -c 'import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$T/stepA.txt")
echo "step A code: $(wc -l < "$T/stepA.txt" | tr -d ' ') words, sha256 $S"
[ "$S" = be5e8a67c9252d7876cc9959c6c4d79238b841ba0ad4c3a51ea776b243f6432c ] || { echo "step A code differs from the recorded one"; ok=0; }
echo "== step B"
(cd "$T" && python3 "$P/$H/tern2bin.py" stepA.txt stepB.txt 8 00,01,11)
S=$(python3 -c 'import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$T/stepB.txt")
echo "step B code: $(wc -l < "$T/stepB.txt" | tr -d ' ') words, sha256 $S"
[ "$S" = fce49e47c7dc22ef0cb32485490f77537803a3f52e4a4e0d09bc84fb02a2cb25 ] || { echo "step B code differs from the recorded one"; ok=0; }
echo "== step C"
(cd "$T" && python3 "$P/$H/mkvecspec.py" spec-stepC.txt 7 2 8 1111111100200)
if cmp -s "$T/spec-stepC.txt" $H/spec-stepC.txt; then echo "group file equals how-we-built-it/spec-stepC.txt"; else echo "group file differs from how-we-built-it/spec-stepC.txt"; ok=0; fi
echo "== step D"
ILS_INIT="$T/stepB.txt" ILS_ALG=3 ILS_STALL=4000 "$T/orbit_ils" $H/spec-stepC.txt 1 20000 "$T/stepD.txt" 163 > "$T/logD.txt" 2>&1
cat "$T/logD.txt"
S=$(python3 -c 'import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$T/stepD.txt")
echo "step D code: $(wc -l < "$T/stepD.txt" | tr -d ' ') words, sha256 $S"
[ "$S" = fd8f0e9afce97eaad0b1bb7a78aa07647d5d24d3211712768852ba7f6afd5ade ] || { echo "step D code differs from the recorded one"; ok=0; }
echo "== step E"
(cd "$T" && python3 "$P/$H/freepoints.py" stepD.txt 2 12 7 stepE.txt)
S=$(python3 -c 'import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$T/stepE.txt")
echo "step E code: $(wc -l < "$T/stepE.txt" | tr -d ' ') words, sha256 $S"
[ "$S" = e9aebffa4e0ddacc73bb36cd5f7c457443589f418b60a59d3438d30c04c20594 ] || { echo "step E code differs from the recorded one"; ok=0; }
echo "== step F"
printf 'alph 2^2,3^12\nd 7\nmaxsize 1000000\nH 0\nend\n' > "$T/spec-stepF.txt"
ILS_INIT="$T/stepE.txt" ILS_ALG=3 ILS_STALL=4000 "$T/orbit_ils" "$T/spec-stepF.txt" 1 20000 "$T/stepF.txt" 432 > "$T/logF.txt" 2>&1
cat "$T/logF.txt"
S=$(python3 -c 'import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$T/stepF.txt")
echo "step F code: $(wc -l < "$T/stepF.txt" | tr -d ' ') words, sha256 $S"
[ "$S" = 340f76a85e065ea1164028dcc0c9a9a0f68287dbaf1656fd3ffd0bf8b99ce5df ] || { echo "step F code differs from the recorded one"; ok=0; }
echo "== step G"
(cd "$T" && python3 "$P/$H/mixderive.py" stepF.txt 2 stepG.txt 12 12)
S=$(python3 -c 'import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$T/stepG.txt")
echo "step G code: $(wc -l < "$T/stepG.txt" | tr -d ' ') words, sha256 $S"
[ "$S" = 4846f772d9a89b053f7d8e46f92c9813c89cfcf1e74f36cdb3058f04201acb89 ] || { echo "step G code differs from the recorded one"; ok=0; }
echo "== step H"
printf 'alph 2^3,3^11\nd 7\nmaxsize 1000000\nH 0\nend\n' > "$T/spec-stepH.txt"
ILS_INIT="$T/stepG.txt" ILS_ALG=3 ILS_STALL=4000 "$T/orbit_ils" "$T/spec-stepH.txt" 1 20000 "$T/stepH.txt" 288 > "$T/logH.txt" 2>&1
cat "$T/logH.txt"
S=$(python3 -c 'import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$T/stepH.txt")
echo "step H code: $(wc -l < "$T/stepH.txt" | tr -d ' ') words, sha256 $S"
[ "$S" = d3d1408e76b62484ea73aeca623a3aec125f8e2301a81556d1ceda000ad5840a ] || { echo "step H code differs from the recorded one"; ok=0; }
echo "== step I"
(cd "$T" && python3 "$P/$H/mixderive.py" stepH.txt 3 stepI.txt 11 12)
S=$(python3 -c 'import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$T/stepI.txt")
echo "step I code: $(wc -l < "$T/stepI.txt" | tr -d ' ') words, sha256 $S"
[ "$S" = 046ce43df80bcd8e439f63632bfc558261daa003f550453ed9cf29fc2cf31c90 ] || { echo "step I code differs from the recorded one"; ok=0; }
echo "== step J"
(cd "$T" && python3 "$P/$H/freepoints.py" stepI.txt 4 10 7 stepJ.txt)
S=$(python3 -c 'import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$T/stepJ.txt")
echo "step J code: $(wc -l < "$T/stepJ.txt" | tr -d ' ') words, sha256 $S"
[ "$S" = bce80e7191a824e8de47bbe07193da419eaaaf5d8748aa9947b9f35afb98a8bf ] || { echo "step J code differs from the recorded one"; ok=0; }
times > "$T/times.txt"
set -- $(tail -n 1 "$T/times.txt" | tr 'ms' '  ')
echo "CPU seconds of all steps (user+system): $(echo "$1 $2 $3 $4" | awk '{printf "%.1f", $1*60+$2+$3*60+$4}')"
if grep -v '^#' object/N-4-10-7-108words.txt | cmp -s - "$T/stepJ.txt"; then
  echo "step J output equals the object (without its first line), byte for byte"
else
  echo "step J output differs from the object"; ok=0
fi
if [ "$ok" = 1 ]; then echo PASS; else echo FAIL; exit 1; fi
