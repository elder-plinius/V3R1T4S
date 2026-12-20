"""Lossless text format: bit i-1 in a hexadecimal integer means point i is in the block."""
from pathlib import Path
import sys
import hashlib

def encode(block):
    return format(sum(1 << (int(i) - 1) for i in block.split()), '020x')

def decode(row):
    if len(row)!=20 or not all(c in '0123456789abcdef' for c in row):
        raise ValueError('bad row')
    n = int(row,16)
    if n.bit_count() != 24:
        raise ValueError('bad population')
    return ' '.join(str(i+1) for i in range(80) if n & (1<<i))

if __name__ == '__main__':
    f = Path(sys.argv[2])
    if sys.argv[1] == 'encode':
        for row in f.read_text().splitlines():
            encoded=encode(row)
            if decode(encoded) != row: raise ValueError('bad original row')
            print(encoded)
    elif sys.argv[1] == 'decode':
        data = ''.join(decode(row)+'\n' for row in f.read_text().splitlines()).encode('ascii')
        if hashlib.sha256(data).hexdigest()!=sys.argv[3]:
            raise ValueError('decoded certificate checksum mismatch')
        sys.stdout.buffer.write(data)
    else: raise ValueError('unknown action')
