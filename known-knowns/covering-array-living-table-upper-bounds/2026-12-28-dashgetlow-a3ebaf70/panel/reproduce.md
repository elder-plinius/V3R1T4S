# REPRODUCE — CA(2168; 3, 102, 9)

context: fresh subagent

Input limited to `claim/`. Offline. This verdict addresses the witness and its reconstruction. Comparison with earlier bounds and eligibility are separate reviews. All paths below are relative to the adjudication directory.

## Definition and independent exhaustive check

From `claim/criterion.json`:

> A covering array CA(N;t,k,v) is an N x k array over v symbols in which every choice of t columns shows all v^t tuples in some row; CAN(t,k,v) is the least such N.

I wrote and ran `panel/reproduce-check.c` from this definition before opening the author's code. It accepts exactly 2,168 rows of 102 single digits in 0–8 with single spaces, LF at each row end, then EOF. It checks every i < j < k, counting every row's ordered tuple by x + 9y + 81z. Unique base-nine expansion identifies all 729 required codes bijectively. No counter can exceed 2,168 in a column triple. Totals use 64 bits.

- `claim/array.txt` has 442,272 bytes and SHA-256 `a3ebaf7073c4adf36a8a4bc18b2c4f24fda1a4590edb403d1bca0fc589ffe7f7`.
- `claim/words.txt` has SHA-256 `99cfde37517bac4c61243f7c569816b2d286d8f98ffcef1d893d7913c98ccb60`.
- All 171,700 = 102 × 101 × 100 / 6 triples passed. There were 372,245,600 row projections and zero gaps among 125,169,300 required combinations. Multiplicities range from 1 to 89, including 18,365,355 singletons. The entire histogram in `panel/reproduce-original.log` agrees with the author's checker.

This exhausts the definition and proves CAN(3, 102, 9) ≤ 2168. No optimality or exhaustive design search is needed for this inequality.

## Independent construction check

After the direct check, I independently regenerated all bytes in `panel/reproduce-derive.py`. It imports no author code. Coordinates below are zero-based.

1. Over F₃ the squares are 0 and 1, so adjoining i with i² = −1 gives F₉. The powers of 1+i enumerate all eight nonzero elements. I used these powers for multiplication and checked that T³−T−1 has no root in F₉, proving irreducibility for this cubic. I computed inverses by solving multiplication matrices in the basis 1,T,T² and checked the involution on all 728 nonzero inputs.
2. The 91 projective representatives P and their inverses Q each normalize to 91 different directions. For each pair u,v, the line consists of v and the nine directions u+tv. Enumerating all lines in each system gave 91 lines of size 10, hence 10,920 dependent triples each. Their intersection is empty. The only Q-dependent triples within origins 0 through 10 are (0,1,10), (3,7,10), (4,6,10), (5,8,10).
3. The 11 copies append to 91 originals. The P and Q blocks have shifts 0 and 1 respectively on copies. Seven planes have shifts d = 2 through 8 in field encoding. Each has one colliding pair, in order (0,1), (3,7), (4,6), (5,8), (2,9), (0,1), (3,7). At that pair and at origins 11 through 90 the value is x. The remaining nine origins use permutations of y+s x for nine distinct slopes s. The two grids group the first four and final three pairs respectively, disjoint within each grid. Total rows are 728 + 729 + 7 × 81 + 2 × 72 = 2,168.
4. For three distinct origins, Q gives every tuple if the three forms are independent, since the linear map is then bijective and the copy shifts are fixed. Otherwise P is independent and only its omitted zero input can leave a gap, at the all-zero target. For x=0 and y in {0,1} each noncolliding special origin takes 0 or −d, in the order given by its bit for that plane. This realizes zero at the original or copy respectively. Every choice for any two special origins occurs together on planes avoiding both, also sufficing for one by extension. For three special origins only the four Q-dependent triples above matter, and every orientation occurs on them. Untouched origins already have x=0. This covers the possible gap.
5. With two columns of one origin and a third of another, the first two prescribe a field difference d. For d=0 or 1 use P or Q. The two distinct directions have rank two and nine preimages for any prescribed pair after undoing shifts. Deleting one input preserves coverage. For other d use the corresponding plane. Two different slopes, or a slope and x, give every pair by invertibility, preserved under permutations. When both forms equal x the plane handles equal target values after undoing the third column's shift if applicable. For unequal targets, the grid uses x+t and x−t at the colliding pair and x elsewhere among origins 11 through 90. The maps to (x+t,x−t) and (x±t,x) are invertible over F₉ and t ≠ 0 gives exactly unequal values. The third column, if copied from the other colliding origin, also uses shift d. No origin occurs three times.

## Schedule and controls

I searched the prescribed order by testing the orientation sets directly. Complementing one origin's bits globally relabels its two orientations. Flipping all available bits of one plane interchanges the two choices of y there. These symmetries allow fixing origin 10 to zero and the first available bit at each remaining origin to zero. Unused bits at collisions are zero. In increasing word order, pruning on failed completed pairs or triples is sound because later assignments cannot repair those restrictions. The first feasible assignment took 242 trials and passed 55 × 4 + 4 × 8 = 252 targets. The words were `12 20 8 28 10 34 18 36 48 46 0`. My expansion matched every byte and all 2,168 rows are distinct.

Author reconstruction from the saved words and two clean solver replays with Python hash seeds 1 and 702 reproduced the array exactly. Both solver replays matched the saved words and trial counts. The unpunctured flat control passed at 2,169 rows in both checkers. Deleting its first row gave exactly the flat negative control, with 28 gaps, first at columns (0,24,92) and values (0,0,0). Changing row 981 column 0 from 3 to 4 in the claim copy produced 313 gaps, including (3,0,1) at columns (0,1,2). Both checkers agreed on all multiplicities and returned status 1 for both defective arrays. Both rejected digit 9, a question mark, a tab separator, an extra LF and a missing row with status 2.

## Replay evidence

Run `sh panel/reproduce-run.sh` with fresh scratch and `python3 -B panel/reproduce-derive.py`. Captured summaries are in `panel/reproduce-run.log` and `panel/reproduce-derive.log`. Tests used Apple Clang 21.0.0 and Python 3.9.6. The host rejected priority changes. Checks ran serially in short local processes.

pass: true
