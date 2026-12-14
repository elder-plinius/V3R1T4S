# REPRODUCE Skeptic Report — `n = 183` (`brainfuck-constants-shorter`)

context: subagent

## 1. Independent Order of Operations

Before reading `claim/REPRODUCE.md` or `claim/scout_table.md`, I read `claim/CLAIM.md`, `claim/object/program.bf`, `claim/object/metadata.json`, and `claim/table_evidence_brainfuck_constants.html`, verified file sizes/hashes/raw bytes, wrote and ran an independent strict non-wrapping Brainfuck interpreter from the quoted definition, analytically re-derived the execution trace and exact step count, and independently parsed and executed every listed program in section `183` of the saved HTML snapshot. Only after completing those checks did I read `claim/REPRODUCE.md` and `claim/scout_table.md` to cross-check the author's reproduction script and table metadata.

---

## 2. Quoted Definitions and Source Revision Metadata

### Verbatim success criterion (from `claim/CLAIM.md`)

> A Brainfuck string for some n listed on https://esolangs.org/wiki/Brainfuck_constants (re-fetched live immediately before claiming) such that a reference interpreter with unbounded right tape, 8-bit cells (wrapping only if claimed in the wrapping category), starting at all zeros, halts with the pointer on a cell holding n (mod 256 rules exactly as the page defines), never moves left of the start cell, and whose instruction count is strictly less than the smallest listed count for n in that category (and for numbers > 255, the page's stated cell-size conventions).

### Verbatim partial win (from `claim/CLAIM.md`)

> `nonwrap-2cell-improvement`: Improve any non-wrapping entry for n in 128..255.

(`n = 183` satisfies `128 <= 183 <= 255`.)

### Verbatim page conventions (from `claim/table_evidence_brainfuck_constants.html`, line 41)

> The shortest known Brainfuck code sequences are listed for each constant, along with number of program instructions and cells taken.  Cells for values 0..255 are assumed to be unsigned 8 bits and initialized to zero.  Wrapping indicates that any cell over/underflows are allowed and wrap using normal modular arithmetic. The non-wrapping solutions do not require this though the ones marked with "(soft)" do require cell values outside the 0-255 range (For numbers greater than 255 "soft" means that it uses negative cells). Some methods of representing a number (e.g. as a product of factors) yield several solutions (e.g. by reordering the factors, or by incrementing/clearing in the other direction in wrapping implementations) which are the same length and use the same number of cells. To keep the page length more manageable, we include only one of these isomorphic programs for each number. By convention, to ensure these sequences can be easily dropped into another program, none of the sequences here modify or rely on the contents of any cell to the left of the data pointer's initial location.

### Saved HTML revision metadata (`claim/table_evidence_brainfuck_constants.html`)

- `<title>`: `Brainfuck constants - Esolang`
- MediaWiki revision IDs (`wgRevisionId` / `wgCurRevisionId` / permalink `oldid`): `160357`
- Last edited (`#footer-info-lastmod`): `This page was last edited on 25 June 2025, at 15:33.`

---

## 3. Exact File Sizes, SHA-256 Hashes, and Raw Byte Inspection

Command (executed from the candidate root):

```bash
sha256sum claim/object/program.bf claim/table_evidence_brainfuck_constants.html && wc -c claim/object/program.bf claim/table_evidence_brainfuck_constants.html
```

Observed output:

```text
5648559268388552985a88dac4c24f7165bfa1b3078d524a83e4f2d49ae0c37f  claim/object/program.bf
d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4  claim/table_evidence_brainfuck_constants.html
    18 claim/object/program.bf
136940 claim/table_evidence_brainfuck_constants.html
136958 total
```

Raw byte inspection of `claim/object/program.bf` via `python3`:

```text
len: 18
repr: b'+[->++++[>+<<]>-]>'
hex: 2b 5b 2d 3e 2b 2b 2b 2b 5b 3e 2b 3c 3c 5d 3e 2d 5d 3e
bytes: [(0, 43, '0x2b', '+'), (1, 91, '0x5b', '['), (2, 45, '0x2d', '-'), (3, 62, '0x3e', '>'), (4, 43, '0x2b', '+'), (5, 43, '0x2b', '+'), (6, 43, '0x2b', '+'), (7, 43, '0x2b', '+'), (8, 91, '0x5b', '['), (9, 62, '0x3e', '>'), (10, 43, '0x2b', '+'), (11, 60, '0x3c', '<'), (12, 60, '0x3c', '<'), (13, 93, '0x5d', ']'), (14, 62, '0x3e', '>'), (15, 45, '0x2d', '-'), (16, 93, '0x5d', ']'), (17, 62, '0x3e', '>')]
non_bf_bytes: []
has_trailing_newline: False
```

Verified:
- `claim/object/program.bf` is exactly 18 raw ASCII bytes, strictly within `+-<>[]`, with no trailing newline or extraneous bytes.
- `claim/table_evidence_brainfuck_constants.html` is 136,940 bytes with SHA-256 `d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4`, matching both `claim/CLAIM.md` and `claim/object/metadata.json`.

---

## 4. Independent Strict Non-Wrapping Brainfuck Execution & Determinism Check

I implemented an independent strict non-wrapping Brainfuck interpreter in Python 3 directly from the quoted definitions:
- Enforces alphabet `+-<>[]` only and balanced `[`/`]` brackets.
- Unbounded right tape initialized to `[0]`, pointer starting at `0`.
- Strict `ptr >= 0` (raises immediately if `<` would move left of `0`).
- Strict `0 <= cell <= 255` (raises immediately on underflow `< 0` or overflow `> 255`).
- Step cap `10,000,000` (1 step per executed Brainfuck instruction).
- Executed twice to verify determinism and compared every field against `claim/object/metadata.json`.

Observed output:

```text
Run 1: {
  "program": "+[->++++[>+<<]>-]>",
  "length": 18,
  "value_at_ptr": 183,
  "final_ptr": 5,
  "cells_used": 7,
  "tape_len": 7,
  "final_tape": [
    0,
    0,
    0,
    0,
    0,
    183,
    34
  ],
  "min_cell_value": 0,
  "max_cell_value": 183,
  "min_ptr": 0,
  "max_ptr": 6,
  "left_of_origin": false,
  "steps": 1083
}
Run 2 identical to Run 1: True
Metadata comparison: {
  "program": true,
  "length": true,
  "n == value_at_ptr": true,
  "final_ptr": true,
  "cells_used": true,
  "final_tape": true,
  "min_cell_value": true,
  "max_cell_value": true,
  "steps": true,
  "left_of_origin": true
}
ALL_METADATA_MATCH: True
```

Note on residue cells: cell `6` holds `34` at halt (`final_tape = [0, 0, 0, 0, 0, 183, 34]`, pointer on cell `5` holding `183`). Neither the page conventions nor the bank success criterion requires zeroing scratch cells to the right of the final pointer, and the exact residue value `34` is disclosed accurately in both `claim/CLAIM.md` and `claim/object/metadata.json`.

---

## 5. Analytical Re-Derivation of Execution Trace and Step Count

Index the 18 instructions `0..17`:

```text
0:+  1:[  2:-  3:>  4:+  5:+  6:+  7:+  8:[  9:>  10:+  11:<  12:<  13:]  14:>  15:-  16:]  17:>
```

Matching brackets: `(1, 16)` (outer loop) and `(8, 13)` (inner loop).

### Preamble (`ip = 0..1`)
1. `ip = 0` (`+`): `tape[0] = 1`, `ptr = 0` (1 step).
2. `ip = 1` (`[`): `tape[0] = 1 != 0`, enter outer loop (1 step).
Cumulative steps after preamble: **2**.

### Outer-Loop Invariant and Transition Law

Suppose we enter the outer-loop body (`ip = 2`) at pointer `p >= 0` with invariant:
- `tape[0..p-1] = 0` (vacuously true for `p = 0`),
- `tape[p] = a >= 1`, `tape[p+1] = b >= 0`, `tape[p+2] = c >= 0`, and `tape[i] = 0` for `i > p+2`.

Executing `ip = 2..7` (`->++++`) takes `6` steps and updates `tape[p] <- a - 1`, `ptr <- p + 1`, `tape[p+1] <- b + 4 >= 4 > 0`. Entering the inner loop `[>+<<]` at `ip = 8` (`[`, 1 step) from `ptr = p + 1` branches into two cases:

- **Case A (`a = 1`, so `tape[p] = 0` after `ip = 2`):**
  - Inner loop `[>+<<]` runs **1 iteration** (`5` steps): `>` moves to `p+2`, `+` increments `tape[p+2]` by `1`, `<<` moves to `p`, `]` sees `tape[p] = 0` and exits at `ptr = p`. (Note: for `p = 0`, `<<` moves from `2` to `0`, never `< 0`.)
  - Post-inner body `ip = 14..16` (`>-]`, `3` steps): `>` moves to `p+1`, `-` decrements `tape[p+1]` from `b+4` to `b+3 >= 3 > 0`, and `]` jumps back to `ip = 2` with `ptr = p + 1`.
  - **Net transition:** `(tape[p], tape[p+1], tape[p+2]) = (1, b, c) -> (0, b + 3, c + 1)`, pointer advances `p -> p + 1`, invariant `tape[0..p] = 0` is preserved for `p + 1`.
  - **Cost:** `6 + 1 + 5 + 3 = 15` steps.

- **Case B (`a >= 2`, so `tape[p] = a - 1 >= 1` after `ip = 2`; requires `p >= 1` so `tape[p-1] = 0` exists):**
  - Inner loop `[>+<<]` runs **2 iterations** (`10` steps):
    1. From `p+1`: increments `tape[p+2]` by `1`, moves to `p`, sees `tape[p] = a - 1 >= 1`, loops.
    2. From `p`: increments `tape[p+1]` by `1` (now `b + 5`), moves to `p - 1 >= 0`, sees `tape[p-1] = 0`, exits at `ptr = p - 1`.
  - Post-inner body `ip = 14..16` (`>-]`, `3` steps): `>` moves to `p`, `-` decrements `tape[p]` from `a - 1` to `a - 2`, and `]` tests `tape[p]`.
  - **Net transition:** `(tape[p], tape[p+1], tape[p+2]) = (a, b, c) -> (a - 2, b + 5, c + 1)`, pointer stays at `p`. If `a = 2`, `tape[p]` becomes `0` and the outer loop **exits** at `ptr = p`; if `a >= 3`, the outer loop continues at `ptr = p`.
  - **Cost:** `6 + 1 + 10 + 3 = 20` steps.

### Phase-by-Phase Reduction

Starting a phase at cell `p` with `(tape[p], tape[p+1], tape[p+2]) = (a_p, b_p, 0)` and `tape[0..p-1] = 0`:
- If `a_p = 2 m_p + 1` is **odd**, the phase executes `m_p` Case-B iterations followed by `1` Case-A iteration (`m_p + 1` outer iterations total), advancing to `p + 1` with:
  - `a_{p+1} = b_p + 5 m_p + 3`, `b_{p+1} = m_p + 1`,
  - Phase steps: `20 m_p + 15`.
- If `a_p = 2 m_p` is **even** (`m_p >= 1`), the phase executes `m_p` Case-B iterations and **exits** the outer loop at `ptr = p` with:
  - `tape[p] = 0`, `tape[p+1] = b_p + 5 m_p`, `tape[p+2] = m_p`,
  - Phase outer-loop steps: `20 m_p`, followed by `ip = 17` (`>`, `1` step) halting at `ptr = p + 1`.

Evaluating from `(a_0, b_0) = (1, 0)`:

| Phase | `ptr` in | `(a_p, b_p)` | Parity / `m_p` | Outer iters | Phase steps | Cum. steps | State at phase end (`ptr`, tape) |
|---|---:|---|---|---:|---:|---:|---|
| Preamble | 0 | — | — | — | 2 | 2 | `ptr=0`, `[1]` |
| `p = 0` | 0 | `(1, 0)` | odd, `m_0 = 0` | 1 | `20(0)+15 = 15` | 17 | `ptr=1`, `[0, 3, 1]` |
| `p = 1` | 1 | `(3, 1)` | odd, `m_1 = 1` | 2 | `20(1)+15 = 35` | 52 | `ptr=2`, `[0, 0, 9, 2]` |
| `p = 2` | 2 | `(9, 2)` | odd, `m_2 = 4` | 5 | `20(4)+15 = 95` | 147 | `ptr=3`, `[0, 0, 0, 25, 5]` |
| `p = 3` | 3 | `(25, 5)` | odd, `m_3 = 12` | 13 | `20(12)+15 = 255` | 402 | `ptr=4`, `[0, 0, 0, 0, 68, 13]` |
| `p = 4` | 4 | `(68, 13)` | even, `m_4 = 34` | 34 | `20(34) = 680` | 1082 | `ptr=4`, `[0, 0, 0, 0, 0, 183, 34]` (exit outer loop) |
| Postamble `>` | 4 | — | — | — | 1 | **1083** | `ptr=5`, `tape[5]=183`, `[0, 0, 0, 0, 0, 183, 34]` |

Analytical bounds:
- **Pointer range:** In phase `p = 0`, `ptr` visits `{0, 1, 2}`. In phases `p = 1..4`, `ptr` visits `{p-1, p, p+1, p+2}`, so `min_ptr = 0` and `max_ptr = 4 + 2 = 6` (`7` cells total; never `< 0`).
- **Cell range:** Every `-` acts on a value `>= 1` (`ip = 2` on `tape[p] >= 1`; `ip = 15` on `tape[p+1] >= 4` in Case A and on `tape[p] >= 1` in Case B), so `min_cell_value = 0`. Peak cell values in phases `0..3` occur just before Case A's `-` at `a_{p+1} + 1` (`4, 10, 26, 69`), and phase `4` has no Case A so `tape[5]` increases monotonically from `13` to `183`, giving `max_cell_value = 183 <= 255`.

### Empirical Phase-Trace Verification

Instrumenting the independent interpreter to log every phase advance/exit yields:

```text
After preamble: step=2, ptr=0, tape=[1]
Phase p=0 ADVANCE: iters=1, step=17, ptr=1, tape=[0, 3, 1]
Phase p=1 ADVANCE: iters=2, step=52, ptr=2, tape=[0, 0, 9, 2]
Phase p=2 ADVANCE: iters=5, step=147, ptr=3, tape=[0, 0, 0, 25, 5]
Phase p=3 ADVANCE: iters=13, step=402, ptr=4, tape=[0, 0, 0, 0, 68, 13]
Phase p=4 EXIT: iters=34, step=1082, ptr=4, tape=[0, 0, 0, 0, 0, 183, 34]
Halt: step=1083, ptr=5, tape[ptr]=183, tape=[0, 0, 0, 0, 0, 183, 34]
```

Every phase transition, iteration count, cumulative step count, pointer position, and tape snapshot matches the analytical derivation identically.

---

## 6. Independent Parse and Execution of Section `183` in `claim/table_evidence_brainfuck_constants.html`

Parsing `claim/table_evidence_brainfuck_constants.html` confirms there is exactly one heading mentioning `183` (`<h2><span class="mw-headline" id="183">183</span></h2>`, line 1310), containing 5 listed programs:

```text
HTML title: Brainfuck constants - Esolang
wgRevisionId: 160357 wgCurRevisionId: 160357
lastmod: This page was last edited on 25 June 2025, at 15:33.
Headings mentioning 183: ['<h2><span class="mw-headline" id="183">183</span></h2>']

Section 183 raw lines (5 entries):
  1: +++++[>+++++<-]>+[<+++++++>-]<+ (31, 2) non-wrapping
  2: +++[->[->+++<]>[-<+++>]<++<]>+ (30, 3) non-wrapping
  3: >+>++[>+++[-<+++++++>]<<]> (26, 4) non-wrapping
  4: >-->+>+[>+[-<+++++>]<<]> (24, 5) non-wrapping (soft)
  5: -[>-<-------]> (14, 2) wrapping
```

Executing every listed program under its category semantics (and checking `(soft)` and `wrapping` under strict 8-bit `0..255` non-wrapping mode as well):

```text
[1] non-wrapping         len=31 cells=2 (listed 31, 2) -> {'ok': True, 'val': 183, 'ptr': 0, 'cells': 2, 'min_cell': 0, 'max_cell': 183, 'steps': 342, 'tape': [183, 0]}
[2] non-wrapping         len=30 cells=3 (listed 30, 3) -> {'ok': True, 'val': 183, 'ptr': 1, 'cells': 3, 'min_cell': 0, 'max_cell': 183, 'steps': 652, 'tape': [0, 183, 0]}
[3] non-wrapping         len=26 cells=4 (listed 26, 4) -> {'ok': True, 'val': 183, 'ptr': 1, 'cells': 4, 'min_cell': 0, 'max_cell': 183, 'steps': 342, 'tape': [0, 183, 0, 0]}
[4] non-wrapping (soft)  len=24 cells=5 (listed 24, 5) -> soft={'ok': True, 'val': 183, 'ptr': 1, 'cells': 5, 'min_cell': -2, 'max_cell': 183, 'steps': 432, 'tape': [0, 183, 0, 0, 0]}
    strict8 -> {'ok': False, 'error': 'underflow(<0) at step 2, ptr 1'}
[5] wrapping             len=14 cells=2 (listed 14, 2) -> wrap8={'ok': True, 'val': 183, 'ptr': 1, 'cells': 2, 'min_cell': 0, 'max_cell': 255, 'steps': 806, 'tape': [0, 183]}
    strict8 -> {'ok': False, 'error': 'underflow(<0) at step 1, ptr 0'}

Smallest non-wrapping (any): 24 | (non-soft): 26 | Claimed: 18
```

Verified:
- Every listed program in section `183` produces `183` under its category semantics and matches its listed `(instructions, cells)` tuple.
- Entry `[4]` (`>-->+>+[>+[-<+++++>]<<]>`, 24 instructions) genuinely requires negative cell values (`min_cell = -2`, failing strict 8-bit mode at step 2 with `underflow(<0)`), confirming its `(soft)` classification.
- Smallest listed non-wrapping instruction count for `183`: `24` including `(soft)` (`table_smallest_nonwrap_any = 24`) and `26` excluding `(soft)` (`table_smallest_nonwrap_nonsoft = 26`).
- The claimed strict 8-bit non-wrapping program has length `18`, strictly beating `24` by 6 instructions and `26` by 8 instructions.

---

## 7. Cross-Check Against `claim/REPRODUCE.md` and `claim/scout_table.md`

After completing Sections 1–6 independently, I read `claim/REPRODUCE.md` and `claim/scout_table.md`:

- Running the exact Python one-liner from `claim/REPRODUCE.md` from inside `claim/`:

```text
PASS len=18 val=183 ptr=5 cells=7 steps=1083 tape=[0, 0, 0, 0, 0, 183, 34]
```

This matches the independent interpreter on every quantity (`len=18`, `val=183`, `ptr=5`, `cells=7`, `steps=1083`, `tape=[0, 0, 0, 0, 0, 183, 34]`).
- `claim/scout_table.md` records `136,940` bytes, SHA-256 `d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4`, `oldid 160357`, and `last edited 25 June 2025`, all matching the on-file `claim/table_evidence_brainfuck_constants.html`.

All checks pass with zero discrepancies.

pass: true
