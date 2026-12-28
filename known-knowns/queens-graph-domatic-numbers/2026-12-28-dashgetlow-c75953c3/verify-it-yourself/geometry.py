"""Check the submitted grid and enumerate all independent dominating teams of size at most seven."""
from itertools import combinations
from pathlib import Path
import sys
if not __debug__:
    raise SystemExit("Assertions must be enabled")
squares = range(169)
marks = {0, 12, 84, 156, 168}

def lines(p):
    r,c = divmod(p,13)
    return {('row',r),('col',c),('sum',r+c),('diff',r-c)}

def check_grid(path):
    rows = [list(map(int,s.split())) for s in Path(path).read_text().splitlines()]
    assert len(rows) == 13 and all(len(row) == 13 for row in rows)
    board = sum(rows,[])
    assert set(board) == set(range(21))
    sizes = []
    for k in range(21):
        team = [p for p in squares if board[p] == k]
        rays = set().union(*(lines(p) for p in team))
        assert len(rays) == 4*len(team), ('internal attack',k)
        assert all(rays & lines(p) for p in squares), ('missed square',k)
        sizes.append(len(team))
    assert sorted(sizes) == [8]*20+[9]
    print('169 squares, 21 independent dominating teams, 3380 external demands met',flush=True)

def census():
    # Coverage includes the occupied square. Two members may share no line.
    line_sets = list(map(lines,squares))
    neighborhood = [sum(1<<p for p in squares if line_sets[p] & ls) for ls in line_sets]
    all_cells = (1<<169)-1
    def members(mask):
        while mask:
            bit = mask & -mask
            yield bit.bit_length()-1
            mask -= bit
    population = getattr(int,'bit_count',lambda mask:bin(mask).count('1'))
    def search(team,missing,free):
        if missing == 0:
            yield tuple(sorted(team))
            return
        if len(team) == 6:
            # With one queen left, it must cover every remaining square.
            for p in members(missing):
                free &= neighborhood[p]
                if not free:
                    return
            for x in members(free):
                yield tuple(sorted(team+(x,)))
            return
        # Branch by the first eligible hitter of one uncovered square.
        choice = min((neighborhood[p] & free for p in members(missing)),key=population)
        for x in members(choice):
            free &= ~(1<<x)
            yield from search(team+(x,),missing & ~neighborhood[x],free & ~neighborhood[x])
    return sorted(search((),all_cells,all_cells))

def upper():
    teams = census()
    assert len(teams) == len(set(teams)) == 24
    for t in teams:
        assert len(t)==7 and len(marks.intersection(t))==1
        assert all(not lines(p)&lines(q) for p,q in combinations(t,2))
        assert all(any(lines(p)&lines(q) for q in t) for p in squares)
        # Additional tests for the two optional SAT encodings.
        assert all(p%2==0 for p in t)
        for axis in [0,1]:
            vacant = set(range(13))-{divmod(x,13)[axis] for x in t}
            assert len(vacant)==6 and len({i%2 for i in vacant})==1
    assert 8*22-len(marks) == 171 > len(squares)
    print('No teams below seven, 24 sevens, each hits exactly one of five marks')
    print('22 teams need at least 171 squares. Exact independent domatic number 21.')
    return teams

if __name__=='__main__':
    check_grid(sys.argv[1])
    upper()
