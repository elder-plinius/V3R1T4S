from pathlib import Path
import sys
n=11
def check(path):
    grid=[line.split() for line in Path(path).read_text().splitlines()]
    if len(grid)!=n or any(len(row)!=n for row in grid):
        raise ValueError("expected an 11 by 11 grid")
    expected=set("ABCDEFGHIJKLMNOPQ")
    if set(x for row in grid for x in row) != expected:
        raise ValueError("expected exactly 17 labels A through Q")
    for r in range(n):
        for c in range(n):
            seen={grid[rr][cc] for rr in range(n) for cc in range(n)
                  if (rr,cc)!=(r,c) and (rr==r or cc==c or abs(rr-r)==abs(cc-c))}
            if seen!=expected: raise ValueError(f"unattacked colors at ({r+1},{c+1}): {sorted(expected-seen)}")
try:
    check(sys.argv[1] if len(sys.argv)>1 else "board.txt")
except ValueError as e:
    print("FAIL:",e)
    sys.exit(1)
print("PASS: 121 squares, 17 classes, distinct attacker from every class at every square")
