# Novelty review for A389690(27)

context: fresh native subagent

**Scope.** I found no earlier determination of the maximum least eventual Sprague–Grundy period for largest move 27. The claim settles an upper bound, uniqueness and a complete distribution over 67,108,864 sets. The value 10,400 is already obtainable as a lower bound by a one-move edit. I would reject any claim of a new witness record or an increase over move 26.

## Primary record

On 2026-12-19 I made one unauthenticated GET per URL, with no retries or redirects. All six returned HTTP 200 and the requested data. No interstitial or access denial occurred. The observation times below are UTC completion times.

| Time | Public URL | Observation |
| --- | --- | --- |
| 21:48:35 | https://oeis.org/A389690 | Offset 1, 22 terms, a(22) = 4464 |
| 21:48:36 | https://oeis.org/A389690/b389690.txt | Consecutive rows 1–22 ending in 22 4464, synthesised from the entry |
| 21:48:36 | https://oeis.org/history?seq=A389690 | Revisions 36–27, no DATA change |
| 21:48:36 | https://oeis.org/history?seq=A389690&start=10 | Revisions 26–17, no DATA change |
| 21:48:37 | https://oeis.org/history?seq=A389690&start=20 | Revisions 16–7, no DATA change |
| 21:48:38 | https://oeis.org/history?seq=A389690&start=30 | Revisions 6–1, only DATA change at revision 2, same 22 values |

I checked pagination, consecutive revision numbers, the data and references to the target. No a(27) appeared. The receipts and digests are in [status.ndjson](novelty-work/status.ndjson).

## Earlier work and neighbouring cells

I searched the public [trophy list](https://github.com/elder-plinius/V3R1T4S/blob/f74d96a764569e8c1b6c59984784c593bca07cc4/TROPHY_CASE.md) and the [known results](https://github.com/elder-plinius/V3R1T4S/tree/f74d96a764569e8c1b6c59984784c593bca07cc4/known-knowns/subtraction-game-max-period-terms). The complete tree had 11,284 files under known-knowns. The relevant directory held only the move-23 object. No trophy matched. I searched open and closed PRs separately, including comments, and cross-checked the sequence ID, quarry ID and game name.

- [#699](https://github.com/elder-plinius/V3R1T4S/pull/699) proposed the problem. [#781](https://github.com/elder-plinius/V3R1T4S/pull/781) gives 3570 for 23 and discloses 3680 and 4104 for 24 and 25. [#859](https://github.com/elder-plinius/V3R1T4S/pull/859) reports reproducing those values.
- [Draft #1515](https://github.com/elder-plinius/V3R1T4S/pull/1515), public at 19:35:31 UTC on December 19, gives 10,400 for 26, attained twice. I counted it as prior work. Both downloaded objects match the supplied comparison files byte for byte.
- [The 1997 dissertation](https://wwwhomes.uni-bielefeld.de/~achim/diss.ps.gz), printed pages 40–41 and 61, concerns win/loss records. I recomputed both sequences for its eight sets with largest move 26–28. At 27 the three periods were 1276, 1892 and 1937 in both modes. Binary onset was zero, while Grundy onsets were 501, 36 and 98. These records supply no Grundy maximum. See [checks](novelty-work/history-check.txt) and [issue #780](https://github.com/elder-plinius/V3R1T4S/issues/780). I found no exact neighbouring Grundy row for 28.

## Can a trivial edit supply the claim?

[The reproduction note](../claim/REPRODUCE.md) credits #1515. I compared the public implementations and found small width and guard changes. I give no credit for a new algorithm. I used an independent recurrence with exact window comparisons. After adding 27 to the first published maximiser, the nimbers first differed at heap 38 and the onset moved from 79 to 108. The period remained 10,400. Adding 27 to the second changed its period from 10,400 to 40. Thus the old period alone cannot determine even one new bucket assignment.

I also checked [2,891 distinct edited sets](novelty-work/edit-screen.txt) from 11 published examples. I kept moves below 27, optionally reflected them by d ↦ 27−d, allowed one deletion and one insertion, and included 27. The unique best edit produced precisely the claimed witness. This establishes only existence. The earlier histogram loses 73 periods, gains 347 and changes 1,197 shared counts in the new object. I found no valid propagation, symmetry, restriction or combination that establishes the upper bound or the counts. Running a wider exhaustive search requires evaluating the new domain. The strict advance is from a lower bound to an exact answer for this cell.

## Coverage and limits

I searched [literature](novelty-work/literature.md) and public code from 2024-12-19 through 2026-12-19. Examples include [fixed-base extensions](https://arxiv.org/abs/2611.31336), [two other families](https://arxiv.org/abs/2611.28065) and [five-move records](https://github.com/karthiksrikumar/Exponential-Periods-in-Finite-Subtraction-Games/blob/5aff770bff04ac742df31e17f5fda0deecbfac04/sts%20material/data/five_move_records.csv). None covers every move set at 27.

I searched public repository metadata, READMEs, trees, issues and commit messages. The main repository and proposal repository had no releases. Across 25 more repositories I checked 12 releases listing 34 assets and screened text and source content from [14 of those assets](novelty-work/assets.ndjson). I did not inspect the contents of PDFs or executable binaries. One peripheral README was missing. A broad repository query reported 40 results but returned 39 distinct listings in two searches. Index coverage is incomplete. I found no directive targeting the reviewer in the material inspected. I treated reproduction commands as data and ran only my own checks.

[Public read log](novelty-work/public-reads.ndjson) · [Coverage](novelty-work/evidence.txt) · [Independent comparisons](novelty-work/audit.txt). I did not rerun the full enumeration. This judgment addresses novelty only.

pass: true
