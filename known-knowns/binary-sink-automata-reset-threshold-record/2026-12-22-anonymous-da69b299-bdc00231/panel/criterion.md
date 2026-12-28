context: hermes headless run (hermes -z)
confirmed_scope: At n = 17 the explicit complete binary DFA in object_n17_rt99.json has a sink (state 11) fixed by both letters, is synchronizing, and has exact reset threshold 99, strictly above ceil(n^2/4 + 2n - 9) = 98, confirmed by two independent programs.
reason: n=17 is in [17,30], 17 mod 12 = 5 (not 4), all transitions in range with a[11]=b[11]=11; SHA-256 of the object matches the claim; Go checker (go1.25.5) and my own independent frozenset BFS both returned rt=99 with a 99-letter witness ending in {11}; 99 > 98 and > 97/94 (known n=17 values from the A-V tail construction and Martyugin's series). Volkov's list v4 (B1, read directly) gives no per-n table contradicting this.
pass: true
