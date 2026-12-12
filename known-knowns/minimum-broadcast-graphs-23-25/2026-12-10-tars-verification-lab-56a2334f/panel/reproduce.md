# REPRODUCE — independent skeptic report (bcast_n25_e39)
context: knowledgeWork subagent

Scope: I read only `claim/`. All paths below are relative to `claim/`.

## Definition used (quoted from the brief)
"Telephone model: in each round, every informed vertex may call at most one uninformed neighbour along an edge, and each vertex is called at most once."
I also applied the stricter CLAIM.md convention: the caller must be informed at the start of the round, the callee must be uninformed, and each vertex takes part in at most one call per round.

## Own checker (written before reading tools/ or search/ code)
Saved next to this report as `reproduce_mycheck.py`. It uses only the standard library and no randomness. It checks:
- n == 25.
- Every edge is a pair of ints in range, with no loops and no duplicate (unordered) edges. len(edges) == number of unique edges == 39.
- The schedule keys are exactly "0".."24", and each source has its own schedule.
- Each schedule has at most 5 rounds.
- In every round: the caller was informed at the start of the round, the callee is not yet informed and not called twice, the call uses a graph edge, no vertex calls twice, and no vertex both calls and is called.
- The final informed set is all 25 vertices for every source.

## Results
- `object/bcast_n25_e39.json` (sha256 56a2334f6dac5d1db5ea4fc1faf4152784e0d8cf5477f5bd9b2a28d9f061a52c): **PASS**. n=25, 39 distinct simple edges, degree sequence 3^22 4^3 (matches CLAIM.md). All 25 sources have valid schedules of at most 5 rounds that inform all 25 vertices. This is an exhaustive check of every source, not a sample.
- Checker sensitivity (mutations of the object), all correctly rejected: a deleted schedule (source 7), a duplicate edge, an added loop, a dropped final call, a 6th round, a call moved one round earlier, and source 0 given source 1's schedule. `calibration/test_neg_C16.json` is also rejected.
- Author checkers (run after mine): `tools/check_bcast.py object/bcast_n25_e39.json 39` gives `PASS edges=39 n=25 rounds=5`. `tools/check2.py` gives `PASS2 n=25 edges=39 rounds=5 sources=25`. They agree with my checker.
- `search/cert_ls_25_39_6.json` is byte-identical to the object.
- Re-find: `search/ls.py 25 "4:3,3:22" 6 300` (python-sat 1.9.dev27 in a fresh venv, 5-min timeout) succeeded at it=1820 in 73 s. The certificate it produced has sha256 56a2334f…a52c, byte-identical to the object. The cur/best trajectory matches `search/rerun_seed6.jsonl` line for line; only wall-clock seconds differ. The result is deterministic, and the re-derived certificate also passes my checker.

## Notes / caveats (do not affect pass)
- The search loop is stopped by wall time. It is deterministic only if it reaches it=1820 within the time limit, which it did here with margin.
- I did not check the benchmark (B(25) <= 40 published, lower bound 38) or the novelty claim. That is outside the REPRODUCE scope. The object itself fully supports B(25) <= 39.

pass: true
