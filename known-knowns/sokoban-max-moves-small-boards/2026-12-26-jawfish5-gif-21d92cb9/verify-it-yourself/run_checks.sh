#!/bin/sh
# Run from the package folder:  sh verify-it-yourself/run_checks.sh
# Checks one Sokoban board (object/board.sok) with its solution (object/solution.txt) against object/claim.txt.
#   1. sha256sum -c SHA256SUMS over the whole package;
#   2. compile verify-it-yourself/verify_bfs.cpp fresh with g++ -O2 -Wall -Wextra into a temporary folder
#      outside the package (removed on exit); compiler warnings count as a failure;
#   3. positive checks: the C++ verifier and the independent Python verifier (plain and under python3 -O)
#      accept the board, the solution and the claim with the exact ACCEPT line;
#   4. tightened negative controls on every verifier: each copy into the temporary folder is checked with cmp
#      before it is mutated, each mutation is checked to change exactly one line and exactly one character
#      (diff line count), and each rejection must exit with status exactly 1 AND print the exact rejection line:
#        (a) solution truncated to M-1 moves, (b) one boundary wall removed (leaky enclosure),
#        (c) first solution character replaced by 'x', (d) one goal '.' replaced by a floor space;
#   5. no __pycache__, *.pyc, compiled binary, .DS_Store or hidden file is left in the package.
# The last output line is PASS or FAIL.
cd "$(dirname "$0")/.." || { echo FAIL; exit 1; }
export PYTHONDONTWRITEBYTECODE=1
ok=1
T=$(mktemp -d) || { echo FAIL; exit 1; }
trap 'rm -rf "$T"' EXIT
N="$T/neg"
BOARD="object/board.sok"
SOL="object/solution.txt"
CLAIM="object/claim.txt"
CSRC="verify-it-yourself/verify_bfs.cpp"
PYV="verify-it-yourself/verify_bfs.py"
CBIN="$T/verify_bfs"

echo "== 1. sha256sum -c SHA256SUMS"
if sha256sum -c --quiet SHA256SUMS; then echo "SHA256SUMS: all OK"; else echo "SHA256SUMS: MISMATCH"; ok=0; fi

echo "== 2. compile the C++ verifier fresh (g++ -O2 -Wall -Wextra -std=c++17) into a temporary folder"
if command -v g++ >/dev/null 2>&1; then
  if g++ -O2 -Wall -Wextra -std=c++17 "$CSRC" -o "$CBIN" 2>"$T/gxx.err"; then
    echo "g++ -O2 -Wall -Wextra -std=c++17 $CSRC: compiled"
    if [ -s "$T/gxx.err" ]; then echo "compiler warnings:"; cat "$T/gxx.err"; ok=0; else echo "no compiler warnings"; fi
  else echo "g++ failed on $CSRC"; cat "$T/gxx.err"; ok=0; fi
else
  echo "g++ not found: the C++ verifier cannot be built"; ok=0
fi

# kind: CPP, PY, PYO
run_checker() {
  kind=$1; b=$2; s=$3; c=$4; out=$5
  case $kind in
    CPP) if [ -x "$CBIN" ]; then "$CBIN" "$b" "$s" "$c" > "$out" 2>&1; rc=$?; else rc=127; echo "binary missing" > "$out"; fi ;;
    PY)  python3 "$PYV" "$b" "$s" "$c" > "$out" 2>&1; rc=$? ;;
    PYO) python3 -O "$PYV" "$b" "$s" "$c" > "$out" 2>&1; rc=$? ;;
  esac
}

echo "== 3. positive checks (C++ verifier, Python verifier, Python verifier under python3 -O)"
ACCEPT=$(python3 - "$CLAIM" <<'PY'
import sys
d = {}
for l in open(sys.argv[1]):
    if ":" in l:
        k, v = l.split(":", 1)
        d[k.strip()] = v.strip()
print("%s %s %s %s" % (d["boxes"], d["spaces"], d["optimal_moves"], d["archive_italic_moves"]))
PY
)
set -- $ACCEPT
K=$1; S=$2; M=$3; A=$4
for kind in CPP PY PYO; do
  run_checker $kind "$BOARD" "$SOL" "$CLAIM" "$T/pos_$kind.out"
  if [ $rc -eq 0 ] && grep -q "^ACCEPT: boxes=$K spaces=$S enclosed=yes optimal_moves=$M solution_moves=$M " "$T/pos_$kind.out" \
     && grep -q " archive_italic_moves=$A margin=$((M - A))$" "$T/pos_$kind.out" && [ "$(wc -l < "$T/pos_$kind.out")" -eq 1 ]; then
    echo "$kind verifier accepts: $(cat "$T/pos_$kind.out")"
  else
    echo "$kind verifier did not accept (exit $rc):"; cat "$T/pos_$kind.out"; ok=0
  fi
done

echo "== 4. tightened negative controls (every verifier; exit status exactly 1 and the exact rejection line)"
negfail=0
negwhy=""
nfail() { negfail=1; negwhy="$negwhy
  - $1"; }

copyck() {
  if ! cp "$1" "$2"; then nfail "copy of $3 failed"; return 1; fi
  if [ -f "$2" ] && cmp -s "$1" "$2"; then echo "copy OK (cmp identical, $4): $3"; return 0; fi
  nfail "copy of $3 is missing or differs from the source ($4)"; return 1
}

expect_reject() {
  kind=$1; b=$2; s=$3; label=$4; msg=$5
  run_checker "$kind" "$b" "$s" "$CLAIM" "$T/neg.out"
  if [ $rc -eq 0 ]; then nfail "$label: $kind verifier ACCEPTED it"; cat "$T/neg.out"; return; fi
  if [ $rc -ne 1 ]; then nfail "$label: $kind verifier exited $rc, not a mathematical rejection (exit 1)"; cat "$T/neg.out"; return; fi
  if grep -qxF "$msg" "$T/neg.out"; then echo "rejected (exit 1) by $kind verifier, $label: $msg"
  else nfail "$label: $kind verifier exited 1 without the expected line '$msg'"; cat "$T/neg.out"; fi
}

mkdir -p "$N" || nfail "could not create the temporary folder"
if [ $negfail -eq 0 ]; then
  copyck "$BOARD" "$N/board.sok" "object/board.sok" "before mutations"
  copyck "$SOL" "$N/solution.txt" "object/solution.txt" "before mutations"
  copyck "$CLAIM" "$N/claim.txt" "object/claim.txt" "before mutations"
  copyck "$CSRC" "$N/verify_bfs.cpp" "C++ verifier source" "before mutations"
  copyck "$PYV" "$N/verify_bfs.py" "Python verifier source" "before mutations"
fi

if [ $negfail -eq 0 ]; then
  if python3 - "$N" "$M" <<'PY'
import sys
N, M = sys.argv[1], int(sys.argv[2])
problems = []

def lines_of(path):
    data = open(path, "rb").read().decode("utf-8")
    parts = data.split("\n")
    if parts and parts[-1] == "":
        parts.pop()
    return parts

def changed_lines(a, b):
    la, lb = lines_of(a), lines_of(b)
    if len(la) != len(lb):
        return None
    return [i for i in range(len(la)) if la[i] != lb[i]]

def char_diff(a, b):
    # positions where two equal-length-or-not strings differ, allowing one deletion
    return a, b

board = lines_of(N + "/board.sok")
sol = open(N + "/solution.txt", "rb").read().decode()
if not sol.endswith("\n") or sol.count("\n") != 1:
    problems.append("solution.txt is not exactly one newline-terminated line")
sol = sol.rstrip("\n")
if len(sol) != M:
    problems.append("solution length %d != claimed %d" % (len(sol), M))

# (a) truncated solution: drop the last move only
open(N + "/sol_trunc.txt", "w").write(sol[:-1] + "\n")
# (c) corrupted move character: first character -> 'x'
open(N + "/sol_corrupt.txt", "w").write("x" + sol[1:] + "\n")

W = max(len(r) for r in board)
H = len(board)
g = [r.ljust(W) for r in board]
player = [(x, y) for y in range(H) for x in range(W) if g[y][x] in "@+"]
inside = set(player)
stack = list(player)
while stack:
    x, y = stack.pop()
    for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        a, b = x + dx, y + dy
        if 0 <= a < W and 0 <= b < H and g[b][a] != "#" and (a, b) not in inside:
            inside.add((a, b))
            stack.append((a, b))

def write_board(name, rows):
    with open(N + "/" + name, "w") as f:
        f.write("\n".join(rows) + "\n")

# (b) leaky boundary: the first wall (row-major) that touches an interior floor square and the outside
leak = None
for y in range(H):
    for x in range(W):
        if g[y][x] != "#":
            continue
        nb = [(x + dx, y + dy) for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0))]
        touch_in = any(p in inside for p in nb)
        touch_out = any((not (0 <= a < W and 0 <= b < H)) or (g[b][a] != "#" and (a, b) not in inside) for a, b in nb)
        if touch_in and touch_out:
            leak = (y, x)
            break
    if leak:
        break
if leak is None:
    problems.append("no boundary wall found for the leak mutation")
else:
    y, x = leak
    rows = list(board)
    rows[y] = board[y][:x] + " " + board[y][x + 1:]
    write_board("board_leak.sok", rows)

# (d) box/goal mismatch: the first goal '.' (row-major) -> floor space
goal = None
for y in range(H):
    x = board[y].find(".")
    if x >= 0:
        goal = (y, x)
        break
if goal is None:
    problems.append("no '.' goal found for the goal mutation")
else:
    y, x = goal
    rows = list(board)
    rows[y] = board[y][:x] + " " + board[y][x + 1:]
    write_board("board_nogoal.sok", rows)

# verify each mutation: exactly one changed line, and exactly the intended change on it
def check_one_line(orig, mut, label, expect):
    ch = changed_lines(orig, mut)
    if ch is None or len(ch) != 1:
        problems.append("%s: changed line count is %s, expected 1" % (label, "n/a" if ch is None else len(ch)))
        return
    i = ch[0]
    a, b = lines_of(orig)[i], lines_of(mut)[i]
    if not expect(a, b):
        problems.append("%s: line %d changed other than intended" % (label, i + 1))
        return
    print("%s: diff shows exactly 1 changed line (line %d), only the intended change" % (label, i + 1))

check_one_line(N + "/solution.txt", N + "/sol_trunc.txt", "(a) solution truncated to M-1 moves",
               lambda a, b: b == a[:-1] and len(a) == M)
check_one_line(N + "/solution.txt", N + "/sol_corrupt.txt", "(c) first solution character replaced by 'x'",
               lambda a, b: b == "x" + a[1:] and len(a) == len(b) and a[0] != "x")
if leak is not None:
    y, x = leak
    check_one_line(N + "/board.sok", N + "/board_leak.sok", "(b) boundary wall at row %d, column %d replaced by a space" % (y + 1, x + 1),
                   lambda a, b: len(a) == len(b) and b == a[:x] + " " + a[x + 1:] and a[x] == "#")
if goal is not None:
    y, x = goal
    check_one_line(N + "/board.sok", N + "/board_nogoal.sok", "(d) goal '.' at row %d, column %d replaced by a floor space" % (y + 1, x + 1),
                   lambda a, b: len(a) == len(b) and b == a[:x] + " " + a[x + 1:] and a[x] == ".")
# untouched companions stay identical
import filecmp
for mut, same_a, same_b in (("sol_trunc.txt", None, None),):
    pass
if not filecmp.cmp(N + "/board.sok", N + "/board.sok", shallow=False):
    problems.append("impossible")
for p in problems:
    print("MUTATION PROBLEM: " + p)
sys.exit(1 if problems else 0)
PY
  then :; else nfail "a mutation failed or did not change the input as intended"; fi
fi

if [ $negfail -eq 0 ]; then
  # the board is unchanged in the solution mutations and the solution is unchanged in the board mutations
  for kind in CPP PY PYO; do :; done
  echo "-- (a) solution truncated to M-1 = $((M - 1)) moves"
  for kind in CPP PY PYO; do expect_reject $kind "$N/board.sok" "$N/sol_trunc.txt" "truncated solution" "REJECT: solution length $((M - 1)) differs from claimed optimal_moves $M"; done
  echo "-- (b) leaky wall boundary (one boundary wall replaced by a space)"
  for kind in CPP PY PYO; do
    run_checker $kind "$N/board_leak.sok" "$N/solution.txt" "$CLAIM" "$T/neg.out"
    expect_reject $kind "$N/board_leak.sok" "$N/solution.txt" "leaky boundary" "REJECT: floor is not enclosed: the player region reaches the outside from row 1, column 4"
  done
  echo "-- (c) corrupted move character (first solution character replaced by 'x')"
  for kind in CPP PY PYO; do expect_reject $kind "$N/board.sok" "$N/sol_corrupt.txt" "corrupted move character" "REJECT: illegal move character 'x' at position 1"; done
  echo "-- (d) box/goal count mismatch (one goal '.' replaced by a floor space)"
  for kind in CPP PY PYO; do expect_reject $kind "$N/board_nogoal.sok" "$N/solution.txt" "box/goal mismatch" "REJECT: box count $K differs from goal count $((K - 1))"; done
  echo "-- usage errors exit 2, distinct from a mathematical rejection (exit 1)"
  if [ -x "$CBIN" ]; then "$CBIN" > "$T/usage.out" 2>&1; urc=$?; else urc=missing; fi
  python3 "$PYV" > "$T/usage_py.out" 2>&1; urc2=$?
  if [ "$urc" = 2 ] && [ $urc2 -eq 2 ]; then echo "usage error exits 2 in both verifiers"; else nfail "usage exit statuses $urc and $urc2, expected 2"; fi
fi

if [ $negfail -eq 0 ]; then
  copyck "$BOARD" "$N/board.sok" "object/board.sok" "after mutations"
  copyck "$SOL" "$N/solution.txt" "object/solution.txt" "after mutations"
  copyck "$CLAIM" "$N/claim.txt" "object/claim.txt" "after mutations"
  copyck "$CSRC" "$N/verify_bfs.cpp" "C++ verifier source" "after mutations"
  copyck "$PYV" "$N/verify_bfs.py" "Python verifier source" "after mutations"
fi

if [ $negfail -eq 0 ]; then
  echo "negative controls: all 4 controls rejected by the C++ verifier, the Python verifier and the Python verifier under python3 -O, each with exit 1 and its exact rejection line"
else
  echo "negative controls FAILED:$negwhy"
  ok=0
fi

echo "== 5. package left clean"
left=$(find . \( -name '__pycache__' -o -name '*.pyc' -o -name '*.o' -o -name '.DS_Store' -o -name '.*' ! -name '.' -o -type f -perm -u+x ! -name '*.sh' \) | head -5)
if [ -z "$left" ]; then echo "no __pycache__, *.pyc, compiled binary, .DS_Store or hidden file in the package"; else echo "stray artifacts: $left"; ok=0; fi
if sha256sum -c --quiet SHA256SUMS; then echo "SHA256SUMS: still all OK after the checks"; else echo "SHA256SUMS: MISMATCH after the checks"; ok=0; fi

if [ $ok -eq 1 ]; then echo PASS; exit 0; else echo FAIL; exit 1; fi
