from pathlib import Path
import sys
a=['?']*121
p=Path(sys.argv[1]).read_text().splitlines()
assert len(p)==17
for i,row in enumerate(p):
 for j in map(int,row.split()):
  assert 0<=j<121 and a[j]=='?'
  a[j]=chr(65+i)
assert '?' not in a
for i in range(0,121,11):
 print(' '.join(a[i:i+11]))
