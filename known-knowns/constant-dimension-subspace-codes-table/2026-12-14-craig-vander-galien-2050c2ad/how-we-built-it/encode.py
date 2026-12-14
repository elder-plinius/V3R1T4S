"""Write a single binary lift certificate from saved packings and inner data."""
import base64
import json
import lzma
from pathlib import Path
import struct
import sys


def rows(line):
    return [int(x[::-1], 2) for x in line.split()]


def encode(n, seed, planes, lines, inner=None):
    m = n - 8
    assert m in (4, 9, 10, 11)
    base = [rows(x) for x in Path(seed).read_text().splitlines() if x and x[0] != '#']
    families = [[] for _ in range(15 if m == 4 else m)]
    for line in Path(planes).read_text().splitlines():
        j, rest = line.split(maxsplit=1)
        if int(j) < len(families):
            families[int(j)].append(rows(rest))
    spreads = []
    for line in Path(lines).read_text().splitlines():
        h, x, y, a, b = map(int, line.split())
        if h == (4 if m == 4 else 11) and max(x, y) < 1 << m:
            spreads.append([x, y, a, b])
    if m == 4:
        packed = lzma.compress(struct.pack('<4H', 1, 2, 4, 8))
    elif m == 9:
        block = bytearray()
        last = 0
        for line in Path(inner).read_text().splitlines():
            v = int.from_bytes(struct.pack('<4H', *rows(line)), 'little')
            block.extend(struct.pack('<Q', v ^ last))
            last = v
        packed = lzma.compress(block)
    else:
        packed = Path(inner).read_bytes()
    return dict(n=n, seed=base, planes=families, lines=spreads,
                inner=base64.b64encode(packed).decode('ascii'))


if __name__ == '__main__':
    print(json.dumps(encode(int(sys.argv[1]), *sys.argv[2:]), separators=(',', ':')))
