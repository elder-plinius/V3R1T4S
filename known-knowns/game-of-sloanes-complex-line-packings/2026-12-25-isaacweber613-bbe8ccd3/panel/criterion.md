# Criterion skeptic report
context: claude-code Agent subagent

target: game-of-sloanes-complex-line-packings, claimed as partial win p1, row (d, n) = (16, 80)

confirmed_scope: The 80 vectors in C^16 given by object/16x80_zsix.txt (sha256 bbe8ccd326630329866c67dec739bbaebb0db37f32541df8b4049844c2a81dbf) have, after normalisation, coherence 0.23423467743336696774 (mpmath, 40 digits), which is lower by 0.00039428 than the Best Coherence 0.23462896 listed for the sporadic, not-marked-optimal row (16, 80) in the Game of Sloanes README as fetched on 2026-12-23T15:46:18Z, and this is partial win p1 (first branch) only: not the full criterion, not an optimality claim, and not a claim about packings published elsewhere.

## Verdict
- Full success criterion: NOT met, and not claimed. It requires 3 <= d <= 7; here d = 16.
- p1, first branch (strict improvement of a listed sporadic row): met.
- p1, second branch (a d = 3..7 row matching a lower bound to 1e-10): does not apply. The value is 0.0092 above the bound.
- p2 (optimality certificate): not met, not claimed.

## Does p1 cover d = 16?
Yes. The deciding points:
1. p1 asks for a (d,n) "outside the d <= 7, n <= 49 grid where the leaderboard lists an entry". (16, 80) is outside that grid on both coordinates and the table lists it.
2. The strictest contrary reading is that "same rules" also imports "3 <= d <= 7", leaving only sporadic rows with n > 49. That reading is not empty: the table has (4,64), (5,50) and (5,85). I reject it because p1 states its own domain, and a (d,n) with d > 7 is outside the grid by plain meaning. The d range in the main criterion says which rows count; the rules are how coherence is computed, the margin, the optimality mark, the lower bound, the digits and the file format. If only n > 49 had been meant, "outside the d <= 7 ... grid" would be an odd way to say it, since 32 of the 35 listed rows outside the grid have d > 7.
3. The table itself says "Packings for all 2 <= d <= 7 and d+2 <= n <= 49, plus sporadic packings", so "sporadic" there means exactly the rows outside the grid.
4. The table's extra condition (evidence of true optimality) is for sporadic (d,n) "not listed above". (16, 80) is listed, so only the "better to at least the eighth decimal" rule applies.

## Clause by clause (own code, mpmath mp.dps = 40)
| clause | result |
|---|---|
| range of d | fails for the full criterion (d = 16); replaced by p1's own domain, which holds |
| row of the live table | holds |
| re-fetched live | holds at 15:46:18Z; same bytes as live_table_README.md |
| mpmath, 40 digits, after normalising | done, all 3160 pairs |
| strictly lower by at least 1e-8 | holds, margin 3.94e-4 |
| not marked provably optimal | holds, notes cell is empty (no circle, no triangle) |
| at least the listed lower bound | holds, by 0.00921709743 |
| at least 16 significant digits | holds, every number is written with 18 |
| file format | holds: 2560 = 2*16*80 newline-separated numbers, real parts then imaginary parts; norms are 1 within 2.1e-16 in this layout; name fits dxn_init.txt with a 4-letter init |

Live table, one plain curl request:

    2026-12-23T15:46:18Z
    200 57122
    699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d *live.md
    699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d *live_table_README.md
    identical
    389:<tr><td>16</td><td>80</td><td>0.23462896</td><td>0.22501758</td><td>jrr</td><td><a href="CurrentBestPackings/16x80_jrr.txt">File</a></td><td></td></tr>

Own mpmath script:

    CR bytes 0 ends newline True nonempty lines 2560 expected 2560
    tokens matching one plain number per line 2560
    significant digits min/max 18 18 ; zeros 0
    max | norm-1 | before normalising 2.0273e-16
    mu 40 digits 0.2342346774333669677375659685890890964306 pair 19 50
    table-mu 0.000394282566633032 >=1e-8 True ; >0.00039 True
    mu-LB 0.00921709743336697 True
    smallest pair overlap 0.0980462967
    Welch 0.225017580185 ; orthoplex needs n>d^2: False ; Levenstein n>d^2: False
    public-files/16x80_kfkr.txt 2560 0.2346256774858542 minus mu 0.00039100005
    public-files/16x80_bmea.txt 2560 0.2346257540668468 minus mu 0.00039107663
    orbit sign 1 max sine to orbit of first vector 4.12744e-6 ; one-step 4.08976e-6

The listed lower bound equals the Welch bound I computed.

Own table parser:

    rows 296
    outside d<=7,n<=49: 35 ; with d<=7: [(4, 64), (5, 50), (5, 85)] ; with d>7: 32
    (16,80): [(16, 80, 0.23462896, '0.22501758', 'jrr', '')]
    rows d<=16,n>=80 (would subsume if coherence<=0.23423468): [(16, 80, 0.23462896)] min coherence of those rows 0.23462896

(The filter used 0.23463, so it shows only the row itself.) No listed packing with d <= 16 and n >= 80 gives this value by deleting vectors or embedding, so the win is not subsumed by another table row.

The supplied check_submission.py (exact rationals) agrees with my value and ends in PASS:

    coherence 0.2342346774333669677375659685890890964306 at vectors 19 50 ; pairs within 1e-8: 2133
    PASS

## Hidden quantifiers and origin wording
- "lower than the live table's Best Coherence by more than 0.00039": exact and true. The claim does not say "best known" or "optimal", and must not be widened to that.
- "Other public (16, 80) files known to us": properly limited to the claimant's knowledge. I confirmed the two supplied values. I did not check the pull request numbers or their status, the older history values, or the 0.2346289551 for the table's own file, which is not in the folder; its first 8 decimals agree with the table. None of these is needed for p1.
- "unions of 5 free orbits ... only up to an angle with sine at most about 4e-06": measured 4.13e-06, consistent with "about". The object is therefore nearly, not exactly, a union of orbits, and the claim says so.
- "from random starting points, without any published packing as a seed": marked as the contributor's account. I reran the REPRODUCE.md command on one thread. Starting from its random seed it gave:

      13s 16x80 A=16 k=5 seed=26100821 restart 0.23492989 hop(345) 0.2342348771 diff=-3.91e-04

  and that packing is the claimed one up to small moves:

      coherence object 0.2342346774334 rerun 0.2342348770834
      max diff of sorted overlap lists 5.069e-06
      max |line-by-line overlap| diff 5.069e-06
      min over object lines of best match |<x,y>| 0.999993

  The code loads a packing only if a START variable is set, and the command does not set it. The public file's coherence value (not its vectors) is used as a stopping bar, which REPRODUCE.md discloses. The origin statement is supported for this chain; how the chain was chosen among others cannot be checked from the folder.

## Defects (none affects the verdict)
1. The command reruns the chain to 0.2342348771, not to the file's 0.2342346774. The later orbit replacement and polish are described but have no command. The rerun value alone already beats the table by more than 1e-8.
2. REPRODUCE.md lists numpy, numba and psutil; polish.py also needs scipy.
3. The criterion wants the table fetched immediately before claiming. My fetch is valid for its time only; repeat it if the claim is made later.

pass: true
