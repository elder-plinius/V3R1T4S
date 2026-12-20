# Reproduction of A389690(27)

The saved entry defines A389690 as “Length of the longest possible eventual period of the Sprague-Grundy value of a subtraction game where the largest element of the subtraction set is n.”

I wrote an independent C enumerator before reading either supplied implementation. It rebuilt the submitted object byte for byte. All 67,108,864 sets contribute to 1,590 distinct positive periods. Exactly one set has the maximum period of 10,400. Its lower mask is 43,603,410 and its moves are {2, 5, 7, 8, 9, 11, 13, 15, 17, 20, 21, 24, 26, 27}.

## Derivation

Bit d−1 of the lower mask controls membership of d for 1 ≤ d < n. Appending n produces each eligible set exactly once. At position t, the legal options have values g(t−d) for chosen d ≤ t. The least absent nonnegative integer is g(t), which is at most n. For each value my checker keeps a bitset of future positions forbidden to use it. Choosing value v at t sets exactly the bits t+d for v. Shifting each bitset down 32 positions after each block preserves all pending exclusions because the highest bit index is 31+27=58. The first free value is therefore the required mex, including at t=0.

Each complete n-symbol window determines its successor. The finite state sequence eventually cycles. A repeated window gives a period, and any shorter eventual symbol period would repeat a state sooner on the cycle. I compared anchors at window indices 0, 1, 3, 7, … against every later window through the next anchor. Eventually an anchor lies on the cycle and the interval covers a full return. The first return to any recurrent anchor gives the least period. A rolling suffix filters comparisons, with exact equality of all n symbols required. At small widths the suffix retains extra history, which repeats with the cycle after the transient. Keeping the full window rules out a shorter return.

## Cross-checks

A separate direct recurrence stored every full window. For the maximiser the first repeated window starts at zero-based indices 108 and 10,508. The preceding symbols differ. Searching the doubled cycle excluded every nontrivial rotation, including all 35 proper divisor shifts. The saved OEIS program and the supplied witness checker agreed for all ten logged witnesses.

The earlier maxima agree through 26, including 3,570, 3,680, 4,104 and 10,400 at 23–26. All 673 bins at 23 and all 1,316 bins at 26 match. Both earlier maximisers at 26 have period 10,400.

I regenerated the 400 seeded controls and matched each recorded onset and period. Both executables also passed the singleton runs, with best control 308. A deliberate swap at n=3 preserved the histogram and exposed exactly two mismatches. Repeated calls and rejection of invalid intervals behaved as specified.

I then called the two supplied period functions and my checker on each of the 134,217,727 masks across widths 1 through 27. There were zero per-set disagreements. All 27 rebuilt tables matched my first run exactly. The supplied window method uses one-hot nimbers, so zero padding contributes no moves and the lowest absent bit gives mex. The replay method schedules nimbers by future position, clearing each slot before reuse. No move reaches the next occurrence of its own slot because all moves are less than 32. Its suffix index only selects candidates. Both methods require exact full-window equality.

The first sweep began at ordinary priority when the low-priority request failed. I corrected the priority during that sweep. The entire three-way repeat ran at verified low priority, with checkpoints and a timeout. No cutoff was reached.

Both saved OEIS observations match the recorded digests. The entry, b-file and sole DATA edit among 36 revisions end at 22. The supplied record describes the Flammenkamp list as binary outcomes. This offline review verifies the saved numerical evidence. It cannot establish live publication status, authenticate outside sources or verify the history of authorship.

context: fresh native subagent
pass: true
