# Reproduce verdict — knight-covering-large-boards

context: subagent

I wrote my own checker from the domination rule in `claim/CLAIM.md`, independently of the suggested command in `claim/REPRODUCE.md`. Board is 35x35 with squares `(r,c)`, `0 <= r,c <= 34`; each knight covers itself and in-board squares at offsets `(±1,±2)` and `(±2,±1)`. I checked every square exhaustively (all 1225), not a sample.

## Checker 1 (Python, exhaustive)

```python
import sys, hashlib
from collections import Counter
R = C = 35
obj = sys.argv[1]
lines = open(obj, 'r', encoding='ascii').read().splitlines()
comments = [l for l in lines if l.strip().startswith('#')]
data = [l for l in lines if l.strip() and not l.strip().startswith('#')]
coords, bad = [], []
for i, l in enumerate(data):
    toks = l.split()
    if len(toks) != 2:
        bad.append((i, l, 'token count')); continue
    try:
        r, c = int(toks[0]), int(toks[1])
    except ValueError:
        bad.append((i, l, 'not int')); continue
    coords.append((r, c))
cnt = Counter(coords)
dups = [p for p, k in cnt.items() if k > 1]
oob = [p for p in coords if not (0 <= p[0] < R and 0 <= p[1] < C)]
moves = {(1,2),(1,-2),(-1,2),(-1,-2),(2,1),(2,-1),(-2,1),(-2,-1)}
covered = set(coords)
for r, c in coords:
    for dr, dc in moves:
        nr, nc = r + dr, c + dc
        if 0 <= nr < R and 0 <= nc < C:
            covered.add((nr, nc))
missing = sorted((r, c) for r in range(R) for c in range(C) if (r, c) not in covered)
print('file_lines', len(lines))
print('comment_lines', len(comments))
print('data_lines', len(data))
print('parsed_coords', len(coords))
print('distinct_coords', len(cnt))
print('bad_lines', len(bad))
print('duplicates', len(dups))
print('out_of_range', len(oob))
print('board_squares', R * C)
print('covered_squares', len(covered))
print('missing_squares', len(missing))
print('order_independent_missing', missing == sorted(set(missing)))
print('claimed_181_matches', len(coords) == 181 and not bad and not dups and not oob)
print('strictly_fewer_than_record_bar_182', len(coords) < 182)
print('coords_sha256', hashlib.sha256(repr(sorted(coords)).encode()).hexdigest())
print('first_missing', missing[:10])
ok = (not bad and not dups and not oob and not missing and len(coords) == 181 and len(coords) < 182)
print('RESULT', 'PASS' if ok else 'FAIL')
sys.exit(0 if ok else 1)
```

Command (from `claim/`): `python3 repro_check.py object/knights_35x35_181.txt`, run twice and compared.

Real output:

```
exit=0
file_lines 182
comment_lines 1
data_lines 181
parsed_coords 181
distinct_coords 181
bad_lines 0
duplicates 0
out_of_range 0
board_squares 1225
covered_squares 1225
missing_squares 0
order_independent_missing True
claimed_181_matches True
strictly_fewer_than_record_bar_182 True
coords_sha256 6849ec48ce50fbc00821cee20fcf6a71c2524dba5e0cf06ca89b8dfaaf3684a6
first_missing []
RESULT PASS
second_exit=0
deterministic
```

## Checker 2 (independent awk, exhaustive)

```awk
BEGIN{FS=" "; R=35; C=35}
/^[[:space:]]*#/ || NF==0 {next}
NF!=2 {bad++; next}
{
  r=$1+0; c=$2+0;
  if ($1 !~ /^-?[0-9]+$/ || $2 !~ /^-?[0-9]+$/) {bad++; next}
  if (r<0||r>=R||c<0||c>=C) {oob++; next}
  n++; key=r SUBSEP c;
  if (seen[key]++) dup++;
  cov[key]=1;
  split("1,2 1,-2 -1,2 -1,-2 2,1 2,-1 -2,1 -2,-1", mv, " ");
  for (i=1;i<=8;i++) {split(mv[i], d, ","); rr=r+d[1]; cc=c+d[2]; if(rr>=0&&rr<R&&cc>=0&&cc<C) cov[rr SUBSEP cc]=1}
}
END{
  cc=0; for (r=0;r<R;r++) for(c=0;c<C;c++) if ((r SUBSEP c) in cov) cc++;
  print "awk_knights", n, "awk_distinct", n-dup, "awk_bad", bad+0, "awk_oob", oob+0, "awk_covered", cc, "awk_missing", R*C-cc;
  print "AWK_RESULT", (n==181 && dup==0 && bad==0 && oob==0 && cc==1225) ? "PASS" : "FAIL";
}
```

Command (from `claim/`): `awk -f repro_check.awk object/knights_35x35_181.txt`

Real output:

```
awk_knights 181 awk_distinct 181 awk_bad 0 awk_oob 0 awk_covered 1225 awk_missing 0
AWK_RESULT PASS
```

## Properties verified

- Object file exists at `claim/object/knights_35x35_181.txt`, 182 lines: 1 comment header + 181 coordinate lines, all well-formed integer pairs.
- Exactly 181 distinct knights, all inside the 35x35 board, none duplicated or out of range.
- All 1225 board squares are occupied or attacked; 0 missing. Confirmed by two independent exhaustive checkers.
- Claimed value 181 matches the object count and is strictly fewer than the 182-knight Contest Center bar recorded in `claim/RECORD.md`.
- No nondeterminism: two runs identical (including coordinate-set hash); coverage is set-based and order-independent.

Record comparison in `claim/RECORD.md` (182 bar vs 181 object) is consistent with the verified object count; the claim itself is limited to the 35x35 board.

pass: true
