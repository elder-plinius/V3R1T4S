# The record we beat

- Table/paper: https://arxiv.org/abs/2606.22155
- Fetched: 2026-12-04T17:55:16Z (HTTP 200)
- Saved page sha256: 178061cbfe006aeb27f49cf902abdd5f7dfa96f14ecfc63b8689680a8f14d9e0
- Extracted value: `G_4({0,1,3}) >= 94` (Theorem 28(i); Remark 30 and Question 67(iv)
  list it as the standing open value, with windows N=94,95 unresolved).

Theorem 28(i) witness: the 4-colouring of `{0,...,92}` printed in the paper, also
available as `certificates/gallai_013_window93.txt` in `ysmouhib/hj-certificates`
(https://github.com/ysmouhib/hj-certificates/blob/main/certificates/gallai_013_window93.txt), sha256 `c591ca040598fd5ec2d2a586acf563de3cbb87989bcade620e3c561ef9f6d23e`.
Converted (strip the two `#` lines; write `i c` for each digit) the copy passes
both checkers (1395 homothets, 0 monochromatic), reproducing the baseline.  The
exact conversion command is in `RUN_IT_YOURSELF.md` and `verify-it-yourself/RECEIPTS.md`.
