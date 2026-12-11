# The certificates: what is here, what is not, and why

Every `E_n(sqrt t)` the claim uses carries its own two-sided de la Vallee Poussin bracket. The
full set of 486 such certificates is **340,532,602 bytes**, which exceeds `kit/SUBMIT.md`'s
limits (1 MB per file, 50 MB per package) by a wide margin and cannot be compressed under them:
the content is ASCII decimal digits, so `gzip -9` reaches only 2.14x on it (measured), putting
the floor near 159 MB. It is therefore not in this package - **it is published, and the URL is
below**.

What is here is split into three tiers, chosen so that **the claimed digits can be reproduced in
full from this package alone**, while verifying every row's bracket requires the archived set.

## Tier 1 - the claimed value

`beta_decimals_334.txt` - the 334 decimals, one line, truncated not rounded.
337 bytes. sha256 `e4eee1b99d5168d12d91a92d77d6cc2f12a3640ae543ba6048e759146f130d82`.

## Tier 2 - enough to reproduce the digits exactly

`certs_bounds_1-486_dps600.jsonl` - 486 rows, one JSON object per line, ascending in `n`.
811,202 bytes. sha256 `a02ad9b22ef3ffa27761b60c06575256b9b380db1069146a252abbf37395ba72`.

Each row carries `n`, `dps`, `verdict`, `clears_1e-60`, the exact bracket as `L_man_exp` and
`U_man_exp`, and the `exact_recheck` field. It carries **no** coefficients, points or root
intervals - that omission is what takes 340 MB down to 0.81 MB.

This is sufficient to reproduce the claim because the extrapolation reads **only** `n`,
`L_man_exp` and `U_man_exp`: the model `f(n) = 2n E_2n = beta + sum_{k<=m} c_k n^(-2k)` becomes
polynomial interpolation in `x = 1/n^2`, so `beta = P(0)` and the weights are exact-rational
Lagrange values at `x = 0`. Running the extrapolation on this file reproduces the 334 decimals
and returns the same verdict, `ACCEPTED` at `D = 334`, without reference to anything else.

The design it reproduces them over is the one condition (a) of this claim rests on: the **three
pairs of disjoint ranges** `10-260 | 261-405`, `40-268 | 269-405` and `80-280 | 281-405`, which
license 342, 351 and 339 decimals and agree with each other on all 339 of the weakest.
`verify-it-yourself/verify.py` does exactly that from this file, over those three pairs, and
then over the three condition (c) witnesses `10-312 | 313-486`, `40-322 | 323-486` and
`80-336 | 337-486`, which license 411, 423 and 408.

**What tier 2 does not do.** `L` and `U` here are assertions. Nothing in this file proves the
bracket holds - that is what tier 3 is for. A reader who checks only tier 2 has confirmed the
arithmetic from the brackets to the digits, not the brackets themselves.

## Tier 3 - full certificates, so brackets can be verified from the definition

`certs_full_sample/cert_nNNN.json` - 19 complete certificate records, 8,293,267 bytes in total.

Rows: **1, 2, 35, 44, 72, 73, 77, 85, 99, 118, 120, 128, 260, 268, 280, 312, 322, 336, 344**.
The selection rule, stated in full so it can be checked for convenience:

1. **The twelve rows of the previous submission** - 10 drawn by
   `random.Random(20261201).sample(range(1,401), 10)`, a seed fixed and stated so the draw can
   be repeated, plus `n = 1` and `n = 2`, the two rows whose values are known exactly, as
   anchors. Carrying the same twelve forward means this package's sample was not re-drawn after
   seeing which rows were convenient.
2. **All six split points** of the three claim pairs and the three witnesses - 260, 268, 280,
   312, 322, 336. These are the rows where a pair's two blocks meet, so they are the rows a
   reader is most likely to want to check by hand.
3. **`n = 344`**, the largest row whose full certificate fits under the kit's per-file limit at
   all. `n = 345` is 1,000,466 bytes, the first row over 1,000,000. Both figures are measured
   from the full set, not estimated.

The draw was not made conditional on the outcome: all 486 rows pass, as the panel records, so
there was nothing to select for.

**What tier 3 does not cover, stated plainly.** 142 rows - every `n` from **345 to 486** -
cannot ship a full certificate in this package at any size, because each one exceeds the kit's
1 MB per-file limit on its own. That range contains the whole upper block of every claim pair
and of every witness. A reader who wants to verify a bracket in that range from the definition
must take the archived full set; this package cannot carry it. The brackets for those rows are
present in tier 2 as assertions, and the claim does depend on them.

Each tier-3 record adds the `coefficients`, the alternation `points`, and the `root_intervals`
needed to re-derive both bounds. `verify-it-yourself/verify.py` does exactly that, in exact
interval arithmetic at 900 digits, standard library only. It checks 13 of the 19 - every row
with `n <= 128`, plus the largest - and **names the six it skips in its own output**, with the
reason: at 900 digits the cost grows about as `n^2`, and checking all nineteen would exceed the
kit's 900-second allowance on a machine much slower than the one this was built on.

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
four. Run both: the alternation of signs **and** `min abs(g) >= L`.

## Two fields that will mislead a reader, and what to use instead

**`relative_width` is `0.0` on all 486 rows. Ignore it.** It is a double-precision float, and
the true widths run from about `1.24e-594` to about `2.08e-591`, far below where a double bottoms
out at about `1e-308`. The figure is not wrong by a little; the field carries no information at
all. Computed properly, in exact rational arithmetic from `L_man_exp` and `U_man_exp`:

| | |
|---|---|
| every row | `(U-L)/L < 1e-590` |
| worst row | `n = 28`, about `2.08e-591` - the only row above `1e-591` |
| best row | `n = 2`, about `1.24e-594` |
| exactly zero | `n = 1`, where `L = U = 1/8` - a genuinely exact bracket, not an underflow |

**An earlier version of this table said `<= 1e-591`, which is false**, and the correction is left
visible rather than quietly applied. The worst row is `2.08e-591`, which is *above* `1e-591`, not
below it. The error came from treating `floor(log10(x))` as though it were an upper bound on `x`;
`1e-590` is the tightest round bound that actually holds. A panel reviewer found it, and this
package's own figure checker had passed the false statement because it compared the exponent
instead of testing the inequality - the checker shared the prose's mistake and so was
structurally unable to catch it. It now asserts the bound as a bound.

That is about 590 certified decimal digits on the worst row, some 530 digits of margin over the
`1e-60` bar the enumerated partial win `p1` asks for, and every row records
`clears_1e-60: true`.

**`exact_recheck` is `null` on all 486 rows.** No row was re-checked by the independent exact
path, because that path was built for the `dps = 450` ladder and was not re-run here. The field
is present because the certifier always writes it; a reader should not read `null` as "re-checked
and agreed". `verify-it-yourself/verify.py` section 9 reports this count itself rather than
leaving it to be noticed.

`prec_bits` rises with `n`, from 2064 at `n = 1` to 3034 at `n = 486`: the solver raises its own
working precision along the ladder rather than holding it at the `dps = 600` nominal (about 1993
bits). The field records what was actually used.

## The full set, and how to obtain or rebuild it

| | |
|---|---|
| file | `certs_1-486_dps600.jsonl` |
| rows | 486, `n = 1..486`, one record per `n`, ascending |
| bytes | 340,532,602 |
| sha256 | `190215936209664c4936f7052a750d03b96ccce23d447770d8b79b57c32f71e4` |
| public archive URL | https://github.com/SapereAudeAI/bernstein-constant-certificates/releases/tag/dps600-n1-486 |

The archive holds it gzipped (158,961,631 bytes, sha256
`6e42ec8baee05f1b0629647e5c6cdda9e5057cfa54f8aecaa6d152b95e8645b7`) and split into sixteen
10 MiB parts, because a single upload of that size times out. Concatenating the parts in order
rebuilds the gzip byte for byte; a `SHA256SUMS` asset lists the parts so a download can be
checked before anything is reassembled. The release page states the commands.

The second route is to **rebuild them**: `how-we-built-it/` holds the complete solver and
certifier, and the command is in `RUN_IT_YOURSELF.md`. Cost, measured rather than estimated:
**20 h 09 min** of wall-clock on 15 worker processes for `n = 1..486` at `dps = 600`, finishing
2026-12-06T15:30:17Z. Rebuilt certificates should reproduce the shipped brackets exactly; tier 2
is the thing to compare against.
