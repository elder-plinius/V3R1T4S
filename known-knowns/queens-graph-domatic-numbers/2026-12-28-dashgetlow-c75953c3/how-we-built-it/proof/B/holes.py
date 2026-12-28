"""Independent B strengthening. Six vacant parallel ranks never have mixed parity."""
import sys
from pathlib import Path
k=int(sys.argv[1]);assert k==21 or k==22
p=Path('proof/B')
cuts=[]
# In the distinguished palette block columns begin at offset 25, rows at 63.
for start in [25,63]:
 for z in range(8192):
  if bin(z).count('1')==6 and z&0x1555 and z&0xaaa:
   cuts.append([169*k+76*(k-1)+start+i+1 for i in range(13) if z>>i&1])
f=(p/('%d.cnf'%k)).open()
header=f.readline().split()
with (p/('holes%d.cnf'%k)).open('x') as out:
 print(*header[:3],int(header[3])+len(cuts),file=out)
 for line in f:out.write(line)
 for cut in cuts:print(*cut,0,file=out)
print('B',k,len(cuts),int(header[3])+len(cuts))
