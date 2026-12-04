# How the object was built

The instance is the 3-uniform NAE hypergraph on positions `0..N-1` whose edges are
the homothets `{b, b+k, b+3k}` with `k >= 1` and `b + 3k <= N-1`.  It was written
in the `.hg` format read by `walk_hg.c` by this generator:

```python
def gen(N, path):
    cons = []
    for k in range(1, N):
        b = 0
        while b + 3 * k < N:
            cons.append((b, b + k, b + 3 * k))
            b += 1
    with open(path, 'w') as f:
        f.write(f'{N} {len(cons)} 3 4\n')
        for i in range(N):
            f.write(f'{i} 0 0 0\n')
        for c in cons:
            f.write(' '.join(map(str, c)) + '\n')
```

`walk_hg.c` is a weighted min-conflicts (breakout) walker: it keeps the count of
violated edges, flips a cell in a violated edge, and raises the weights of
still-violated edges when it reaches an unweighted local minimum.  For N=98 it was
run for 300 s on seeds 1..16; seven seeds found a colouring, and the object is the
seed-11 output.

```sh
cc -O3 -o walk_hg walk_hg.c
./walk_hg gallai98.hg 300 11 colouring_98.txt
```

`refute_gallai.py` is the one-hot CNF builder used for the forcing side (not needed
once N=98 was found to be satisfiable).  `PREREG.md` and `PREREG.v2.md` are the
run's frozen plans.
