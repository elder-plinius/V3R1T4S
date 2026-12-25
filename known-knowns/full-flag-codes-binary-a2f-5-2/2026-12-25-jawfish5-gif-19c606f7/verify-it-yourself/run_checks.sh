#!/bin/sh
# Run from the package folder:  sh verify-it-yourself/run_checks.sh
# Checks partial win p1: object/p1_solution_378.txt holds 378 distinct full flags of F_2^6 with
# pairwise injection distance >= 6 (so A^f_2(6, 6) >= 378 > 224), and
# object/p1_solution_378_bases.txt lists ordered bases that generate exactly those flags.
#   1. sha256sum -c SHA256SUMS over the whole package;
#   2. compile verify-it-yourself/verify_p1_c.c fresh (gcc -std=c11 -O2 -Wall -Wextra) into a temporary folder;
#   3. positive check: the C verifier and the Python verifier both accept the two object files;
#   4. tightened negative controls on BOTH verifiers: copies of the object files are checked with cmp,
#      three mathematical mutations are applied, each mutation is checked to change only the intended
#      line(s), and each rejection must exit with status exactly 1 AND print the exact mathematical
#      rejection string;
#   5. the package is left clean (no binaries, __pycache__, *.pyc or hidden files) and SHA256SUMS still matches.
# The last output line is PASS or FAIL.
cd "$(dirname "$0")/.." || { echo FAIL; exit 1; }
export PYTHONDONTWRITEBYTECODE=1
ok=1
T=$(mktemp -d) || { echo FAIL; exit 1; }
trap 'rm -rf "$T"' EXIT
N="$T/neg"
SOL="object/p1_solution_378.txt"
BAS="object/p1_solution_378_bases.txt"
CSRC="verify-it-yourself/verify_p1_c.c"
PYV="verify-it-yourself/verify_p1_py.py"
CBIN="$T/verify_p1_c"

echo "== 1. sha256sum -c SHA256SUMS"
if sha256sum -c --quiet SHA256SUMS; then echo "SHA256SUMS: all OK"; else echo "SHA256SUMS: MISMATCH"; ok=0; fi

echo "== 2. compile the C verifier fresh (gcc -std=c11 -O2 -Wall -Wextra)"
if command -v gcc >/dev/null 2>&1; then
  if gcc -std=c11 -O2 -Wall -Wextra "$CSRC" -o "$CBIN" 2>"$T/gcc.err"; then
    echo "gcc -std=c11 -O2 -Wall -Wextra $CSRC: compiled"
    if [ -s "$T/gcc.err" ]; then echo "compiler warnings:"; cat "$T/gcc.err"; ok=0; else echo "no compiler warnings"; fi
  else echo "gcc failed on $CSRC"; cat "$T/gcc.err"; ok=0; fi
else
  echo "gcc not found: the C verifier cannot be built"; ok=0
fi

# run_checker KIND MASKS BASES OUTFILE -> sets rc
run_checker() {
  if [ "$1" = C ]; then "$CBIN" "$2" "$3" > "$4" 2>&1; rc=$?
  else python3 "$PYV" "$2" "$3" > "$4" 2>&1; rc=$?; fi
}

echo "== 3. positive checks on the object (both verifiers)"
ACC='ACCEPT: 378 distinct full flags of F_2^6, minimum injection distance 6 >= 6, 378 >= 225, bases reproduce all flags'
for kind in C PY; do
  if [ "$kind" = C ] && [ ! -x "$CBIN" ]; then echo "C verifier binary missing"; ok=0; continue; fi
  run_checker $kind "$SOL" "$BAS" "$T/pos_$kind.out"
  if [ $rc -eq 0 ] && grep -qxF "$ACC" "$T/pos_$kind.out"; then
    echo "$kind verifier accepts: $(cat "$T/pos_$kind.out")"
  else
    echo "$kind verifier did not accept the object (exit $rc):"; cat "$T/pos_$kind.out"; ok=0
  fi
done

echo "== 4. tightened negative controls (both verifiers; exit status exactly 1 and the exact rejection string)"
negfail=0
negwhy=""
nfail() { negfail=1; negwhy="$negwhy
  - $1"; }

copyck() {
  if ! cp "$1" "$2"; then nfail "copy of $3 failed"; return 1; fi
  if [ -f "$2" ] && cmp -s "$1" "$2"; then echo "copy OK (cmp identical): $3"; return 0; fi
  nfail "copy of $3 is missing or differs from the source"; return 1
}

# expect_reject KIND MASKS BASES LABEL MESSAGE
expect_reject() {
  if [ ! -f "$2" ] || [ ! -f "$3" ]; then nfail "$4: input file is missing"; return; fi
  if [ "$1" = C ] && [ ! -x "$CBIN" ]; then nfail "$4: C verifier binary is missing"; return; fi
  run_checker "$1" "$2" "$3" "$T/neg.out"
  if [ $rc -eq 0 ]; then nfail "$4: $1 verifier ACCEPTED it"; cat "$T/neg.out"
  elif [ $rc -ne 1 ]; then nfail "$4: $1 verifier exited $rc, not a mathematical rejection (exit 1)"; cat "$T/neg.out"
  elif grep -qxF "$5" "$T/neg.out"; then echo "rejected (exit 1) by $1 verifier, $4: $5"
  else nfail "$4: $1 verifier exited 1 without the expected message '$5'"; cat "$T/neg.out"; fi
}

mkdir -p "$N" || nfail "could not create the temporary folder"
copyck "$SOL" "$N/sol.txt" "masks object"
copyck "$BAS" "$N/bas.txt" "bases object"

if [ $negfail -eq 0 ]; then
  if python3 - "$N" <<'PY'
import sys
N = sys.argv[1]
S = open(N + "/sol.txt").read().split("\n")
B = open(N + "/bas.txt").read().split("\n")
assert S[-1] == "" and B[-1] == ""
S, B = S[:-1], B[:-1]
assert S[0] == "378" and B[0] == "378" and len(S) == 379 and len(B) == 379

def save(name, L):
    open(N + "/" + name, "w").write("\n".join(L) + "\n")

def changed(X, Y):
    assert len(X) == len(Y)
    return [i for i in range(len(X)) if X[i] != Y[i]]

last = len(S) - 1   # index of the last data line (line 379 of the file, flag 378)

# (a) duplicate flag: the last flag (and its bases line) is replaced by a copy of the first flag.
Sa, Ba = S[:], B[:]
Sa[last] = S[1]
Ba[last] = B[1]
save("dup_sol.txt", Sa); save("dup_bas.txt", Ba)
assert changed(S, Sa) == [last] and changed(B, Ba) == [last], "duplicate mutation changed unexpected lines"
print("mutation (a) duplicate flag: only the last data line of each object file changed")

# (b) non-subspace: in the last flag, the mask of W1 is replaced by 7 = {0, e1, e2},
#     which has 3 elements and is not a subspace; its bases line is left unchanged.
Sb = S[:]
parts = S[last].split()
assert parts[0] != "7"
parts[0] = "7"
Sb[last] = " ".join(parts)
save("nonsub_sol.txt", Sb)
assert changed(S, Sb) == [last], "non-subspace mutation changed unexpected lines"
assert [i for i in range(5) if S[last].split()[i] != Sb[last].split()[i]] == [0]
print("mutation (b) non-subspace W1 = {0, e1, e2}: only the first entry of the last data line of the masks file changed")

# (b2) broken nesting: in the last flag, W1 is replaced by the 1-dimensional subspace W1 of the first flag
#      unless that is the same; choose a 1-space not contained in the last flag's W2.
def bits(m): return [v for v in range(64) if (m >> v) & 1]
L = [int(x) for x in S[last].split()]
new = None
for v in range(1, 64):
    cand = 1 | (1 << v)
    if (cand & L[1]) != cand:
        new = cand; break
Sc = S[:]
Lc = L[:]; Lc[0] = new
Sc[last] = " ".join(str(x) for x in Lc)
save("nest_sol.txt", Sc)
assert changed(S, Sc) == [last], "nesting mutation changed unexpected lines"
print("mutation (b2) broken nesting W1 not contained in W2: only the first entry of the last data line of the masks file changed")

# (c) flag at injection distance < 6: the last flag is replaced by the first flag with its
#     1-dimensional subspace changed to another 1-space inside its W2 (distance 1 from the first flag),
#     with the matching canonical bases line.
def span(vs):
    R = {0}
    for v in vs: R |= {s ^ v for s in R}
    return R
def mask(R):
    m = 0
    for v in R: m |= 1 << v
    return m
F = [int(x) for x in S[1].split()]
alt = None
for v in range(1, 64):
    cand = 1 | (1 << v)
    if cand != F[0] and (cand & F[1]) == cand:
        alt = cand; break
G = [alt] + F[1:]
assert tuple(G) not in set(tuple(int(x) for x in l.split()) for l in S[1:])
b = []; prev = {0}
for k in range(5):
    W = set(bits(G[k]))
    b.append(min(W - prev)); prev = W
assert [mask(span(b[:k])) for k in range(1, 6)] == G
Sd, Bd = S[:], B[:]
Sd[last] = " ".join(str(x) for x in G)
Bd[last] = " ".join(str(x) for x in b)
save("near_sol.txt", Sd); save("near_bas.txt", Bd)
assert changed(S, Sd) == [last] and changed(B, Bd) == [last], "near-flag mutation changed unexpected lines"
print("mutation (c) flag at injection distance 1 from flag 1: only the last data line of each object file changed")
PY
  then echo "all mutations verified to change only the intended line(s)"
  else nfail "mutation construction or locality check failed"; fi
fi

if [ $negfail -eq 0 ]; then
  echo "-- (a) duplicate flag"
  for kind in C PY; do expect_reject $kind "$N/dup_sol.txt" "$N/dup_bas.txt" "duplicate flag" "REJECT: duplicate flag: lines 1 and 378 are identical"; done
  echo "-- (b) non-subspace"
  for kind in C PY; do expect_reject $kind "$N/nonsub_sol.txt" "$N/bas.txt" "non-subspace" "REJECT: flag 378 position 1 is not a 1-dimensional subspace"; done
  echo "-- (b2) broken nesting"
  for kind in C PY; do expect_reject $kind "$N/nest_sol.txt" "$N/bas.txt" "broken nesting" "REJECT: flag 378 is not nested: W1 is not contained in W2"; done
  echo "-- (c) flag at injection distance < 6"
  for kind in C PY; do expect_reject $kind "$N/near_sol.txt" "$N/near_bas.txt" "near flag" "REJECT: injection distance below 6: lines 1 and 378 are at distance 1 (4 pairs below 6)"; done
fi

if [ $negfail -eq 0 ]; then
  echo "negative controls: every mutation rejected by both verifiers, each with exit 1 and its exact mathematical rejection string"
else
  echo "negative controls FAILED:$negwhy"; ok=0
fi

echo "== 5. package left clean"
left=$(find . -mindepth 1 \( -name '__pycache__' -o -name '*.pyc' -o -name 'verify_p1_c' -o -name 'solve_p1_c63' -o -name '*.o' -o -name '.*' \) | head -5)
if [ -z "$left" ]; then echo "no binaries, __pycache__, *.pyc or hidden files in the package"; else echo "stray artifacts: $left"; ok=0; fi
if sha256sum -c --quiet SHA256SUMS; then echo "SHA256SUMS: still all OK after the checks"; else echo "SHA256SUMS: MISMATCH after the checks"; ok=0; fi

if [ $ok -eq 1 ]; then echo PASS; exit 0; else echo FAIL; exit 1; fi
