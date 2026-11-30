# Brainfuck constant 183 in 18 instructions (non-wrapping)

## What

For the single constant n = 183 only, claim/object/program.bf (+[->++++[>+<<]>-]>) executes 18 Brainfuck instructions in 1083 steps across 7 cells (cells 0 through 6, never moving left of cell 0) under strict unsigned 8-bit non-wrapping semantics (all cell values in 0 through 183), halting with the pointer on cell 5 holding 183 and a non-zero residue of 34 in cell 6 (which neither the bank criterion nor the esolangs.org page conventions prohibit), strictly beating every non-wrapping entry listed for n = 183 (smallest overall 24 (soft) at 5 cells, smallest non-soft 26 at 4 cells) in claim/table_evidence_brainfuck_constants.html fetched 2026-11-29T11:54:08Z (sha256 d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4), thereby satisfying the literal full success criterion and the verbatim prose of nonwrap-2cell-improvement while using 7 cells rather than 2, with no claim of optimality, no claim for any other constant, and no claim in the wrapping category.

(The sentence above is the claim panel's confirmed scope, quoted word for word from `panel/gate.md`. Honesty gate status: `CONFIRMED_PARTIAL`.)

## Check it yourself

From this folder, in a fresh shell with Python 3 (standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Rough time: under a second on a laptop. The script verifies byte-exactness and alphabet of `object/program.bf`, runs the standalone strict non-wrapping interpreter and checks every field against `object/expected.txt` and `object/metadata.json`, and runs a corruption self-test (a one-instruction mutation of the object must be rejected). See `verify-it-yourself/RECEIPTS.md` for the recorded output and `RUN_IT_YOURSELF.md` for individual commands.

## Compared to

- Table: [esolangs.org/wiki/Brainfuck_constants](https://esolangs.org/wiki/Brainfuck_constants) (esolangs wiki, CC0), section `183`.
- Fetched `2026-11-29T11:54:08Z`, HTTP 200, 136,940 bytes, page sha256 `d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4` (page last edited 25 June 2025, `oldid=160357`; byte-identical to the `2026-11-03T19:45:41Z` fetch recorded in `known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/`).
- Listed non-wrapping entries for `183`: `(31, 2)`, `(30, 3)`, `(26, 4)`, `(24, 5) (soft)`. Smallest listed non-wrapping count: **24** `(soft)` (smallest non-soft: **26**). The object's **18** instructions is strictly below every listed non-wrapping count.
- Object: `+[->++++[>+<<]>-]>` (18 bytes, sha256 `5648559268388552985a88dac4c24f7165bfa1b3078d524a83e4f2d49ae0c37f`).

## Not claimed

- Not claimed: that 18 is the shortest possible non-wrapping program for 183 in general (no general optimality proof is claimed in this package).
- Not claimed: a 2-cell non-wrapping improvement. The program uses 7 cells (`cells 0..6`) and leaves a non-zero residue (`cell 6 = 34`); it does not improve the listed 2-cell entry `(31, 2)`.
- Not claimed: any improvement in the wrapping category (where the listed entry for 183 is 14 instructions at 2 cells).
- Not claimed: anything about other constants. Companion leads found in the same run (`238` in 19; `100` in 17; `90`, `176`, `181` in 18) are not part of this package (one object per package).

## Credits

- The esolangs wiki community — the [Brainfuck constants](https://esolangs.org/wiki/Brainfuck_constants) table this claim is measured against (CC0).
- `feelvm` — prior entry in this repository (`known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/`, `n = 114514`, `over-255`), whose recorded `2026-11-03` table fetch corroborates that the live table is unchanged at `oldid=160357`.
- `rdebath` — [crunchingbrains](https://github.com/rdebath/crunchingbrains) brute-force logs (8-bit wrapping prior-art boundary).
- Three fresh-context skeptic panelists (`REPRODUCE`, `NOVELTY`, `CRITERION`) — independent verification reports in `panel/`.
