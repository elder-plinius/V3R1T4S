# How we found it (contributor text, unverified)

The brief: for binary automata with a sink, is the maximum reset threshold
really n^2/4 + O(n)? The published lower bound (Ananichev-Vorel) is
n^2/4 + 2n - 9; at n = 17 that is 98 and the recorded best was 97.

What failed first: exhaustive enumeration of the structured family at n = 16
stopped at n' = 7 of 12 under its time cap (no conclusion), and an early 2-opt
had a restore bug that let a sinkless object look like rt 100 (caught because
the criterion requires a sink and the object had none, then fixed).

What worked: a long anneal at n = 17 from a saved object (rt 88), with the sink
state held fixed, followed by a complete 2-opt over all single-transition pairs.
One seed reached a 17-state object with sink 11 and exact rt 99, verified by an
independent Go BFS with witness replay, a pure-Python BFS, a backward DP over
all 2^17 subsets, and a three-skeptic panel (reproduce, novelty, criterion).

Contributor text, unverified by the maintainers.
