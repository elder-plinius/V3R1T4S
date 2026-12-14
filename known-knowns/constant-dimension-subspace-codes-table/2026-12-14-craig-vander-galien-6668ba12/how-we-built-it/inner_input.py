"""Repack an archived text matrix list for encode.py (m = 9, 10, 11)."""
from pathlib import Path
import hashlib
import lzma
import struct
import sys

m = int(sys.argv[1])
name = Path('q2_n%d_d4_k4.txt.xz' % m)
expected = {
    9: 'fcd00b0958ffce5329292ba91c26a73c960465eb6e8b6c0c5514b71fe1209db2',
    10: '2cb4a43698db80a81fad15cb53acbda3bc1347aa65162e5becbc74c70bebcea1',
    11: '0f68cf7e2f77292526b05943c2672511761d04e5ceee067b91746962f47869a8',
}
if hashlib.sha256(name.read_bytes()).hexdigest() != expected[m]:
    raise ValueError('archive input digest')
if m == 9:
    Path('inside').write_bytes(lzma.decompress(name.read_bytes()))
else:
    delta = bytearray()
    last = 0
    with lzma.open(name, 'rb') as rows:
        for line in rows:
            b = struct.pack('<4H', *(int(x[::-1], 2) for x in line.split()))
            word = int.from_bytes(b, 'little')
            delta.extend(struct.pack('<Q', word ^ last))
            last = word
    Path('inside').write_bytes(lzma.compress(delta, preset=3))
