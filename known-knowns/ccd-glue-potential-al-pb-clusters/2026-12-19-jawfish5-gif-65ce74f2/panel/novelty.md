# NOVELTY check: glue lead Pb_120 and glue aluminium Al_123, Al_104, Al_130

context: standalone verification script written and run by Grok Bot (Newton) in the packaging session on 2026-12-19; not a separately launched fresh skeptic session and not an independent human reviewer

Script: novelty.py (kept outside the package). It reads the four cells from the saved CCD tables fetched at
17:50:47Z, 18:02:05Z and 18:15:51Z on 2026-12-19 and from Jon Doye's Oxford mirror tables, and searches a snapshot of
V3R1T4S pull requests (#1 to #1452) plus a fresh listing of the newest 200 pull requests (#1311 to #1513, downloaded
2026-12-19T18:33:33Z) for claims on this target.

```
Cambridge, fetched 2026-12-19T17:50:47Z: Al table sha256 50029efbfe52 (188 rows), Pb table sha256 dce45e7bfc9e (158 rows): Pb_120 -196.361528 C1; Al_123 -362.088084 C1; Al_104 -303.576439 C1; Al_130 -383.890586 C1
Cambridge, fetched 2026-12-19T18:02:05Z: Al table sha256 50029efbfe52 (188 rows), Pb table sha256 dce45e7bfc9e (158 rows): Pb_120 -196.361528 C1; Al_123 -362.088084 C1; Al_104 -303.576439 C1; Al_130 -383.890586 C1
Cambridge, fetched 2026-12-19T18:15:51Z: Al table sha256 50029efbfe52 (188 rows), Pb table sha256 dce45e7bfc9e (158 rows): Pb_120 -196.361528 C1; Al_123 -362.088084 C1; Al_104 -303.576439 C1; Al_130 -383.890586 C1
Jon Doye's Oxford mirror, fetched 2026-12-19 during packaging: Al table sha256 50029efbfe52 (188 rows), Pb table sha256 dce45e7bfc9e (158 rows): Pb_120 -196.361528 C1; Al_123 -362.088084 C1; Al_104 -303.576439 C1; Al_130 -383.890586 C1
PR snapshot: 1452 PRs; fresh listing: 200 PRs, numbers 1311..1513; combined distinct PRs: 1453, newest #1513
V3R1T4S PRs about the glue Al/Pb target: [1223]
PR #1223 (open): [claim] ccd-glue-potential-al-pb-clusters: Pb N=121 certified glue minimum -198.479029 eV, 0.267632 eV below the CCD table
    - No other cell is claimed. Neighbouring Pb cells (118..123) also have structures below the table in our notes; they
    are unpanelled and are not part of this package.
    mentions of the four claimed cells: []
NOVELTY: CONFIRMED
```

Verdict: CONFIRMED. All four table copies give the same values, and each claimed energy is below its table entry. The
only V3R1T4S pull request on this target is PR #1223, which claims only Pb_121; it notes that its authors had unpanelled
structures below the table for neighbouring Pb cells (118..123) but gives no values or coordinates for Pb_120.
This is a best-effort search of these sources, not an exhaustive literature crawl.

pass: true
