# Brainfuck constant 90 in 18 instructions (non-wrapping)

## What

The 18-instruction Brainfuck program in `claim/object/program.bf` (`>>+[>++<[-<<]>>>]>`) halts in 6012 steps using 24 cells (pointer span cells 0 through 23, with 22 cells modified spanning 2 through 23 and never moving left of cell 0) under strict unsigned 8-bit non-wrapping semantics (all cell values remaining within 0 through 108, with zero underflows and zero overflows) with the pointer on cell 22 holding 90 and nonzero residue in cells 20 = 14 and 23 = 108, literally meeting the full `brainfuck-constants-shorter` success criterion (with no partial win applying) by strictly beating every non-wrapping entry listed for `n = 90` (smallest 23 instructions at 5 cells, non-soft) in the on-file live snapshot `claim/table_evidence_brainfuck_constants.html` fetched `2026-11-29T11:54:08Z` (sha256 `d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4`), without establishing optimality or any claim for another constant or for the wrapping category.

(The sentence above is the claim panel's confirmed scope, quoted word for word from `panel/gate.md`. Honesty gate status: `CONFIRMED_SOLUTION`.)

## Check it yourself

From this folder, in a fresh shell with Python 3 (standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Rough time: under a second on a laptop. The script verifies byte-exactness and alphabet of `object/program.bf`, runs the standalone strict non-wrapping interpreter and checks every field against `object/expected.txt` and `object/metadata.json` (18 instructions, 6012 steps, final pointer cell 22 holding 90, pointer span 0..23, cell values 0..108), and runs a corruption self-test (a one-instruction mutation of the object must be rejected). See `verify-it-yourself/RECEIPTS.md` for the recorded output and `RUN_IT_YOURSELF.md` for individual commands.

## Compared to

- Table: [esolangs.org/wiki/Brainfuck_constants](https://esolangs.org/wiki/Brainfuck_constants) (esolangs wiki, CC0), section `90`.
- Fetched `2026-11-29T11:54:08Z`, HTTP 200, 136,940 bytes, page sha256 `d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4` (page last edited 25 June 2025, `oldid=160357`; byte-identical to the `2026-11-03T19:45:41Z` fetch recorded in `known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/`).
- Listed non-wrapping entries for `90`: `(25, 2)`, `(24, 4)`, `(23, 5)` (all non-soft; no `(soft)` entries exist for `90`). Smallest listed non-wrapping count: **23** (at 5 cells, non-soft). The object's **18** instructions (at 24 cells, pointer span `0..23`, 22 modified cells spanning `2..23`, final pointer cell 22 holding 90 with nonzero residue `20 = 14` and `23 = 108`, strict non-wrapping) is strictly below every listed non-wrapping count by 5 instructions.
- Object: `>>+[>++<[-<<]>>>]>` (18 bytes, sha256 `3de22463ce1c3f743eb7d17f18405ba6d0fb51dc293dcf1fa0ec326bdb86df7b`).

## Not claimed

- Not claimed: that 18 is the shortest possible non-wrapping program for 90 in general (no optimality proof is claimed in this package).
- Not claimed: a clean tape or minimal cell count (the program uses 24 cells spanning `0..23` and leaves nonzero residue in cells `20 = 14` and `23 = 108`, both permitted by the bank criterion and the esolangs page conventions).
- Not claimed: any enumerated partial win (`nonwrap-2cell-improvement` covers `128..255`, `exhaustive-optimality` is not claimed, and `over-255` covers constants above 255). This claim stands solely under the bank's main success criterion.
- Not claimed: any improvement in the wrapping category (where the listed entries for 90 are 15 instructions at 2 cells and 14 instructions at 4 cells).
- Not claimed: anything about other constants (one object per package).

## Credits

- The esolangs wiki community — the [Brainfuck constants](https://esolangs.org/wiki/Brainfuck_constants) table this claim is measured against (CC0).
- `feelvm` — prior entry in this repository (`known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/`, `n = 114514`, `over-255`), whose recorded `2026-11-03` table fetch corroborates that the live table is unchanged at `oldid=160357`.
- `rdebath` — [crunchingbrains](https://github.com/rdebath/crunchingbrains) brute-force logs (8-bit wrapping prior-art boundary).
- Three fresh-context skeptic panelists (`REPRODUCE`, `NOVELTY`, `CRITERION`) — independent verification reports in `panel/`.
