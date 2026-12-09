"""Verify a hexadecimal binary constant-weight code using shared subsets."""

import sys
from itertools import combinations
from pathlib import Path
from re import fullmatch


def check(path: Path, n: int, d: int, w: int, lower: int, upper: int) -> None:
    lines = path.read_text(encoding="ascii").splitlines()
    if any(fullmatch(r"[0-9A-Fa-f]+", line) is None for line in lines):
        raise ValueError("invalid hexadecimal word")
    words = [int(line, 16) for line in lines]
    if not lower < len(words) <= upper or len(set(words)) != len(words):
        raise ValueError("size or distinctness failed")
    if any(x >= 1 << n or x.bit_count() != w for x in words):
        raise ValueError("length or weight failed")
    seen: set[int] = set()
    for word in words:
        bits = [i for i in range(n) if word >> i & 1]
        for subset in combinations(bits, w - d // 2 + 1):
            mask = sum(1 << i for i in subset)
            if mask in seen:
                raise ValueError("distance failed")
            seen.add(mask)
    print(f"A({n},{d},{w}) >= {len(words)}: {len(seen)} subsets checked")


if __name__ == "__main__":
    check(Path(sys.argv[1]), *map(int, sys.argv[2:]))
