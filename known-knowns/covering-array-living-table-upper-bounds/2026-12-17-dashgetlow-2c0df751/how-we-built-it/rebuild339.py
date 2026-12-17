"""Construct 339 rows from six schedules in the 5-symbol field. No matrix input.
Usage: python3 rebuild339.py > rebuilt.txt
Point numbering and the 37 output columns are zero based.
"""
from itertools import product

schedule = [
    "44041323421203442301210341203210013231200132012300000000000000000000",
    "23024134233104232104243011021320301202310123102300000000000000000000",
    "44021343243410243210314021201320021312031032102300000000000000000000",
    "03031243243401214203123040210300003000300000330310011044000040014441",
    "01032414232013423041301242100100101000001010010010010020001020000201",
    "04023142432401334201431202100400004000004000440411010000000110000000",
]
S = [list(map(int, row)) for row in schedule]
assert all(len(p) == 68 for p in S)
F = range(5)
V = list(product(F, repeat=3))
w = (1, 1, 4)

def dot(x, y):
    return sum(a*b for a,b in zip(x,y)) % 5

def multiply(x, y):
    # Coefficients in increasing order modulo X^3 + X + 1.
    a,b,c = x
    d,e,f = y
    return ((a*d-b*f-c*e) % 5, (a*e+b*d-b*f-c*e-c*f) % 5,
            (a*f+b*e+c*d-c*f) % 5)

def complete(mapping):
    free = iter(sorted(set(F)-set(mapping.values())))
    ans = [mapping[t] if t in mapping else next(free) for t in F]
    assert sorted(ans) == list(F)
    return ans

# Choose the representatives before normalizing the first block alone.
points = sorted([x for x in V[1:] if next(y for y in x if y) == 1],
                key=lambda x: x[2] != 0)
P = [x if not x[2] else tuple(t*pow(x[2],-1,5) % 5 for t in x)
     for x in points]
Q = [next(y for y in V if multiply(x,y) == (1,0,0)) for x in points]
special = {j for j in range(6,31) if dot(w,Q[j]) == 0}
assert special == {7,12,25,26}

# The schedules give inverse images at inputs 0 and w, the five values
# on the original line, three shifts, then three five-symbol permutations.
for x in V[4:]:
    values = [dot(x,p) for p in P]
    for i,s in enumerate(S):
        values[i] = s[2 + values[i]]
    print(*values, *values[:6])

# Each supplement maps its indicated raw input to symbol zero.
supplement = {6:3, 7:1, 12:3, 20:1, 23:2, 25:4, 26:1, 28:2}
maps = []
for i,p in enumerate(Q):
    if i < 6:
        m = {0:S[i][0], dot(w,p):S[i][1]}
    else:
        m = {0:4, dot(w,p):4 if i in special else 3}
        if i in supplement:
            m[supplement[i]] = 0
    maps.append(complete(m))
for x in V:
    if x not in [(0,0,0), w]:
        values = [m[dot(x,p)] for m,p in zip(maps,Q)]
        print(*values, *((z+1) % 5 for z in values[:6]))

def emit(t, trade, left, right):
    middle = [7-t if trade and j in special else t for j in range(6,31)]
    print(*left, *middle, *right)

for h,t,y in product(range(3),F,F):
    left, right = [], []
    for i,s in enumerate(S):
        pos = t if i == h else (y + (i - int(i>h))*t) % 5
        z = s[10+5*h+pos]
        left.append(z)
        right.append((z+s[7+h]) % 5)
    emit(t, h == 0 and t >= 3, left, right)

# Schedule positions 25..27 reorder the shared inputs, 28..47 select
# grid positions or free left symbols, and 48..67 give free right symbols.
for t,j in product(F,range(4)):
    left, right = [], []
    for i,s in enumerate(S):
        n = s[28+4*t+j]
        if i >= 3:
            left.append(n)
            right.append(s[48+4*t+j])
            continue
        if t < 3:
            pos = n + int(n >= t)
        elif i == 0:
            pos = 7-t if n == 0 else s[24+n]
        else:
            pos = 7-t if n == 3 else s[25+n]
        z = s[10+5*i+pos]
        left.append(z)
        right.append((z+s[7+i]) % 5)
    emit(t, j < 2 and t >= 3, left, right)
