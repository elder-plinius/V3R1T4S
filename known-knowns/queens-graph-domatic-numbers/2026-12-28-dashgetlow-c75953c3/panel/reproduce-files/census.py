from board import *
from itertools import combinations
raw=[tuple(map(int,line.split())) for line in Path('teams.txt').read_text().splitlines()]
assert raw==sorted(set(raw))
M={0,12,84,156,168}
for k in range(1,8):
    sets=[x for x in raw if len(x)==k]
    print(k,len(sets))
    packed=b''.join(bytes(x) for x in sets)
    assert (claim/f'data/n13-k{k}.bin').read_bytes()==packed
    if k==7: assert (claim/'data/pivot-13-7.bin').read_bytes()==packed
for team in raw:
    assert len(team)==len(set(team))==7 and M.intersection(team)
    assert all(not closed(pos[a],pos[b]) for a,b in combinations(team,2))
    assert all(any(closed(pos[a],b) for a in team) for b in pos)
    # Test direct specialization on every actual small team.
    assert all(x%2==0 for x in team)
    holes=[set(range(13))-{pos[a][axis] for a in team} for axis in range(2)]
    assert all(len(h)==6 and len({i%2 for i in h})==1 for h in holes)
    print(team, sorted(M.intersection(team)), [sorted(h) for h in holes])
print('weight upper bound',174//8)
