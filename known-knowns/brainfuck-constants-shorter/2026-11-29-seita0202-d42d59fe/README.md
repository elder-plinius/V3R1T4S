# Brainfuck constant 181 in 18 instructions (non-wrapping)

## What

For the single constant n = 181 only, the 18-instruction Brainfuck program >+[>>++<+<[-<]>>]> in claim/object/program.bf (sha256 d42d59fe631175fa483944d4762a24d78b00295435532abc885b2fc4e5cd7772) halts cleanly in 6795 steps under strict unsigned 8-bit non-wrapping semantics (all cell values in 0..214, unbounded right tape initialized to zero, never moving left of cell 0, pointer span 0..23 = 24 cells visited with cell 0 read once as an unmodified zero-sentinel and 23 cells 1..23 modified, final pointer at cell 22 holding 181, leaving non-zero residue cells cell 20 = 29 and cell 23 = 214), thereby meeting the full brainfuck-constants-shorter success criterion and the verbatim prose of nonwrap-2cell-improvement (while using 24 visited / 23 modified cells rather than 2 and not improving the 2-cell entry (30, 2) at 2 cells) by strictly beating every non-wrapping entry listed for n = 181 (23 (soft) at 5 cells and 25 strict non-soft at 6 cells) in the live snapshot claim/table_evidence_brainfuck_constants.html fetched 2026-11-29T11:54:08Z (sha256 d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4), with no claim of optimality, no claim for any other constant, and no claim in the wrapping category.

(The sentence above is the claim panel's confirmed scope, quoted word for word from `panel/gate.md`. Honesty gate status: `CONFIRMED_PARTIAL`.)

## Check it yourself

From this folder, in a fresh shell with Python 3 (standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Rough time: under a second on a laptop. The script verifies byte-exactness and alphabet of `object/program.bf`, runs the standalone strict non-wrapping interpreter and checks every field against `object/expected.txt` and `object/metadata.json`, and runs a corruption self-test (a one-instruction mutation of the object must be rejected). See `verify-it-yourself/RECEIPTS.md` for the recorded output and `RUN_IT_YOURSELF.md` for individual commands.

## Compared to

- Table: [esolangs.org/wiki/Brainfuck_constants](https://esolangs.org/wiki/Brainfuck_constants) (esolangs wiki, CC0), section `181`.
- Fetched `2026-11-29T11:54:08Z`, HTTP 200, 136,940 bytes, page sha256 `d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4` (page last edited 25 June 2025, `oldid=160357`; byte-identical to the `2026-11-03T19:45:41Z` fetch recorded in `known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/`).
- Listed non-wrapping entries for `181`: `(30, 2)`, `(29, 3)`, `(26, 4)`, `(25, 6)`, `(23, 5) (soft)`. Smallest listed non-wrapping count: **23** `(soft)` (smallest non-soft: **25**). The object's **18** instructions is strictly below every listed non-wrapping count.
- Object: `>+[>>++<+<[-<]>>]>` (18 bytes, sha256 `d42d59fe631175fa483944d4762a24d78b00295435532abc885b2fc4e5cd7772`).

## Not claimed

- Not claimed: that 18 is the shortest possible non-wrapping program for 181 in general (no general optimality proof is claimed in this package).
- Not claimed: a 2-cell non-wrapping improvement. The program uses 24 visited cells (`cells 0..23`, with cell 0 read once as an unmodified zero-sentinel and 23 cells `1..23` modified); it does not improve the listed 2-cell entry `(30, 2)` at 2 cells.
- Not claimed: a clean tape at halt. Two non-zero residue cells remain (`cell 20 = 29` and `cell 23 = 214`); neither the bank criterion nor the esolangs.org page prohibits non-zero residue cells.
- Not claimed: any improvement in the wrapping category (where the listed entry for 181 is 16 instructions at 2 cells).
- Not claimed: anything about other constants. Companion leads found in the same run (`100` in 17; `90`, `176`, `183` in 18; `238` in 19) are not part of this package (one object per package).

## Credits

- The esolangs wiki community — the [Brainfuck constants](https://esolangs.org/wiki/Brainfuck_constants) table this claim is measured against (CC0).
- `feelvm` — prior entry in this repository (`known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/`, `n = 114514`, `over-255`), whose recorded `2026-11-03` table fetch corroborates that the live table is unchanged at `oldid=160357`.
- `rdebath` — [crunchingbrains](https://github.com/rdebath/crunchingbrains) brute-force logs (8-bit wrapping prior-art boundary).
- Three fresh-context skeptic panelists (`REPRODUCE`, `NOVELTY`, `CRITERION`) — independent verification reports in `panel/`.
