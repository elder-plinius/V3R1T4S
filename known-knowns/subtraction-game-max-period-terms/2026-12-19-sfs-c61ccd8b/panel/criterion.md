# CRITERION

context: fresh native subagent

confirmed_scope: Among all 67,108,864 subtraction sets with largest move 27, the maximum least eventual Sprague–Grundy period is 10,400, attained uniquely by {2, 5, 7, 8, 9, 11, 13, 15, 17, 20, 21, 24, 26, 27}.

**Verdict.** Full criterion for A389690(27). The correction route p1 does not apply.

## What the criterion counts

The alternatives in CLAIM.md concern different sequences. I read “later” within the chosen sequence and “filled” as publicly disclosed, since the criterion itself recognizes publication outside OEIS. The cited record gives A389690(23–26) as 3570, 3680, 4104 and 10400. I checked the two supplied earlier distributions against their recorded digests and reproduced the witness periods for all four rows.

The same maximum at 26 does not settle 27. Adding move 27 to the two earlier maximisers gave periods 10400 and 40. Even the preserved value establishes only a lower bound. The new upper bound must cover masks both with and without move 26. The result concerns a new term, with no claim of a larger numerical record.

## Exact computation and scope of evidence

1. My checker encoded the complete ordered history as a base-28 integer for n = 27. It subtracted reachable values from the possible nimbers and recorded states only after 27 actual values. The first repeat gave onset 108 and period 10400 for mask 43603410. Equality forces identical futures. Conversely any shorter eventual period would make the windows on this cycle repeat sooner.
2. I inspected both exhaustive programs. Each iterates the half-open interval of lower masks with 27 mandatory. The window program looks backward into duplicated one-hot history. Zero-filled slots contribute no move. Its first return to a saved state gives the same cycle length as the first repeated window, since a transient state cannot return and the checkpoint intervals double. The replay program propagates reachable nimbers forward into 32 slots, beyond the largest move. Its suffix only selects candidates for full byte comparison. The two use different transition and cycle algorithms. Their common comparison driver calls each on every label. The log covers all 256 consecutive checkpoints and ends with zero mismatches, equal histograms, 1590 bins and one maximiser. The deliberate swap preserved counts and exposed two mismatches. The offline verifier independently demands all counts from each executable against the object.
3. I checked every positive frequency for a necessary bound. No allowed move can be a multiple of the eventual period p, since a nimber cannot equal a reachable nimber. Thus p cannot divide 27, and at most 2 raised to the power 26 − floor(26/p) masks can have that period. The object passes and sums to 2^26. I also verified the entire period-two bin. Only 8192 odd-move sets qualify for consideration. I computed their SG values in parallel using one bit per game per nimber. After 192 terms, shifted full-window matches up to shift 54 certified cycles for all but seven games. A shift-two match on a cycle is decisive because period one is impossible. I resolved the seven remaining games by individual first repeats. The count was 6421.
4. The fixed 400 distinct controls reproduce both supplied tables, including onsets. The best score was 308. The singleton screen passes strictly. Comparing a selected maximum with ordinary draws provides no significance test. The exhaustive search supplies the upper bound.
5. Both sets of archived OEIS responses matched the receipt sizes and digests. Entry and b-file stop at 22. Revisions 36 through 1 have one DATA edit with those same terms. The later observation ended at 21:34:58 UTC on 2026-12-19. The specified older exclusions concern binary outcomes in A389689.

I used only this packet. The exhaustive evidence comes from source review and supplied results. I did not rerun either large sweep, independently establish authorship, or re-fetch public references. The dated publication finding cannot rule out later changes or unindexed work.

## Independent checks

Commands run from the packet root and their output follow.

```text
$ python3 -I -B ../panel/criterion-work/check.py
histogram 1590 67108864 10400 1
witness mask onset period 43603410 108 10400
controls and both tables 400 largest 308
period two eligible 8192 individual followups 7 confirmed 6421
logged progress intervals 256
PASS
$ python3 -I -B ../panel/criterion-work/records.py
prior histogram 23 bins 673 sets 4194304 max 3570 ties 1
prior histogram 26 bins 1316 sets 33554432 max 10400 ties 2
initial 2026-12-19T19:51:35+00:00 7 files verified, terms 1..22, revisions 36 DATA edits 1
current 2026-12-19T21:34:58+00:00 6 files verified, terms 1..22, revisions 36 DATA edits 1
witnesses 10 rows 23..27 [3570, 3680, 4104, 10400, 10400]
row 26 mask 10048978 with move 27 has onset and period (108, 10400)
row 26 mask 31281558 with move 27 has onset and period (84, 40)
PASS
```

pass: true
