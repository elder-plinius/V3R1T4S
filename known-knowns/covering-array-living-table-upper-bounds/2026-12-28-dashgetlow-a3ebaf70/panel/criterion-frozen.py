from pathlib import Path
from hashlib import sha256
from csv import DictReader
import re

for entry in Path('supplement.sha256').read_text().splitlines():
    digest, name = entry.split()
    assert sha256(Path(name).read_bytes()).hexdigest()==digest
d=Path('supplement')
rows=[]
for line in (d/'colbourn.txt').read_text().splitlines():
    w,n,kind=re.fullmatch(r'(\d+) (\d+) ([Ce])',line).groups()
    rows.append((int(w),int(n),kind))
assert len({k for k,n,c in rows})==len(rows)==89
assert rows==sorted(rows)
assert all(n>=729 for k,n,c in rows)
attestation=(d/'human.md').read_text().split("User's answer, verbatim")[1].splitlines()
seen=[(int(k),int(n)) for line in attestation if line.startswith('> ') for k,n in re.findall(r'(\d+) → (\d+)',line)]
assert seen==[(134,2169),(140,2185)]
official=[(k,n) for k,n,c in rows if c=='C']
assert all(p in official for p in seen)
with Path('claim/ca_table.csv').open(newline='') as f:
    archive=sorted((int(r['k']),int(r['N'])) for r in DictReader(f) if (r['t'],r['v'],r['snapshot_id'])==('3','9','colbourn-2024-11-ug'))
assert archive==official
print('official',len(official),'exactly matches archive. human observations',seen)
for k,n,kind in rows:
    if kind=='e':
        assert min(size for width,size in official if width>=k)==n
for types in ('C','e','Ce'):
    eligible=[(k,n) for k,n,c in rows if c in types and k>=102]
    least=min(n for k,n in eligible)
    print(types,'eligible',len(eligible),'minimum',least,'widths',[k for k,n in eligible if n==least])
    assert least==2169
