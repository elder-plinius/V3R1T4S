"""Validate the plane references printed in THEOREM.md, not a second copy of them."""
from pathlib import Path
import re
text=Path('THEOREM.md').read_text()
t,w=[s.split('~~~')[0].strip().splitlines() for s in text.split('~~~text')[1:]]
a=[row.split()[2:] for row in t[1:]]
assert len(a)==11 and all(len(row)==7 for row in a) and a[10]==list('0000000')
for h,p in enumerate([0,1,2,3,4,0,1]):
    for r,row in enumerate(a):
        assert row[h] in ('-' if r//2==p else '01')
checks=0
for r,line in enumerate(w):
    j,*digits=line.split()
    assert int(j)==r and len(digits)==10-r
    for s,p in enumerate(digits,r+1):
        assert len(p)==2
        for d,h in enumerate(map(int,p)):
            x,y=a[r][h],a[s][h]
            assert '-' not in (x,y) and (x!=y)==d
            checks+=1
assert checks==110
chords=re.findall(r'\d{4}',text.split('the witness planes in order')[1].split('for pairs')[0])
assert len(chords)==5
for i,nums in enumerate(chords):
    for bits,h in enumerate(map(int,nums)):
        assert a[2*i][h]+a[2*i+1][h]==format(bits,'02b')
print('THEOREM.md verified directly: 11 rows, 7 columns, all inactive positions, 55 equal and 55 unequal witnesses, 20 matched-pair witnesses.')
