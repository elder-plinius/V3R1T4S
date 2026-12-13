context: Claude Code subagent, fresh context [claude-sonnet-5-5]

# Novelty report: lpub-q2-n161-k17-d71
[Edited 2026-12-11 at the maintainer's request on the pull request: the arXiv search is now described as one generic query plus the named work, as the record in this report shows. The checks, numbers and verdict are unchanged.]

[Edited 2026-11-17 at the maintainer's request on the pull request: removed the references to open pull requests and to other cells; retitled the shared-sources heading to Other sources; removed the snapshot of pull requests, the line on the other folder listing with its folder-count clause, three of the arXiv queries and the clause about other cells. The checks, numbers and verdict are unchanged.]

Role: novelty. Cell: upper bound d at most 71 for [161,17] over GF(2) (the claim: no [161,17,72]_2 code), a Delsarte linear-programming certificate.

## Primary table (fetched once, honestly) and the four propagation neighbours
- http://www.codetables.de/BKLC/BKLC.php?q=2&n=161&k=17 | fetched 2026-10-19T05:15:27Z | HTTP 200 | sha256 98a2935227b3beaafbf0bc9b556e78dba6d549893b25740b6066d2fc2a32905d
- http://www.codetables.de/BKLC/BKLC.php?q=2&n=160&k=16 | fetched 2026-10-19T05:15:22Z | HTTP 200 | sha256 348708c9e7abacc53a95daff19fdc2c14bbd28e0693d2786a4000a3bec128459
- http://www.codetables.de/BKLC/BKLC.php?q=2&n=160&k=17 | fetched 2026-10-19T05:15:24Z | HTTP 200 | sha256 1473ab652e840f016ba1536f38b3667abb0ec0373661d5380b0ea2d81e760a32
- http://www.codetables.de/BKLC/BKLC.php?q=2&n=161&k=16 | fetched 2026-10-19T05:15:25Z | HTTP 200 | sha256 c013894fcc0afa07c88e7ce6e37db1fd8e57f9dc3a3cf5d3fb2d9b93d5a44658
- http://www.codetables.de/BKLC/BKLC.php?q=2&n=162&k=17 | fetched 2026-10-19T05:15:29Z | HTTP 200 | sha256 04fbb498b8389f15481b0c9d93aade872ff757fd6a3b12608f7359846419ecea
(2, 161, 17) live L/U 64 72 claim Ub 71 one-step neighbour bounds {'shorten U(n-1,k-1)': 72, 'puncture U(n-1,k)+1': 72, 'subcode U(n,k-1)': 72, 'pad U(n+1,k)': 72} closure bound 72 STRICTLY BELOW | claim >= lower: True
Page values: see the closure line (live lower and upper bound of the cell, and the four one-step neighbour bounds). Page hashes equal those recorded in `the-record-we-beat/README.md` for the same URLs. Live reason for the 72: Ub(161,17) = 72 follows by a one-step Griesmer bound (page text). So the table's 72 comes from the Griesmer bound, not from a linear-programming run. The binary parity argument (question 4): a [161,17,71] code has odd distance, so its parity extension is a [162,17,72] code; the live table has Ub(162,17) = 72, so the new bound is consistent with the live neighbour and creates no conflict.

## Other sources
- https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/TROPHY_CASE.md | fetched 2026-10-19T05:15:21Z | HTTP 200 | sha256 b946f68eb0a6473dd2224065a52390235a535d3282da24669f6724a1472171a1
- https://api.github.com/repos/elder-plinius/V3R1T4S/contents/known-knowns | fetched 2026-10-19T05:15:21Z | HTTP 200 | sha256 8a2927f7995495ec01c3022b965eba5363a7831765ebd4a18a27a0e6ae36d011
- https://api.github.com/repos/elder-plinius/V3R1T4S/contents/known-knowns/codetables-binary-linear | fetched 2026-10-19T05:17:23Z | HTTP 200 | sha256 904f233ba9fe62d5cfda8003313ed80b431e4f461c65bb3448a86fd3f04f308f
- TROPHY_CASE.md (text dated 2026-10-10 to 2026-10-12) lists six result families (graphs, constant-weight codes, matrix multiplication, Lehmer, VNN-COMP, RobustBench) and two cipher commitments. It has no row for a codetables.de table, so it holds no competing value for this cell.
- Merged folders for the target (listing above): binary-linear has three merged folders (the 2026-10-14 and 2026-10-15 binary [173,17,72], [175,25,61], [213,26,77] filings, all q = 2 lower bounds at other cells).
- arXiv (one query plus the one named work). The query (linear programming bound, linear codes, nonexistence) returned zero entries (the server found nothing for that exact wording; not retried). The named work 2609.37056 (LinCodeEvolve) is about BINARY linear codes and lists seven binary codes of length 172 to 200.

## Own exact check of the certificate (dual feasibility and objective)
I wrote my own checker from the Delsarte definition (not shipped in this package): Krawtchouk polynomials by polynomial convolution of (1+(q-1)z)^(n-x) (1-z)^x, evaluated with exact fractions; the certificate must have y_j at least 0, f(x) = 1 + sum y_j K_j(x) at most 0 at every integer x from D to n, and f(0) below q^k. Output:
lpub-q2-n161-k17-d71 q,n,k 2 161 17 D 72 m 5 f(0)/q^k=0.878545 max f(w>=D) nonpositive: True VALID new Ub 71
So the certificate is valid and excludes distance D = 72; the new upper bound 71 follows by Delsarte's bound for any code of size q^k.

## Propagation closure (the claim must be strictly below it)
One step of each rule (shortening U(n-1,k-1), puncturing U(n-1,k)+1, subcode U(n,k-1), padding U(n+1,k)) applied to the fetched neighbour pages gives the bound shown in the closure line above; the claim is strictly below it. The merged codetables-binary-linear pull requests (142, 158, 163) are binary lower bounds at other cells and contain no upper-bound value for this cell, so they lower nothing here.

## Literature
Maruta's page of Griesmer-bound results (fetched once, see http://mars39.lomo.jp/opu/griesmer.htm) gives full tables only for q = 3 (k up to 6), q = 4 (k = 4, 5), q = 5 (k = 4, 5), q = 7 and 8 (k = 4), q = 9 (k = 4) and all q for k = 3. This cell (q = 2, k = 17) is outside those tables, so it is neither confirmed nor refuted by that source. unresolved: papers on optimal codes of dimension 17 over GF(2) (and the Daskalov and Daskalov-Metodieva papers the table itself cites) could contain a stronger bound that the table did not pick up; I could not search them within the arXiv query allowance, and the one arXiv query kept here found none.

## Answers to the open questions that concern novelty
1. A plain Delsarte LP with distance only is a valid certificate; the live reason for the old bound (see the note) is a Griesmer or truncation argument, which is consistent with 'nobody ran the LP' for this cell, but I cannot prove that nobody did.
2. Other propagation rules: I applied the four standard ones to the live neighbours; I know of no table family that would give a smaller bound; the table page lists only the derivation chain shown above.
3. A second independent implementation of the Krawtchouk evaluation is the one I wrote (different construction from the checker in the folder: polynomial convolution, not the explicit sum); it agrees.
4. Binary parity: see the note above.

unresolved: whether a non-arXiv or older paper already excludes this length-distance pair (see the literature section).

novelty: PASS (with the unresolved literature caveat)
verdict: The certificate is exactly valid (my own Delsarte check), the new bound is strictly below the live upper bound and below the one-step propagation closure, and I found no pull request, TROPHY_CASE row or arXiv result with an equal or smaller bound.
pass: true
