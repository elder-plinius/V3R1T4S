# Brainfuck constant 176 in 18 instructions (non-wrapping)

## What

The 18-instruction Brainfuck program in `claim/object/program.bf` (`>++[>++++<[-<]>>]>`) halts in 1456 steps under strict unsigned 8-bit non-wrapping semantics (all cell values stay within `0..176`, pointer span `0..9` = 10 cells visited with cell 0 read twice as an unmodified zero-sentinel and 9 cells `1..9` modified, never moving left of cell 0) with the final pointer on cell 9 holding `176` and one non-zero residue cell (`cell 7 = 17`), literally meeting the full `brainfuck-constants-shorter` success criterion and the verbatim prose of `nonwrap-2cell-improvement` (while using 10 visited / 9 modified cells rather than 2 and not improving the 2-cell entry `(30, 2)` at 2 cells) by strictly beating every non-wrapping entry listed for `n = 176` (`23` `(soft)` at 5 cells and `25` strict non-soft at 4 cells) in the on-file live snapshot `claim/table_evidence_brainfuck_constants.html` fetched `2026-11-29T11:54:08Z` (sha256 `d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4`), with no claim of optimality, no claim for any other constant, and no claim in the wrapping category.

(The sentence above is the claim panel's confirmed scope, quoted word for word from `panel/gate.md`. Honesty gate status: `CONFIRMED_PARTIAL`.)

## Check it yourself

From this folder, in a fresh shell with Python 3 (standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Rough time: under a second on a laptop. The script verifies byte-exactness and alphabet of `object/program.bf`, runs the standalone strict non-wrapping interpreter and checks every field against `object/expected.txt` and `object/metadata.json`, and runs a corruption self-test (a one-instruction mutation of the object must be rejected). See `verify-it-yourself/RECEIPTS.md` for the recorded output and `RUN_IT_YOURSELF.md` for individual commands.

## Compared to

- Table: [esolangs.org/wiki/Brainfuck_constants](https://esolangs.org/wiki/Brainfuck_constants) (esolangs wiki, CC0), section `176`.
- Fetched `2026-11-29T11:54:08Z`, HTTP 200, 136,940 bytes, page sha256 `d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4` (page last edited 25 June 2025, `oldid=160357`; byte-identical to the `2026-11-03T19:45:41Z` fetch recorded in `known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/`).
- Listed non-wrapping entries for `176`: `(30, 2)`, `(25, 4)`, `(23, 5) (soft)`. Smallest listed non-wrapping count: **23** `(soft)` (smallest non-soft: **25**). The object's **18** instructions is strictly below every listed non-wrapping count.
- Object: `>++[>++++<[-<]>>]>` (18 bytes, sha256 `075c058e292cf78a224c0d6afe73c94ec6857c347afb84ffbe28fc2d34375f1e`).

## Not claimed

- Not claimed: that 18 is the shortest possible non-wrapping program for 176 in general (no general optimality proof is claimed in this package).
- Not claimed: a 2-cell non-wrapping improvement. The program visits 10 cells (`cells 0..9`, modifying 9 cells `1..9`); it does not improve the listed 2-cell entry `(30, 2)`.
- Not claimed: a clean zero-residue tape at halt. Cell 7 retains residue `17` at halt (`final_tape = [0, 0, 0, 0, 0, 0, 0, 17, 0, 176]`), which neither the bank criterion nor the esolangs.org page convention prohibits.
- Not claimed: any improvement in the wrapping category (where listed entries for 176 are 15 instructions at 2 cells and 14 instructions at 3 cells).
- Not claimed: anything about other constants. Companion leads found in the same run (`238` in 19; `100` in 17; `90`, `181`, `183` in 18) are not part of this package (one object per package).

## Credits

- The esolangs wiki community — the [Brainfuck constants](https://esolangs.org/wiki/Brainfuck_constants) table this claim is measured against (CC0).
- `feelvm` — prior entry in this repository (`known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/`, `n = 114514`, `over-255`), whose recorded `2026-11-03` table fetch corroborates that the live table is unchanged at `oldid=160357`.
- `rdebath` — [crunchingbrains](https://github.com/rdebath/crunchingbrains) brute-force logs (8-bit wrapping prior-art boundary).
- Three fresh-context skeptic panelists (`REPRODUCE`, `NOVELTY`, `CRITERION`) — independent verification reports in `panel/`.
