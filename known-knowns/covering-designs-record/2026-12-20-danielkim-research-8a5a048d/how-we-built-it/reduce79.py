"""Construct the 79-point, block size 24, strength 7 design from blocks.txt."""
from itertools import combinations
from pathlib import Path
from design import sections, split

def read(name):
    return [tuple(map(int,line.split())) for line in Path(name).read_text().splitlines()]

def check(ok):
    if not ok:
        raise ValueError("Certificate check failed")

local = read('local31.txt')
check(len(local)==24 and all(len(set(b))==len(b)==24 and min(b)>0 and max(b)<=31 for b in local))
for X,rows in [(set(range(1,16)),local[:13]),(set(range(16,32)),local[13:])]:
    check(all(set(range(1,32))-X <= set(b) for b in rows))
    check(all(any(set(T)<=set(b) for b in rows) for T in combinations(X,3)))

original = set(read('blocks.txt'))
check(len(original)==36690)
replace = [s for s in sections() if len(s)==32 and 80 in s]
check(len(replace)==280)
replacement = set()
for s in replace:
    for row in split(s):
        original.remove(row)
    for b in local:
        replacement.add(tuple(s[i-1] for i in b))
check(len(replacement)==280*24)
for row in original:
    b = set(row)-{80}
    if len(b)==23:
        b.add(min(set(range(1,80))-b))
    replacement.add(tuple(sorted(b)))
check(len(replacement)==35570)
Path('blocks79.txt').write_text(''.join(' '.join(map(str,row))+'\n' for row in sorted(replacement)))
print("PASS local coverings and reconstruction of",len(replacement),"blocks")
