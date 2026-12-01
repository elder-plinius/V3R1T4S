# CRITERION skeptic: game-of-sloanes-complex-line-packings, cell (d, n) = (6, 45)

context: claude-code Agent subagent

## What was checked

`SHA256SUMS` verifies for every file of `claim/`. The object `object/6x45_lfrg.txt` (sha256
`95fb96caeb236dba5f8467615c4ffeea7653da36bbf26ecb945e5a34c7544eca`) holds 540 numbers, one per line.

The criterion requires coherence "computed in mpmath at 40 digits after normalising each vector". I wrote my own
mpmath computation from the definition, at 40-digit working precision: mu = max_{j<k} |<phi_j, phi_k>|, with vectors
read as d = 6 consecutive numbers each, real halves first and imaginary halves second, each vector normalised. I
checked this layout against the table's own reader `MatlabTools/convertToMat.m`, fetched once from
raw.githubusercontent.com (HTTP 200). That reader does `reshape(F(1:L/2) + 1i*F(L/2+1:end), d, n)`, so the columns
are consecutive groups of d, which matches.

- mu = 0.45034981837205909307248735948446612. This was computed with mpmath at 40-digit working precision from the
  file's decimal strings. The coordinates are float64 values, so these digits belong to the strings, not to extra
  precision of the packing. The author's 80-digit `decimal` checker agrees on every printed digit. Running
  `sh verify-it-yourself/run_checks.sh` prints `PASS`, and its tamper copy is rejected.
- I fetched the live table once at 2026-12-01T20:36:29Z with an honest client (HTTP 200). The sha256 is
  `699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d`, byte-identical to
  `the-record-we-beat/live_table_snapshot.txt` (fetched 20:08:52Z). Row (6, 45) reads: Best Coherence `0.45132430`,
  lower bound `0.41931393`, creator hlc, notes cell empty.

## Clause by clause

| Clause of the criterion | Finding |
|---|---|
| n unit vectors in C^d, 3 <= d <= 7, row of the live table | d = 6, n = 45, the row exists; 540 = 2dn numbers |
| table re-fetched live immediately before claiming | the snapshot predates the claim package by about 25 min; my re-fetch, about 27 min after the snapshot, is byte-identical |
| mu computed in mpmath at 40 digits after normalising | done independently, value above |
| strictly lower than 'Best Coherence' by at least 1e-8 | 0.45132430 - mu = 9.744816279e-4, which meets it |
| row not marked provably optimal | the notes cell is empty, so it meets it |
| mu at least the listed lower bound | mu - 0.41931393 = 3.10e-2, which meets it |
| >= 16 significant digits, file format real-then-imaginary | at least 16 significant digits as written (the first lines are 20-digit strings); layout matches convertToMat.m |

There are no hidden quantifiers. The criterion is about one object and one row, with no "for all n" or "every cell".
No definition is stretched either: "coherence", "unit vectors" (normalised by the reader, as the table does) and
"1e-8" are all used literally. The full criterion is met; this is not a partial win.

## Null model and subsumption

- Without this package, the best known object for the cell is `6x45_bmea.txt`. It is the object of an open pull
  request and is not in the table.
  - I fetched it once at 2026-12-01T20:37:40Z (HTTP 200) from the commit-pinned raw URL that
    `the-record-we-beat/README.md` gives. Its sha256 is `b197df4be95fd38c4ea50cfb785eb5dfc8d218f9ad10196443da19d098b5c990`,
    as stated there.
  - With the same 40-digit-precision computation, its coherence is 0.45035063410289725824901635511767975, which
    matches the package. It has 416 pairs within 1e-8 of its maximum.
  - That file alone already beats the table by 9.736658971e-4.
- Almost all of the margin over the table therefore belongs to that earlier file. This object's own contribution,
  computed by me from both files, is 8.157308382e-7, about 80 times the 1e-8 resolution. Because it is strictly lower
  by more than the threshold, the win is not subsumed by `6x45_bmea.txt`.
- Null model for "just re-polishing the seed": `HOW_WE_FOUND_IT.md` says that polishing the seed alone reaches
  0.4503506513 at best, which is no gain. That is contributor text and I did not reproduce it. The object sits on a
  well-balanced configuration, with 416 pairs within 1e-8 of mu, the same count as the seed.
- Whether anything else published is lower than this object is the NOVELTY skeptic's call. Within the evidence of
  `claim/`, nothing lower is listed.

## confirmed_scope

confirmed_scope: The 45 normalised vectors in C^6 of `object/6x45_lfrg.txt` (sha256 95fb96caeb236dba5f8467615c4ffeea7653da36bbf26ecb945e5a34c7544eca), computed with mpmath at 40-digit working precision from the file's decimal strings (float64 coordinates), have coherence 0.45034981837206, which is 9.74e-4 below the live Game of Sloanes (6, 45) value 0.45132430 (not marked optimal, lower bound 0.41931393) and 8.16e-7 below the coherence 0.45035063410290 of the published file 6x45_bmea.txt (sha256 b197df4be95fd38c4ea50cfb785eb5dfc8d218f9ad10196443da19d098b5c990), which the package names as its seed; no optimality is claimed.

pass: true
