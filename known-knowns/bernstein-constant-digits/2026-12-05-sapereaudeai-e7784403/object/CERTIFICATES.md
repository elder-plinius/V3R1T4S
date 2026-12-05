# The certificates: what is here, what is not, and why

Every `E_2n(|x|)` the claim uses carries its own two-sided de la Vallee Poussin bracket. The
full set of 400 such certificates is **177 MB**, which exceeds `kit/SUBMIT.md`'s limits (1 MB
per file, 50 MB per package) by a wide margin and cannot be compressed under them: the content
is ASCII decimal digits, so `xz -6` reaches only 2.29x on it (measured), putting the floor near
77 MB. It is therefore not in this package. What is here is split into three tiers, and the
split is chosen so that **the claimed digits can be reproduced in full from this package
alone**, while verifying every row's bracket requires the archived set.

## Tier 1 - the claimed value

`beta_decimals_274.txt` - the 274 decimals, one line, truncated not rounded.

## Tier 2 - enough to reproduce the digits exactly

`certs_bounds_1-400_dps450.jsonl` - 400 rows, one JSON object per line, ascending in `n`.
552,686 bytes. sha256 `cb15b4348da1602fcaa6f9ec4b1efd71b098d2ff069951906895e40b4ac86dee`.

Each row carries `n`, `dps`, `verdict`, `clears_1e-60`, the exact bracket as `L_man_exp` and
`U_man_exp`, and the `exact_recheck` summary. It carries **no** coefficients, points or root
intervals - that omission is what takes 177 MB down to 0.55 MB.

This is sufficient to reproduce the claim because the extrapolation reads **only** `n`,
`L_man_exp` and `U_man_exp`: the model `f(n) = 2n E_2n = beta + sum_{k<=m} c_k n^(-2k)` becomes
polynomial interpolation in `x = 1/n^2`, so `beta = P(0)` and the weights are exact-rational
Lagrange values at `x = 0`. Running the extrapolation on this file reproduces the 274 decimals
bit for bit.

The design it reproduces them over is the one condition (a) of this claim actually rests on:
the **three pairs of disjoint ranges** `10-214 | 215-333`, `40-220 | 221-333` and
`80-230 | 231-333`, which license 281, 285 and 279 decimals and agree with each other on all
279 of the weakest. `verify-it-yourself/verify.py` does exactly that from this file, over those
three pairs, and `DESIGN_PROVENANCE.md` section 2 explains why the earlier parity split is no
longer offered for condition (a).

Separately, the equivalence of **this file and the full 177 MB set** was checked directly rather
than assumed: both were run through `how-we-built-it/extrapolate_parity_2026-12-01.py` and the
two digit strings compared byte for byte. They are identical. That check used the parity program
because it was made when the parity design was still the one on offer; what it establishes is
that the bounds extract and the full set carry the same brackets, which is a fact about the two
files and not about which design the claim uses.

An earlier version of this paragraph said the digits were reproduced "at the same `m = 118` over
the same two disjoint parity blocks", which contradicted both `DESIGN_PROVENANCE.md` section 2
and `verify-it-yourself/verify.py` shipped beside it - that program labels the parity design
`The SUPERSEDED design` in its own source. The digits are the same either way; the stale words
were about which design the claim is made on.

**What tier 2 does not do.** `L` and `U` here are assertions. Nothing in this file proves the
bracket holds - that is what tier 3 is for. A reader who checks only tier 2 has confirmed the
arithmetic from the brackets to the digits, not the brackets themselves.

## Tier 3 - full certificates, so brackets can be verified from the definition

`certs_full_sample/cert_nNNN.json` - 12 complete certificate records.

Rows: **1, 2, 35, 44, 72, 73, 77, 85, 99, 118, 120, 128**. That is the target bank's prescribed
sample - 10 rows drawn by `random.Random(20261201).sample(range(1,401), 10)`, a seed fixed and
stated so the draw can be repeated - plus the two rows whose values are known exactly, as
anchors. The draw was not made conditional on the outcome: all 400 rows pass, as the panel
records, so there was nothing to select for.

Each record adds the `coefficients`, the alternation `points`, and the `root_intervals` needed
to re-derive both bounds. `verify-it-yourself/verify.py` does exactly that, in exact integer
arithmetic, standard library only.

**Field conventions. Three of the numeric fields are not in the form a reader would guess, and
guessing wrong makes every row appear to fail.**

- `coefficients` - `n+1` exact decimal strings: coefficients `c_k` in the **shifted Chebyshev
  basis**, `p(t) = sum_{k=0}^{n} c_k T_k(2t - 1)`. **Not** ascending powers of `t`.
- `points` - `n+2` exact decimal strings: alternation points in **`s = sqrt(t)`**, so point
  `s_i` corresponds to `t_i = s_i^2`. **Not** values of `t`.
- `root_intervals` - `n` intervals `[[a_man, a_exp2], [b_man, b_exp2]]`, each enclosing a root
  of **`g'`**, that is a **critical point of the error** - **not** a zero of the error.
- `L_man_exp`, `U_man_exp` - the exact bracket: `int(mantissa) * 2**int(exponent)`. The sibling
  `L_rounded_down` / `U_rounded_up` fields are rounded to 80 decimals for reading, and a program
  that uses them silently caps every row at 80 digits while appearing to work.

The error function is `g(s) = p(s^2) - s` on `[0,1]`, which is `p(x^2) - |x|` at `x = s`.

Sanity check on the conventions, using the one exactly-known row: `cert_n001.json` stores
`coefficients = ["0.625","0.5"]` and `points = ["0.0","0.5","1.0"]`, giving
`p(t) = 0.625 + 0.5(2t-1) = 1/8 + t` and `g = +1/8, -1/8, +1/8` at `s = 0, 1/2, 1`, with
`L = U = 1/8` exactly. That is `E_2(|x|) = 1/8`.

There are two independent conventions to get wrong - the basis of `coefficients`, and the
variable `points` are in - so four readings. With `g(s) = p(s^2) - s` throughout and a point
believed to be `t` converted as `s = sqrt t`, they give:

| basis | `points` read as | `g` at the three points | alternates | `min abs(g) >= L = 1/8` |
|---|---|---|---|---|
| Chebyshev | `s` — **correct** | `+0.1250, -0.1250, +0.1250` | yes | yes |
| ascending powers | `s` | `+0.6250, +0.2500, +0.1250` | **no** | yes |
| Chebyshev | `t` | `+0.1250, -0.0821, +0.1250` | yes | **no** |
| ascending powers | `t` | `+0.6250, +0.1679, +0.1250` | **no** | yes |

Every value was computed from the shipped file, not asserted.

**Each wrong reading fails exactly one of the two tests, and a different one.** A checker that
tests only alternation passes row three; one that tests only magnitudes passes rows two and
four. Run both: the alternation of signs **and** `min abs(g) >= L`. An earlier version of this
file gave row three as `0.1250, 0.1250, 0.1250` and called it "right magnitude, no
alternation"; those are the values of `p(t) - t`, which is not one of the four readings, and
the description had the two tests the wrong way round.

## The full set, and how to obtain or rebuild it

| | |
|---|---|
| file | `certs_exact_1-400_dps450.jsonl` |
| rows | 400, `n = 1..400`, one record per `n`, ascending |
| bytes | 177,050,867 |
| sha256 | `1c8cef4106dd5c93db407441e89783ddf870d4ab1de865931ccc51ccc8565a85` |
| public archive URL | **not yet published - see below** |

This file is not in the package and no public archive URL exists for it yet. Until one does,
there are two honest routes to the full certificates:

1. **Rebuild them.** `how-we-built-it/` holds the complete solver and certifier. The command is
   in `RUN_IT_YOURSELF.md`. Cost, measured on an 8-core laptop: about **33 hours** of
   single-process time for `n = 1..400`, or about **12 hours** on 7 worker processes - the
   measured parallel speedup is only 2.8x, because the work is memory-bandwidth bound rather
   than CPU bound. Rebuilt certificates should reproduce the shipped brackets exactly; the
   bounds in tier 2 are the thing to compare against.
2. **Ask for the archive.** The file exists and its digest is recorded above, so a copy can be
   checked against this package byte for byte once it is published.

Worst relative bracket width over all 400 rows: **1e-440.4**, at `n = 149`, about 440 certified
decimal digits on the worst row - roughly 380 digits of margin over the `1e-60` bar the
enumerated partial win `p1` asks for. Note that the certifier's own logs and the extrapolation
script both print this figure as `0.000e+00`: that is a **double-precision underflow**, not an
exact bracket, since the true widths sit near `1e-440` and double bottoms out near `1e-308`.
Row `n = 1` is the one genuinely exact row, a zero-width bracket at `1/8`.
