from pathlib import Path
from itertools import combinations
from subprocess import run, DEVNULL
import sys
p=Path('../../claim')
sys.path.insert(0,str(p.resolve()))
from literal import check
from lines import evaluate
def render(s,n):
    return ''.join(' '.join(map(str,s[i:i+n]))+'\n' for i in range(0,len(s),n))
def expectbad(s,n,k):
    for f in (check,evaluate):
        try:f(s,n,k)
        except (ValueError,AssertionError):continue
        raise AssertionError('accepted bad input')
def same(s,n,k,expected):
    assert check(s,n,k)[0]==evaluate(s,n,k)==expected
same('0\n',1,1,(0,0))
same('0 1\n2 3\n',2,4,(0,0))
same('0 0\n1 2\n',2,3,(1,0))
# Nine singleton classes leave two non-neighbors of each corner and two
# non-neighbors of each non-corner edge in a three-by-three board.
def miss(n):
    return sum(1 for i in range(n*n) for j in range(n*n) if i//n!=j//n and i%n!=j%n and abs(i//n-j//n)!=abs(i%n-j%n))
same(render(list(range(9)),3),3,9,(0,miss(3)))
for invalid in ('00 1\n2 3\n','0 1 2 3\n','0 1\n2 4\n','0 1\n2 2\n','0 x\n2 3\n','-0 1\n2 3\n'):
    expectbad(invalid,2,4)
seed=list(map(int,(p/'candidates/half19.txt').read_text().split()))
seed[0]=seed[1]
s=render(seed,12)
assert check(s,12,19)[0]==evaluate(s,12,19) and check(s,12,19)[0][0]>0
Path('broken.txt').write_text(s)
assert run(['./definition','19','broken.txt'],stderr=DEVNULL).returncode!=0
print('small positives, attack, missed domination, malformed and altered board controls passed')
