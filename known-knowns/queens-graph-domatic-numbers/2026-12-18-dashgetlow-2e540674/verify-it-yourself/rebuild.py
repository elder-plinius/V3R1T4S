"""Reconstruct q19 without search or an input board. Cell 12*r+c, origin zero."""
import sys,hashlib
from pathlib import Path
seeds=[
(0,4,[15,41,71,93,115,120,133]),
(4,4,[14,22,40,70,84,114,140]),
(8,4,[21,43,61,67,89,113,135,143]),
(12,4,[32,45,60,66,91,95,123,134]),
(16,1,[2,35,42,63,80,101,108,141]),
(17,2,[19,26,44,58,85,99,117,124])]
def turn(x):
    r,c=divmod(x,12)
    return 12*c+11-r
board=[None]*144
for first,n,seed in seeds:
    a=set(seed)
    for j in range(n):
        for v in a:
            if board[v]!=None:raise ValueError('overlap')
            board[v]=first+j
        a={turn(x) for x in a}
    if a!=set(seed):raise ValueError('period')
if None in board:raise ValueError('gap')
raw=''.join(' '.join(map(str,board[r:r+12]))+'\n' for r in range(0,144,12)).encode()
if len(sys.argv)==1:sys.stdout.buffer.write(raw)
elif raw==Path(sys.argv[1]).read_bytes():print('PASS six seeds',hashlib.sha256(raw).hexdigest())
else:raise ValueError('different board')
