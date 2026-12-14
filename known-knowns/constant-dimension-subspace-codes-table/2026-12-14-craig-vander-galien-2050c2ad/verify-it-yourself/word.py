"""Decode any listed generator matrix without expanding the whole set."""
import base64
import json
import lzma
from pathlib import Path
import struct
import sys

POLY = [0, 0, 7, 11, 19, 37, 67, 131, 285, 529, 1033, 2053]


def blocks(c):
    m = c['n'] - 8
    for a in c['seed']:
        yield a, []
    for i, group in enumerate(c['planes']):
        for a in group:
            yield a, [i + 1 if m == 4 else 1 << i]
    for x, y, a, b in c['lines']:
        yield [a, b], [x, y]


def matrix(c, index):
    if index < 0:
        raise IndexError(index)
    m = c['n'] - 8
    for front, tail in blocks(c):
        pivots = [x & -x for x in tail]
        columns = [1 << i for i in range(m) if 1 << i not in pivots]
        choices = [columns] * (len(front) - 1)
        if m != 4:
            choices += [[x for x in columns if x > p] for p in pivots]
        size = 1 << sum(map(len, choices))
        if index >= size:
            index -= size
            continue
        out = front + [x << 8 for x in tail]
        free = []
        for allowed in choices:
            row = 0
            for x in allowed:
                if index & 1:
                    row |= 1 << columns.index(x)
                index >>= 1
            free.append(row)
        first = 0
        for u in reversed(free):
            first = (first ^ u) << 1
            if first >> len(columns):
                first ^= POLY[len(columns)]
        for i, u in enumerate([first] + free):
            out[i] ^= sum(x for j, x in enumerate(columns) if u >> j & 1) << 8
        return out
    raw = lzma.decompress(base64.b64decode(c['inner'], validate=True))
    if index >= len(raw) // 8:
        raise IndexError(index)
    value = 0
    for delta, in struct.iter_unpack('<Q', raw[:8*(index+1)]):
        value ^= delta
    return [x << 8 for x in struct.unpack('<4H', struct.pack('<Q', value))]


if __name__ == '__main__':
    code = json.loads(Path(sys.argv[1]).read_text())
    for arg in sys.argv[2:]:
        print(' '.join(format(x, '0%db' % code['n'])[::-1] for x in matrix(code, int(arg))))
