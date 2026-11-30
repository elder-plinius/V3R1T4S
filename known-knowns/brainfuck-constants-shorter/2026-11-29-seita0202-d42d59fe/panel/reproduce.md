# REPRODUCE Skeptic Report — `brainfuck-constants-shorter` (`n = 181`, non-wrapping)

context: subagent

## 1. Protocol and Scope

Independent reproduction performed in a fresh, isolated session restricted solely to files inside `claim/`. Before reading `claim/REPRODUCE.md` or `claim/scout_table.md`, only `claim/CLAIM.md`, `claim/object/program.bf`, `claim/object/metadata.json`, and `claim/table_evidence_brainfuck_constants.html` were inspected, and an independent Python 3 checker and analytical derivation were written and executed from the quoted definitions. Only after all independent checks passed were `claim/REPRODUCE.md` and `claim/scout_table.md` read and cross-checked.

## 2. Verbatim Definitions and Snapshot Provenance

### Verbatim success criterion (from `claim/CLAIM.md`)

> A Brainfuck string for some n listed on https://esolangs.org/wiki/Brainfuck_constants (re-fetched live immediately before claiming) such that a reference interpreter with unbounded right tape, 8-bit cells (wrapping only if claimed in the wrapping category), starting at all zeros, halts with the pointer on a cell holding n (mod 256 rules exactly as the page defines), never moves left of the start cell, and whose instruction count is strictly less than the smallest listed count for n in that category (and for numbers > 255, the page's stated cell-size conventions).

### Verbatim page conventions (from `claim/table_evidence_brainfuck_constants.html`, line 41)

> The shortest known Brainfuck code sequences are listed for each constant, along with number of program instructions and cells taken.  Cells for values 0..255 are assumed to be unsigned 8 bits and initialized to zero.  Wrapping indicates that any cell over/underflows are allowed and wrap using normal modular arithmetic. The non-wrapping solutions do not require this though the ones marked with "(soft)" do require cell values outside the 0-255 range (For numbers greater than 255 "soft" means that it uses negative cells). Some methods of representing a number (e.g. as a product of factors) yield several solutions (e.g. by reordering the factors, or by incrementing/clearing in the other direction in wrapping implementations) which are the same length and use the same number of cells. To keep the page length more manageable, we include only one of these isomorphic programs for each number. By convention, to ensure these sequences can be easily dropped into another program, none of the sequences here modify or rely on the contents of any cell to the left of the data pointer's initial location.

### Saved snapshot metadata (from `claim/table_evidence_brainfuck_constants.html`)

- Page title: `Brainfuck constants - Esolang`
- Revision / oldid: `wgRevisionId: 160357` (`wgCurRevisionId: 160357`, permalink `oldid=160357`)
- Last-edited timestamp: `This page was last edited on 25 June 2025, at 15:33.`
- Raw size: `136,940` bytes
- SHA-256: `d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4` (matches `claim/CLAIM.md`, `claim/object/metadata.json`, and `claim/scout_table.md`)

## 3. Independent Checker Execution (Before Reading `claim/REPRODUCE.md`)

An independent Python 3 verifier was run against `claim/object/program.bf`, `claim/object/metadata.json`, and `claim/table_evidence_brainfuck_constants.html` enforcing:
- exact raw bytes, alphabet subset of `+-<>[]`, no trailing newline, balanced brackets;
- unbounded right tape initialized to `0`, initial `ptr = 0`, immediate trap if `ptr < 0`;
- strict unsigned 8-bit non-wrapping (`0 <= tape[i] <= 255` at every step, trapping immediately on overflow or underflow);
- step limit `10,000,000` and two independent executions for determinism;
- full parsing and execution of every entry listed under section `181` in `claim/table_evidence_brainfuck_constants.html`.

### Command output (`sha256sum` + independent Python 3 checker)

```text
d42d59fe631175fa483944d4762a24d78b00295435532abc885b2fc4e5cd7772  claim/object/program.bf
d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4  claim/table_evidence_brainfuck_constants.html
=== RAW FILE CHECKS ===
program_bytes: b'>+[>>++<+<[-<]>>]>'
program_str: >+[>>++<+<[-<]>>]>
byte_len: 18
alphabet_ok: True
has_trailing_newline: False
program_sha256: d42d59fe631175fa483944d4762a24d78b00295435532abc885b2fc4e5cd7772
html_sha256: d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4
html_sha256_matches_metadata: True

=== CLAIMED PROGRAM EXECUTION (STRICT 8-BIT NON-WRAPPING) ===
deterministic_2_runs: True
  status: halted
  length: 18
  final_ptr: 22
  final_val: 181
  min_ptr: 0
  max_ptr: 23
  cells_used: 24
  visited_range: (0, 23)
  cells_modified: 23
  modified_range: (1, 23)
  cell0_visits: 2
  cell0_reads: 1
  cell0_writes: 0
  min_val: 0
  max_val: 214
  steps: 6795
  left_of_origin: False
  final_tape: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 29, 0, 181, 214]
  nonzero: {'20': 29, '22': 181, '23': 214}

=== METADATA CROSS-CHECKS ===
  program: True
  length: True
  n: True
  final_ptr: True
  cells_used: True
  cells_modified: True
  final_tape: True
  nonzero_cells_at_halt: True
  min_cell_value: True
  max_cell_value: True
  steps: True
  left_of_origin: True
  visited_0_23: True
  modified_1_23: True
  cell0_unmodified: True
  cell0_read_once: True

=== SNAPSHOT METADATA ===
title: Brainfuck constants - Esolang
wgRevisionId: 160357
wgCurRevisionId: 160357
lastmod: This page was last edited on 25 June 2025, at 15:33.

=== SECTION 181 ENTRIES ===
  [non-wrapping] len=30 cells=2 code=+++++[>++++++<-]>[<++++++>-]<+
    strict8: status=halted val=181 cells_used=2 min=0 max=181 steps=360
  [non-wrapping] len=29 cells=3 code=++[->++[->+++<]>[-<+++>]<<]>+
    strict8: status=halted val=181 cells_used=3 min=0 max=181 steps=641
  [non-wrapping] len=26 cells=4 code=>+>++[>++++[-<++++++>]<<]>
    strict8: status=halted val=181 cells_used=4 min=0 max=181 steps=365
  [non-wrapping] len=25 cells=6 code=>+>+>++>+[>[-<+++++>]<<]>
    strict8: status=halted val=181 cells_used=6 min=0 max=181 steps=427
  [non-wrapping (soft)] len=23 cells=5 code=>+>->+[>++[-<++++>]<<]>
    strict8: {'status': 'underflow', 'steps': 4, 'ip': 3, 'ptr': 2, 'val': -1}
    unbounded: status=halted val=181 cells_used=5 min=-1 max=181 steps=493
  [wrapping] len=16 cells=2 code=-[>-<-------]>--
    wrap8: status=halted val=181 cells_used=2 steps=808
    strict8: {'status': 'underflow', 'steps': 1, 'ip': 0, 'ptr': 0, 'val': -1}

=== TABLE COMPARISON ===
min_nonwrap_any: 23 matches_metadata: True
min_nonwrap_nonsoft: 25 matches_metadata: True
claimed_beats_any: True (18 < 23, delta=5)
claimed_beats_nonsoft: True (18 < 25, delta=7)
```

Key table findings for `n = 181`:
- All four strict `non-wrapping` entries (lengths 30, 29, 26, 25) halt at `181` in strict 8-bit non-wrapping mode; smallest is `25`.
- The `(soft)` entry `>+>->+[>++[-<++++>]<<]>` (length 23) traps immediately in strict 8-bit non-wrapping mode at step 4 (`ip = 3`, `-` at `ptr = 2`, underflowing `0 -> -1`), and succeeds (`181`) only in unbounded signed-cell mode (`min = -1`, `max = 181`, `493` steps); smallest non-wrapping entry of any kind is `23`.
- The `wrapping` entry `-[>-<-------]>--` (length 16) traps at step 1 in strict 8-bit mode (`0 -> -1` at `ptr = 0`) and is in the separate `wrapping` category.
- The claimed strict non-wrapping program `>+[>>++<+<[-<]>>]>` has length `18`, strictly beating both `23` (by 5 instructions) and `25` (by 7 instructions).

## 4. Analytical Trace and Exact Step-Count Re-Derivation

Program indices: `0:>` `1:+` `2:[` `3:>` `4:>` `5:+` `6:+` `7:<` `8:+` `9:<` `10:[` `11:-` `12:<` `13:]` `14:>` `15:>` `16:]` `17:>`.

### Loop invariant and phase recurrence

After the prefix `>+` (2 steps), `ptr = 1`, `tape = [0, 1, 0, ...]`, and entering `[` at `ip = 2` takes 1 step (total prefix = 3 steps).

At the start of phase `p >= 1`, the pointer sits at `ptr = p`, `tape[0..p-2]` are all `0`, `tape[p+3..]` are all `0`, and the active 4-cell window `(tape[p-1], tape[p], tape[p+1], tape[p+2])` equals `(x, y, z, w)` with `y >= 1` and `w = 0`.

Each outer-loop iteration executes:
1. `>>++<+<` (7 steps): increments `tape[p+2]` by `2`, increments `tape[p+1]` by `1`, returns to `ptr = p`.
2. `[-<]`: scans left decrementing consecutive positive cells by `1` until hitting the first zero cell at distance `d`. This executes `ip = 10` (`[`) once, then `d` iterations of `-`, `<`, `]` (`1 + 3d` steps total).
3. `>>]` (3 steps): moves right by 2 and tests `tape[p - d + 2]`; if nonzero, jumps past `[` to `ip = 3`.

Total per outer-loop iteration is `7 + (1 + 3d) + 3 = 11 + 3d` steps (`14` steps when `d = 1`; `17` steps when `d = 2`). Because `tape[p-2] == 0` (and for `p = 1`, `tape[0] == 0`), `d` is always at most `2`:
- **Case `x = 0`**: `d = 1` (14 steps). Cell `p` decreases by `1`; `[-<]` stops at `tape[p-1] = 0`; `>>` advances pointer to `p + 1` where `tape[p+1] = z + 1 >= 1`, transitioning to phase `p + 1` with `(y - 1, z + 1, w + 2, 0)`. (At `p = 1`, this is the unique read of `tape[0] == 0`; cell `0` is never modified and `ptr` never goes below `0`.)
- **Case `0 < x < y`**: First executes `x` iterations with `d = 2` (`17x` steps), reducing `(x, y, z, w)` to `(0, y - x, z + x, w + 2x)` while keeping `ptr = p` (since `p - 2 + 2 = p`). Then executes 1 iteration of Case `x = 0` (`14` steps), advancing `ptr` to `p + 1` with `(y - x - 1, z + x + 1, w + 2x + 2, 0)`. Note `tape[p-1]` is now `0`, preserving the `tape[p'-2] == 0` invariant for `p' = p + 1`.
- **Case `x >= y` (halting phase)**: Executes `y` iterations with `d = 2` (`17y` steps), transforming `(x, y, z, w)` to `(x - y, 0, z + y, w + 2y)` at `ptr = p`. The outer `]` tests `tape[p] = 0` and exits; the trailing `>` (1 step) moves `ptr` to `p + 1` (holding `z + y`) and halts.

### Exact phase table verified 1-to-1 against empirical execution

```text
 p |       (x,y,z,w) in |  d2 | d1 |     action | next_p | cum_steps
----------------------------------------------------------------------
 1 |       (0, 1, 0, 0) |   0 |  1 |    advance |      2 |        17
 2 |       (0, 1, 2, 0) |   0 |  1 |    advance |      3 |        31
 3 |       (0, 3, 2, 0) |   0 |  1 |    advance |      4 |        45
 4 |       (2, 3, 2, 0) |   2 |  1 |    advance |      5 |        93
 5 |       (0, 5, 6, 0) |   0 |  1 |    advance |      6 |       107
 6 |       (4, 7, 2, 0) |   4 |  1 |    advance |      7 |       189
 7 |      (2, 7, 10, 0) |   2 |  1 |    advance |      8 |       237
 8 |      (4, 13, 6, 0) |   4 |  1 |    advance |      9 |       319
 9 |     (8, 11, 10, 0) |   8 |  1 |    advance |     10 |       469
10 |     (2, 19, 18, 0) |   2 |  1 |    advance |     11 |       517
11 |     (16, 21, 6, 0) |  16 |  1 |    advance |     12 |       803
12 |     (4, 23, 34, 0) |   4 |  1 |    advance |     13 |       885
13 |    (18, 39, 10, 0) |  18 |  1 |    advance |     14 |      1205
14 |    (20, 29, 38, 0) |  20 |  1 |    advance |     15 |      1559
15 |     (8, 59, 42, 0) |   8 |  1 |    advance |     16 |      1709
16 |    (50, 51, 18, 0) |  50 |  1 |    advance |     17 |      2573
17 |    (0, 69, 102, 0) |   0 |  1 |    advance |     18 |      2587
18 |    (68, 103, 2, 0) |  68 |  1 |    advance |     19 |      3757
19 |   (34, 71, 138, 0) |  34 |  1 |    advance |     20 |      4349
20 |   (36, 173, 70, 0) |  36 |  1 |    advance |     21 |      4975
21 |  (136, 107, 74, 0) | 107 |  0 |    HALT+ > |     22 |      6795
----------------------------------------------------------------------
Total d=1 outer iters: 20
Total d=2 outer iters: 383
Total outer iters: 403 (sum d = 786)
Total steps = 3 + 14*20 + 17*383 + 1 = 6795
Final pointer = 22, tape[20]=29, tape[21]=0, tape[22]=181, tape[23]=214
```

Empirical 1-to-1 verification output:

```text
All 21 phase entry states (x, y, z, w, cum_steps) match empirical trace 100%!
sum_x (p=1..20) = 276, final_y (p=21) = 107, total d2 = 383
Final state at p=21 (cells 20..23): (29, 0, 181, 214), total steps = 6795 == 6795
```

- Exact step count: `3 + 20 * 14 + 383 * 17 + 1 = 3 + 280 + 6511 + 1 = 6795` (equivalently `4 + 11 * 403 + 3 * 786 = 6795`).
- Exact value bounds: decrements occur only on strictly positive cells (`min = 0`); the peak cell value across all 21 phases is `tape[23] = 2 * 107 = 214 <= 255` (`max = 214`).
- Exact tape bounds: `ptr` ranges over `0..23` (`24` cells visited; `23` cells `1..23` modified; cell `0` visited twice, read once as `0`, written `0` times; `left_of_origin = False`).

## 5. Cross-Check Against `claim/REPRODUCE.md` and `claim/scout_table.md`

After completing Sections 2–4, `claim/REPRODUCE.md` and `claim/scout_table.md` were read, and the exact reproduction one-liner from `claim/REPRODUCE.md` was executed inside `claim/` along with `wc -c`:

```text
    18 object/program.bf
136940 table_evidence_brainfuck_constants.html
136958 total
PASS len=18 val=181 ptr=22 cells=24 steps=6795 tape=[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 29, 0, 181, 214]
```

Every metric in `claim/CLAIM.md`, `claim/object/metadata.json`, `claim/REPRODUCE.md`, and `claim/scout_table.md` agrees identically with zero mismatches.

## 6. Verdict

All raw artifacts are present and hash-verified; execution is deterministic; every metric and analytical proof step checks out identically; and the 18-instruction strict 8-bit non-wrapping program `>+[>>++<+<[-<]>>]>` strictly beats every listed non-wrapping entry for `n = 181` on the saved live snapshot (23 `(soft)`, 25 non-soft).

pass: true
