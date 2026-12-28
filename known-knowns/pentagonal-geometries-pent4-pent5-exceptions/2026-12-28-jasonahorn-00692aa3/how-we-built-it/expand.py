"""Recover the same incidence certificate from 11 neighbourhoods and four triangle-class seeds. No search."""
from pathlib import Path
import sys

def step(x,d):return x-x%3+(x+d)%3

def turn(t,d):return tuple(sorted(step(x,d) for x in t))

def expand(spec):
    rows=[tuple(map(int,z.split())) for z in spec.splitlines() if z and not z.startswith('#')]
    if len(rows)!=43:raise ValueError('expected exactly 43 records')
    if not all(len(t)==(4 if i<11 else 3) and len(t)==len(set(t)) and min(t)>=0 and max(t)<33 for i,t in enumerate(rows)):raise ValueError('bad seed')
    result=[turn(t,d) for t in rows[:11] for d in range(3)]
    result.extend([(37,38,39,40),(33,34,35,36)])
    for h in range(2):
        for t in rows[11+5*h:16+5*h]:
            for d in range(1 if turn(t,1)==t else 3): result.append((*turn(t,d),33+h))
    for h in range(2):
        for d in range(3):
            for t in rows[21+11*h:32+11*h]:result.append((*turn(t,d),35+3*h+d))
    if len(result)!=123:raise ValueError('line count')
    return ''.join(' '.join(map(str,t))+'\n' for t in result)
if __name__=='__main__':
    sys.stdout.write(expand(Path(sys.argv[1]).read_text(encoding='ascii')))
