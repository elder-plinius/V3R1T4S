# How we found it

*Contributor text, unverified*

HEURISTIC. The published sequence ended before several values already disclosed in pull requests. Looking at the earlier filings moved the question to largest move 27. The new domain has twice as many subtraction sets as the one at 26. It was small enough to count directly.

The two implementations started from the distinct programs in [draft #1515](https://github.com/elder-plinius/V3R1T4S/pull/1515). One looks back at the previous nimbers. The other tells future heaps which values they cannot use. They find cycles in different ways and compare complete states before accepting a repeat.

Two checks mattered. A short repeated suffix could give period 1 even for a game whose period is 54. Separately, a scratch table in the earlier replay program used the mask itself to mark a new game. A second call with the same mask could read stale positions. The public enumeration visited each mask once per instance. This version uses a fresh generation on each call. [The repeat test](how-we-built-it/repeat.cpp) checks that change.

The two new distributions agreed. We then reran the programs together to compare every assignment. Before trusting that comparison we exchanged two labels in a small example. Both frequencies stayed correct and two wrong answers were detected.

The winning set is an easy edit of an earlier one. Its repeating part starts later, and the period stays the same. The difficult part was excluding a longer period and finding how many other sets tie. See the [dated comparison](the-record-we-beat/RECORD.md) and [independent reviews](panel/gate.md).
