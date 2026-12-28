"""CLAIM.md: "For a partition: check it covers each square exactly once; for each class, check every square is in the class or shares a row, column or diagonal with a class member (for tdom, every square including members must be attacked by a different member; for idom, no two members attack each other)." """
from pathlib import Path
from collections import Counter
from itertools import product
claim=Path('../../claim')
pos=list(product(range(13), repeat=2))
def closed(p,q):
    dr,dc=map(lambda a,b: abs(a-b),p,q)
    return not dr*dc or dr==dc
def check(grid):
    assert len(grid)==13 and all(len(row)==13 for row in grid)
    board={p:grid[p[0]][p[1]] for p in pos}
    assert set(board.values())==set(range(21))
    counts=[]
    for label in range(21):
        members=[p for p in pos if board[p]==label]
        counts.append(len(members))
        for p in pos:
            total=sum(closed(p,q) for q in members)
            assert total and (p not in members or total==1), (label,p,total)
    return counts
def load(path):
    return [list(map(int,line.split())) for line in path.read_text().splitlines()]
if __name__=='__main__':
    for path in [claim/'candidates/quarter.txt',*sorted((claim/'proof').rglob('*decoded.txt'))]:
        print(path,check(load(path)))
