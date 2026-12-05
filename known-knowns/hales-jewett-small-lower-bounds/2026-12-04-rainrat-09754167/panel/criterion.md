context: independent reviewer (fresh context)

# Criterion skeptic (p1, Gallai `{0,1,3}`)

Judged strictly against the bank's partial win as quoted verbatim (identical in
the claim statement and the preregistration):

> `p1`: A new exact or improved Gallai number listed as open in arXiv:2606.22155
> (for example a 4-colouring of a window of length 94 or more with no monochromatic
> homothet of {0,1,3}, beating G_4({0,1,3}) >= 94), verified by exhaustive homothet
> enumeration.

## What I checked

1. **Criterion text is not stretched.** The p1 quote in the claim statement matches
   the target record and the preregistration word for word. No threshold was refitted. The
   claim's target (window length 98, bound 99) is above the bar both in the
   exemplar reading ("window of length 94 or more") and in the generic reading
   ("improved Gallai number"). It is not a disguised tie, and it is not the main
   target's `HJ(3,3) >= 23` win under another name, so it is not subsumed.

2. **The object is well formed.** `colouring_98.txt`: 98 lines, positions
   `0..97` each exactly once, colours exactly `{0,1,2,3}` with counts 25/22/26/25.
   It is not a prefix-extension of the published 93-point witness (the first 93
   entries differ), so it is a genuinely new table.

3. **Exhaustive enumeration, independently re-run.** I wrote a third checker from
   the definition (loop over `b`, `k>=1` with `b+3k <= N-1`):
   - `colouring_98.txt`, N=98: **1552** homothets, **0** monochromatic.
   - the published 93-point witness, N=93: 1395 homothets, 0 monochromatic.
   Closed form agrees: sum_{k=1..32}(98-3k) = 1552. The shipped Python and C
   checkers both compile/run and print exactly the counts claimed in
   the reproduction notes (1552 and 1395). No sampling, no restriction of `k`, no
   window slicing: every homothet inside the window is enumerated.

4. **Baseline reproduction is real, not merely self-consistent.**
   the published 93-point witness is character-for-character the colouring printed in
   Theorem 28(i) of arXiv:2606.22155v2 and the string in
   `ysmouhib/hj-certificates` `certificates/gallai_013_window93.txt`. It passes at
   1395/0, reproducing the published `G_4({0,1,3}) >= 94`.

5. **The "open, previous record 94" premise is true as of today.** I fetched
   arXiv:2606.22155v2: Theorem 28(i) states `G_4({0,1,3}) >= 94` from the 93-point
   colouring; Remark 30 lists the "standing `G_4({0,1,3}) >= 94`" with windows
   N=94,95 unresolved; Question 67(iv) repeats it as a gap. The certificate
   repository's largest `{0,1,3}` 4-colour window is 93. So 99 strictly improves
   the published, explicitly open value by 5.

## Scope limits (recorded, not disqualifying)

- This is a **lower-bound improvement**, not the exact value; the claim statement correctly
  labels the N=99 failure as "evidence, not proof". p1 allows "improved".
- The phrase "proves `G_4 > 97`, i.e. `G_4 >= 99`" in the "Why this beats the
  record" paragraph contains an off-by-one slip: a 98-point colouring shows
  `G_4 > 98`. The conclusion `G_4 >= 99` is nevertheless correct and is the same
  arithmetic the paper itself uses (93 points → `>= 94`); the formula sentence in
  the Definition section ("colouring of N points ... `G_4 > N`") is right.
- Novelty above 94 rests on the paper's status statement, the certificate repo,
  and the 2026-12-04 searches, all of which I confirmed; no contrary bound
  surfaced in a web search.

## Verdict

The result literally satisfies p1: an exhaustively verified 4-colouring of a
98-point window with no monochromatic `{0,1,3}`-homothet, giving `G_4 >= 99 >
94`, a strict improvement on a value the source itself lists as open. The
baseline reproduces the published 94 exactly.

confirmed_scope: A 4-colouring of the 98 consecutive integers {0,...,97} with no monochromatic homothet {b, b+k, b+3k} (k >= 1) is exhaustively verified (1552 homothets, 0 monochromatic), which proves G_4({0,1,3}) >= 99 and so strictly improves the published lower bound G_4({0,1,3}) >= 94 that arXiv:2606.22155 lists as open; the exact value of G_4({0,1,3}) remains undetermined.

pass: true
