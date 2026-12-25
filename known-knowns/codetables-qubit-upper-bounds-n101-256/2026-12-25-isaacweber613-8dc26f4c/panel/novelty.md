# VERDICT (novelty skeptic)

context: subagent (fresh context, claim copy only)

## Live primary record

- URL: https://codetables.de/QECC.php?q=4&n=189&k=1
- Fetched once with curl, User-Agent V3R1T4S, no retries: 2026-12-23T15:58:19Z to 2026-12-23T15:58:21Z UTC.
- Result: HTTP 200, 1523 bytes; page states lower bound 37 and upper bound 63 for [[189,1]], last changed 10.06.2026.
- SHA-256 of live page e71e5b3b29df202e1a0243231cc8c18b22580ce4494ceb898dcc38dfe1367283 matches the saved claim-time page data/QECC_q4_n189_k1_claimtime.html byte-for-byte.

## Comparator and propagation check

- Claimed upper bound 61 is strictly below live upper bound 63, a reduction of 2.
- Reproduced claim closure with check/parse_table.py and check/propagate.py: live closure at (189,1) is 63 (33152 cells parsed).
- With data/accepted_overrides.json, closure at (189,1) is 63.
- data/hexagon_grassl_updates_v2.csv has 1355 rows; no row has n=189, k=1, and no accepted override has cell 189,1. Adding all 1355 Hexagon d_upper_new values to the overrides, closure at (189,1) remains 63.
- Nearest comparator entries: (188,2) new upper 62 and (190,1) live upper 63. Through R3 and R2 these yield 62+1 = 63 and 63, so 61 is not implied by any proven update chain. No saved row or closure gives <=61.

## Certificates and prior claims

- Both independent exact checkers verify object/cert_189_1_63_sh.json and object/cert_189_1_62_sh.json with exit 0: shadow-LP Farkas certificates at d=63 and d=62. Infeasibility at d=62 rules out distance >=62 and gives upper bound <=61, while the claim reports d=61 feasible in the LP.
- Read-only web and GitHub searches found no newer upper-bound claim for [[189,1]] or codetables qubit upper-bound package naming this cell. GitHub issue/PR search in elder-plinius/V3R1T4S for "189,1" returned total_count 0 (covers open and closed). Web results for [[189,1]] concern only lower-bound [[189,1,9]] transversal constructions, not an upper bound.
- Claim record states none of the 68 accepted known-knowns packages and none of the 597 open PRs in the snapshot claims this cell, and no TROPHY_CASE.md row exists for codetables-qubit upper bounds.

## Conclusion

The claimed bound 61 is a strict, non-tied, non-propagation-implied improvement over the live upper bound 63 for [[189,1]], with no newer competing claim found. Novelty passes.

pass: true
