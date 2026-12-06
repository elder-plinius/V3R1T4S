# Brainfuck constant 100 in 17 instructions (non-wrapping)

## What

For the single constant n = 100 only, the 17-instruction Brainfuck program in object/program.bf (`+[>+++++<-[-<]>]>`) halts in 442 steps using 5 cells (indices 0 through 4, never moving left of cell 0) under strict unsigned 8-bit non-wrapping semantics (all intermediate and final cell values in 0..100) with the pointer on cell 4 holding 100 and all other cells zero, literally meeting the full brainfuck-constants-shorter success criterion (with no enumerated partial win applicable or claimed) by strictly beating every non-wrapping entry listed for n = 100 (smallest 23 instructions at 5 cells, non-soft) in the live table at https://esolangs.org/wiki/Brainfuck_constants (fetched 2026-12-04T01:08:14Z, page sha256 d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4), with no claim of optimality, no claim for any other constant, and no claim for the wrapping category.

(The sentence above states the claim panel's confirmed scope, as recorded in `panel/gate.md`. Honesty gate status: `CONFIRMED_SOLUTION`.)

## Check it yourself

From this folder, in a fresh shell with Python 3 (standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Rough time: under a second on a laptop. The script verifies byte-exactness and alphabet of `object/program.bf`, runs the standalone strict non-wrapping interpreter and checks every field against `object/expected.txt` and `object/metadata.json`, and runs a corruption self-test (a one-instruction mutation of the object must be rejected). See `verify-it-yourself/RECEIPTS.md` for the recorded output and `RUN_IT_YOURSELF.md` for individual commands.

## Compared to

- Table: [esolangs.org/wiki/Brainfuck_constants](https://esolangs.org/wiki/Brainfuck_constants) (esolangs wiki, CC0), section `100`.
- Fetched `2026-12-04T01:08:14Z`, HTTP 200, 136,940 bytes, page sha256 `d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4` (page last edited 25 June 2025, `oldid=160357`; byte-identical to the fetches of `2026-11-29T11:54:08Z` and `2026-11-03T19:45:41Z`, the latter recorded in `known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/`).
- Listed non-wrapping entries for `100`: `(26, 2)`, `(25, 4)`, `(23, 5)` (all non-soft; no `(soft)` entries exist for `100`). Smallest listed non-wrapping count: **23** (at 5 cells, non-soft). The object's **17** instructions (at 5 cells, strict non-wrapping) is strictly below every listed non-wrapping count.
- Object: `+[>+++++<-[-<]>]>` (17 bytes, sha256 `7be1c6610df40f33cda5a0f650b3ca77e68d53e2f68c7ad87d8aa91fff74a71e`).

## Not claimed

- Not claimed: that 17 is the shortest possible non-wrapping program for 100 in general (no optimality proof is claimed in this package).
- Not claimed: any enumerated partial win (`nonwrap-2cell-improvement` covers `128..255`, `exhaustive-optimality` is not claimed, and `over-255` covers constants above 255). This claim stands solely under the bank's main success criterion.
- Not claimed: any improvement in the wrapping category (where the listed entry for 100 is 15 instructions at 2 cells).
- Not claimed: anything about other constants (one object per package).

## Credits

- The esolangs wiki community — the [Brainfuck constants](https://esolangs.org/wiki/Brainfuck_constants) table this claim is measured against (CC0).
- `feelvm` — prior entry in this repository (`known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/`, `n = 114514`, `over-255`), whose recorded `2026-11-03` table fetch corroborates that the live table is unchanged at `oldid=160357`.
- `rdebath` — [crunchingbrains](https://github.com/rdebath/crunchingbrains) brute-force logs (8-bit wrapping prior-art boundary).
- Three fresh-context skeptic panelists (`REPRODUCE`, `NOVELTY`, `CRITERION`) — independent verification reports in `panel/`.
