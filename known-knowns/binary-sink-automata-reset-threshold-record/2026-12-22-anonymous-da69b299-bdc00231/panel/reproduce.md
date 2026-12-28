context: hermes headless run (hermes -z)

# REPRODUCE panel verdict

rt_recomputed: 99
sink: state 11 (a[11] = b[11] = 11; it is the only state fixed by both letters)
reason: An exhaustive subset BFS from {0..16} (all 7173 reachable subsets explored, no sample) first hits a singleton at depth 99, confirmed by four independent programs; and 99 > ceil(289/4 + 34 - 9) = 98, while the best published binary-with-zero value at n = 17 is 97.25 (Ananichev-Vorel n^2/4+2n-9, Volkov list v4 item B1).

## Properties checked (all from the saved files)

- Complete binary DFA: n = 17, a and b total, every entry in 0..16. OK
- Sink: state 11 fixed by both letters (the only such state). OK
- Criterion domain: 17 <= n <= 30; n mod 12 = 5, not 4. OK
- Bar: ceil(n^2/4) + 2n - 9 = 73 + 34 - 9 = 98. OK
- Exact reset threshold > 98: rt = 99, strictly greater. OK
- Exceeds published values for n = 17 (B1, binary): 97.25 (n^2/4+2n-9), 94 (series [40]), 79.75 (series [44]). OK
- Two independent programs: Go (impl E, author) and Python BFS (impl B, author) agree at 99; the author's numpy impl A cannot run here (no numpy). My own checker (written before reading their code) agrees at 99, in three code paths (BFS, level-set DP, min-plus fixed point) plus a swapped-letter run.
- Witness: 99-letter word replays to a singleton (bit 11) and no proper prefix is a singleton, so the bound is attained. My witness is byte-identical to the Go checker's.
- Determinism: repeated runs give identical output hashes.
- object json sha256 matches the claim; the txt arrays match the json.

## Defects that do not change the verdict

- rt_exact.py imports numpy at module level, so the file as shipped cannot run in this environment; only rt_pure is exercisable.
- Its helper check_automaton hardcodes sink = n-1, so it rejects this valid object (sink 11). The Go checker does not have this limitation.

pass: true
