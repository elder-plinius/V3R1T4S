# REPRODUCE Skeptic Report

context: subagent
role: REPRODUCE
target_id: brainfuck-constants-shorter
partial_win_id: nonwrap-2cell-improvement

## 1. Quoted Definitions and Conventions

From `claim/CLAIM.md` (verbatim success criterion):

> A Brainfuck string for some n listed on https://esolangs.org/wiki/Brainfuck_constants (re-fetched live immediately before claiming) such that a reference interpreter with unbounded right tape, 8-bit cells (wrapping only if claimed in the wrapping category), starting at all zeros, halts with the pointer on a cell holding n (mod 256 rules exactly as the page defines), never moves left of the start cell, and whose instruction count is strictly less than the smallest listed count for n in that category (and for numbers > 255, the page's stated cell-size conventions).

From `claim/table_evidence_brainfuck_constants.html` (parsed directly from the saved snapshot before reading `claim/REPRODUCE.md` or `claim/scout_table.md`):

> The shortest known Brainfuck code sequences are listed for each constant, along with number of program instructions and cells taken. Cells for values 0..255 are assumed to be unsigned 8 bits and initialized to zero. Wrapping indicates that any cell over/underflows are allowed and wrap using normal modular arithmetic. The non-wrapping solutions do not require this though the ones marked with "(soft)" do require cell values outside the 0-255 range (For numbers greater than 255 "soft" means that it uses negative cells). ... By convention, to ensure these sequences can be easily dropped into another program, none of the sequences here modify or rely on the contents of any cell to the left of the data pointer's initial location.

Page metadata observed inside `claim/table_evidence_brainfuck_constants.html`:
- Title: `Brainfuck constants - Esolang`
- Revision: `oldid=160357`
- Last edited: `This page was last edited on 25 June 2025, at 15:33.`

## 2. Independent File Integrity and Program Verification

Before reading `claim/REPRODUCE.md` or `claim/scout_table.md`, an independent checker was written directly from the quoted definitions above and executed against `claim/object/program.bf`, `claim/object/metadata.json`, and `claim/table_evidence_brainfuck_constants.html`.

### 2.1 Hashes and Exact Byte Sizes

Command output (`sha256sum` and `wc -c` from the run root):

```text
7bbb87add53f04db1348a68cebdfbc321b2a0051b923bc58c26afacd801570b6  claim/object/program.bf
d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4  claim/table_evidence_brainfuck_constants.html
    19 claim/object/program.bf
136940 claim/table_evidence_brainfuck_constants.html
136959 total
```

- `claim/object/program.bf` is exactly 19 raw bytes (`b'+[->++++++[+<]>--]>'`) with no trailing newline, whitespace, comments, or non-Brainfuck characters.
- `claim/table_evidence_brainfuck_constants.html` is exactly 136,940 bytes and its SHA-256 `d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4` matches `claim/CLAIM.md`, `claim/object/metadata.json`, and `claim/scout_table.md`.

### 2.2 Independent Strict Non-Wrapping Execution and Determinism Check

The independent Python interpreter enforces:
- Alphabet strictly contained in `+-<>[]`, balanced brackets, zero trailing bytes.
- Unbounded right tape initialized to `[0]`, pointer starting at `0`.
- Strict `ptr >= 0` at every step (fails immediately if `<` is executed when `ptr == 0`).
- Strict 8-bit non-wrapping cells (`0 <= tape[i] <= 255` at every step; fails immediately on overflow or underflow).
- Step cap of 10,000,000 steps.
- Executed twice to verify determinism.

Actual command output:

```text
raw_bytes: b'+[->++++++[+<]>--]>'
byte_len: 19
sha256: 7bbb87add53f04db1348a68cebdfbc321b2a0051b923bc58c26afacd801570b6
bracket_pairs: {10: 13, 13: 10, 1: 17, 17: 1}
deterministic: True
program: +[->++++++[+<]>--]>
length: 19
value: 238
final_ptr: 4
cells_used: 5
final_tape: [0, 0, 0, 0, 238]
min_cell_value: 0
max_cell_value: 238
min_ptr: 0
max_ptr: 4
left_of_origin: False
steps: 906
metadata_checks: {'program': True, 'length': True, 'n': True, 'final_ptr': True, 'cells_used': True, 'final_tape': True, 'min_cell_value': True, 'max_cell_value': True, 'steps': True, 'left_of_origin': True}
outer_loop_iterations: 48
```

Every claimed property in `claim/CLAIM.md` and `claim/object/metadata.json` matches with zero discrepancies.

## 3. Analytical Re-Derivation of Full Execution

Index the 19 instructions of `+[->++++++[+<]>--]>` from `0` to `18`:

```text
pc:  0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18
op:  +  [  -  >  +  +  +  +  +  +  [  +  <  ]  >  -  -  ]  >
```

Matched brackets: `(1, 17)` and `(10, 13)`. Under standard Brainfuck semantics, `[` enters `pc + 1` if `tape[ptr] != 0` and jumps to `match[pc] + 1` otherwise; `]` jumps back to `match[pc] + 1` if `tape[ptr] != 0` and exits to `pc + 1` otherwise.

### Initialization (`pc = 0..1`)
- Step 1 (`pc = 0`, `+`): `tape[0]` becomes `1` (`ptr = 0`).
- Step 2 (`pc = 1`, `[`): `tape[0] = 1 != 0`, enters outer loop body at `pc = 2`.
- State at first outer loop entry: `step = 2`, `ptr = 0`, `tape = [1]`.

### Loop Invariant and Transition Law
Consider any outer loop iteration starting at `pc = 2` with `ptr = p >= 0`, `tape[p] = x >= 1`, `tape[p + 1] = y >= 0`, and all cells at indices strictly less than `p` equal to `0`.

**Case A (`x = 1`):**
1. `pc = 2` (`-`): `tape[p]` becomes `0` (1 step).
2. `pc = 3` (`>`): `ptr` moves to `p + 1` (1 step).
3. `pc = 4..9` (`++++++`): `tape[p + 1]` becomes `y + 6` (6 steps).
4. `pc = 10` (`[`): `tape[p + 1] = y + 6 > 0`, enters inner loop (1 step).
5. `pc = 11` (`+`): `tape[p + 1]` becomes `y + 7` (1 step).
6. `pc = 12` (`<`): `ptr` moves to `p >= 0` (1 step).
7. `pc = 13` (`]`): `tape[p] = 0`, exits inner loop to `pc = 14` (1 step).
8. `pc = 14` (`>`): `ptr` moves to `p + 1` (1 step).
9. `pc = 15..16` (`--`): `tape[p + 1]` becomes `y + 5` (2 steps).
10. `pc = 17` (`]`): `tape[p + 1] = y + 5 > 0`, jumps to `pc = 2` (1 step).

- Cost: `1 + 1 + 6 + 1 + 1 + 1 + 1 + 1 + 2 + 1 = 16` steps.
- Effect: `ptr` advances `p -> p + 1`, `tape[p]` becomes `0` (preserving the zero-prefix invariant), `tape[p + 1]` becomes `y + 5` (peaking transiently at `y + 7`). Minimum pointer visited is `p >= 0`.

**Case B (`x >= 2`, with `p >= 1` and `tape[p - 1] = 0`):**
1. `pc = 2` (`-`): `tape[p]` becomes `x - 1 >= 1` (1 step).
2. `pc = 3` (`>`): `ptr` moves to `p + 1` (1 step).
3. `pc = 4..9` (`++++++`): `tape[p + 1]` becomes `y + 6` (6 steps).
4. `pc = 10` (`[`): `tape[p + 1] = y + 6 > 0`, enters inner loop (1 step).
5. Inner pass 1 (`pc = 11..13`): `tape[p + 1]` becomes `y + 7`, `ptr` moves to `p`, `tape[p] = x - 1 >= 1` jumps back to `pc = 11` (3 steps).
6. Inner pass 2 (`pc = 11..13`): `tape[p]` becomes `x`, `ptr` moves to `p - 1 >= 0`, `tape[p - 1] = 0` exits inner loop to `pc = 14` (3 steps).
7. `pc = 14` (`>`): `ptr` moves back to `p` (1 step).
8. `pc = 15..16` (`--`): `tape[p]` becomes `x - 2` (2 steps).
9. `pc = 17` (`]`): jumps to `pc = 2` if `x - 2 > 0`, or exits outer loop to `pc = 18` if `x - 2 = 0` (1 step).

- Cost: `1 + 1 + 6 + 1 + 3 + 3 + 1 + 2 + 1 = 19` steps.
- Effect: `ptr` remains `p`, `tape[p]` decreases `x -> x - 2` (staying in `[x - 2, x]`), `tape[p + 1]` increases `y -> y + 7`, and `tape[p - 1]` stays `0`. Minimum pointer visited is `p - 1 >= 0`.

For any odd starting value `v = 2k + 1` at `p >= 0` with `tape[p + 1] = 0`, the machine executes `k` Case B iterations followed by `1` Case A iteration, advancing to `p + 1` with `tape[p] = 0` and `tape[p + 1] = 7k + 5`. For an even starting value `v = 2k` at `p >= 1` with `tape[p + 1] = 0`, it executes `k` Case B iterations and exits the outer loop at `ptr = p` with `tape[p] = 0` and `tape[p + 1] = 7k`.

### Phase-by-Phase Trace and Exact Step Count

| Phase | Active cell `p` | Entry state | Iterations | Exit state | Transient peak cell value | Steps in phase | Cumulative steps |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Init | `0` | `tape = [0]` | `+[` | `ptr = 0`, `tape = [1]` | `1` | `2` | `2` |
| Phase 0 | `0` | `v = 1` (odd, `k = 0`) | `1` Case A | `ptr = 1`, `tape = [0, 5]` | `tape[1] = 7` | `16` | `18` |
| Phase 1 | `1` | `v = 5` (odd, `k = 2`) | `2` Case B + `1` Case A | `ptr = 2`, `tape = [0, 0, 19]` | `tape[2] = 21` | `2*19 + 16 = 54` | `72` |
| Phase 2 | `2` | `v = 19` (odd, `k = 9`) | `9` Case B + `1` Case A | `ptr = 3`, `tape = [0, 0, 0, 68]` | `tape[3] = 70` | `9*19 + 16 = 187` | `259` |
| Phase 3 | `3` | `v = 68` (even, `k = 34`) | `34` Case B (halts loop) | `ptr = 3`, `tape = [0, 0, 0, 0, 238]` | `tape[4] = 238` | `34*19 = 646` | `905` |
| Final | `3 -> 4` | `pc = 18` (`>`) | `1` op | `ptr = 4`, `tape = [0, 0, 0, 0, 238]` | `238` | `1` | `906` |

- Total steps: `2 + 3*16 + 45*19 + 1 = 2 + 48 + 855 + 1 = 906`.
- Total outer iterations: `3 + 45 = 48`.
- Global cell bounds: `0 <= tape[i] <= 238 <= 255` at every step (no underflow, no overflow, strictly non-wrapping).
- Global pointer bounds: `0 <= ptr <= 4` at every step (`cells_used = 5`, `left_of_origin = False`).
- Final value under pointer: `tape[4] = 7 * 34 = 238`.

Every intermediate checkpoint matches the empirical trace from the independent interpreter (`iter 0: step=2`, `iter 1: step=18`, `iter 4: step=72`, `iter 14: step=259`, `iter 47: step=886`, halt at `step=906`).

## 4. Independent Verification of Section 238 in Saved Table Snapshot

Section `238` in `claim/table_evidence_brainfuck_constants.html` (unique occurrence of `id="238"`) lists 9 programs: 5 strict `non-wrapping`, 2 `non-wrapping (soft)`, and 2 `wrapping`. Every single program was parsed, instruction-counted, and executed independently in its category's mode (with `(soft)` entries also tested in strict 8-bit mode to confirm why they are marked `(soft)`).

Actual command output:

```text
len=32 cells= 2 cat=non-wrapping         mode=strict8   val=238 min_c= 0 max_c=238 steps= 439 | +++++[>+++++++<-]>-[<+++++++>-]<
len=30 cells= 3 cat=non-wrapping         mode=strict8   val=238 min_c= 0 max_c=240 steps=1400 | ++++[->[->+<]>++[-<+++>]<<]>--
len=28 cells= 4 cat=non-wrapping         mode=strict8   val=238 min_c= 0 max_c=239 steps= 444 | >+>++[>++++[-<+++++++>]<<]>-
len=27 cells= 5 cat=non-wrapping         mode=strict8   val=238 min_c= 0 max_c=238 steps= 543 | >+++>+>+++[>+[-<+++++>]<<]>
len=27 cells= 4 cat=non-wrapping (soft)  mode=unbounded val=238 min_c=-1 max_c=238 steps= 444 | strict8=UNDERFLOW | >->+[+>++++[-<+++++++>]<<]>
len=26 cells= 6 cat=non-wrapping         mode=strict8   val=238 min_c= 0 max_c=238 steps= 644 | >+>++>+>++[+>[-<++++>]<<]>
len=25 cells= 5 cat=non-wrapping (soft)  mode=unbounded val=238 min_c=-1 max_c=238 steps= 545 | strict8=UNDERFLOW | >+>->+[++>+[-<+++++>]<<]>
len=18 cells= 1 cat=wrapping             mode=wrap8     val=238 min_c= 0 max_c=255 steps=  18 | ------------------
len=15 cells= 2 cat=wrapping             mode=wrap8     val=238 min_c= 0 max_c=255 steps=  35 | ---[>------<+]>
min_nonwrap_any: 25
min_nonwrap_nonsoft: 26
beats_any: True beats_nonsoft: True
```

Summary against the saved table snapshot for `n = 238`:
- Every listed instruction count and cell count in section `238` is exact and every listed program computes `238` under its category semantics.
- Shortest listed non-wrapping entry (any, including `(soft)`): `25` instructions (`5` cells, `(soft)`).
- Shortest listed strict non-wrapping entry (non-soft): `26` instructions (`6` cells); shortest strict non-wrapping at `5` cells: `27` instructions.
- Claimed program (`claim/object/program.bf`): `19` instructions, `5` cells, strict 8-bit non-wrapping (`0 <= cell <= 238`).
- `19 < 25` (beats shortest listed non-wrapping including `(soft)` by 6 instructions at the same 5 cells) and `19 < 26` (beats shortest listed strict non-wrapping by 7 instructions while also using fewer cells, 5 vs 6).

## 5. Cross-Check Against Author's Reproduction Command

Only after completing Sections 2–4 above were `claim/REPRODUCE.md` and `claim/scout_table.md` read. Running the exact Python one-liner from `claim/REPRODUCE.md` inside `claim/` produces:

```text
PASS len=19 val=238 ptr=4 cells=5 steps=906 tape=[0, 0, 0, 0, 238]
```

This matches the independent checker on every reported metric (`len=19`, `val=238`, `ptr=4`, `cells=5`, `steps=906`, `tape=[0, 0, 0, 0, 238]`). (Minor observation: the one-liner in `claim/REPRODUCE.md` calls `.strip()` and omits an explicit `steps < 10_000_000` guard; our independent checker verified exact raw bytes without `.strip()` and enforced the 10,000,000-step cap explicitly.)

## 6. Verdict

All saved files are present, hashes and byte sizes match, the 19-instruction Brainfuck witness is strictly valid, deterministic, non-wrapping in `[0, 238]`, never moves left of cell 0, halts at `ptr = 4` with `tape = [0, 0, 0, 0, 238]` in 906 steps (independently executed and analytically re-derived step-for-step), and strictly beats every listed non-wrapping count for `n = 238` in `claim/table_evidence_brainfuck_constants.html` (19 vs 25 `(soft)` / 26 non-soft).

pass: true
