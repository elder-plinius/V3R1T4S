# Brainfuck constant 238 in 19 instructions (non-wrapping)

## What

The 19-instruction Brainfuck program in `claim/object/program.bf` (`+[->++++++[+<]>--]>`) halts in 906 steps using 5 cells (cells 0 through 4, never moving left of cell 0) under strict unsigned 8-bit non-wrapping semantics (cell values within 0 through 238) with the pointer on cell 4 holding 238 and all other cells zero, literally meeting the full `brainfuck-constants-shorter` success criterion (and the verbatim prose of `nonwrap-2cell-improvement`, while using 5 cells rather than 2) by strictly beating every non-wrapping entry listed for n = 238 (smallest overall 25 `(soft)` at 5 cells, smallest non-soft 26 at 6 cells, and 5-cell non-soft 27) in the on-file live snapshot `claim/table_evidence_brainfuck_constants.html` fetched 2026-11-29T11:54:08Z (sha256 `d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4`), without establishing optimality or claims for any other constant or for the wrapping category.

(The sentence above is the claim panel's confirmed scope, quoted word for word from `panel/gate.md`. Honesty gate status: `CONFIRMED_PARTIAL`.)

## Check it yourself

From this folder, in a fresh shell with Python 3 (standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Rough time: under a second on a laptop. The script verifies byte-exactness and alphabet of `object/program.bf`, runs the standalone strict non-wrapping interpreter and checks every field against `object/expected.txt` and `object/metadata.json`, and runs a corruption self-test (a one-instruction mutation of the object must be rejected). See `verify-it-yourself/RECEIPTS.md` for the recorded output and `RUN_IT_YOURSELF.md` for individual commands.

## Compared to

- Table: [esolangs.org/wiki/Brainfuck_constants](https://esolangs.org/wiki/Brainfuck_constants) (esolangs wiki, CC0), section `238`.
- Fetched `2026-11-29T11:54:08Z`, HTTP 200, 136,940 bytes, page sha256 `d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4` (page last edited 25 June 2025, `oldid=160357`; byte-identical to the `2026-11-03T19:45:41Z` fetch recorded in `known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/`).
- Listed non-wrapping entries for `238`: `(32, 2)`, `(30, 3)`, `(28, 4)`, `(27, 5)`, `(27, 4) (soft)`, `(26, 6)`, `(25, 5) (soft)`. Smallest listed non-wrapping count: **25** `(soft)` (smallest non-soft: **26**; listed 5-cell non-soft: **27**). The object's **19** instructions is strictly below every listed non-wrapping count.
- Object: `+[->++++++[+<]>--]>` (19 bytes, sha256 `7bbb87add53f04db1348a68cebdfbc321b2a0051b923bc58c26afacd801570b6`).

## Not claimed

- Not claimed: that 19 is the shortest possible non-wrapping program for 238 in general (no general optimality proof is claimed in this package).
- Not claimed: a 2-cell non-wrapping improvement. The program uses 5 cells (`cells 0..4`); it does not improve the listed 2-cell entry `(32, 2)`.
- Not claimed: any improvement in the wrapping category (where listed entries for 238 are 18 instructions at 1 cell and 15 instructions at 2 cells).
- Not claimed: anything about other constants. Companion leads found in the same run (`100` in 17; `90`, `176`, `181`, `183` in 18) are not part of this package (one object per package).

## Credits

- The esolangs wiki community — the [Brainfuck constants](https://esolangs.org/wiki/Brainfuck_constants) table this claim is measured against (CC0).
- `feelvm` — prior entry in this repository (`known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/`, `n = 114514`, `over-255`), whose recorded `2026-11-03` table fetch corroborates that the live table is unchanged at `oldid=160357`.
- `rdebath` — [crunchingbrains](https://github.com/rdebath/crunchingbrains) brute-force logs (8-bit wrapping prior-art boundary).
- Three fresh-context skeptic panelists (`REPRODUCE`, `NOVELTY`, `CRITERION`) — independent verification reports in `panel/`.
