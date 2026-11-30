# Independent REPRODUCE Skeptic Report

context: subagent
target_id: brainfuck-constants-shorter
claim_level: solution_claim
candidate_n: 90
candidate_category: non-wrapping

## 1. Protocol & Isolation Confirmation

1. Only files inside `claim/` were read (`claim/CLAIM.md`, `claim/object/program.bf`, `claim/object/metadata.json`, `claim/table_evidence_brainfuck_constants.html`, and — strictly after completing independent checking and analytical derivation — `claim/REPRODUCE.md` and `claim/scout_table.md`).
2. No files inside `claim/` were modified and no temporary scripts were written to disk.
3. No network requests were attempted; all table evidence was audited directly from the staged HTML snapshot `claim/table_evidence_brainfuck_constants.html`.

---

## 2. Verbatim Definitions Quoted Before Checking

### Verbatim success criterion (from `claim/CLAIM.md`)

> A Brainfuck string for some n listed on https://esolangs.org/wiki/Brainfuck_constants (re-fetched live immediately before claiming) such that a reference interpreter with unbounded right tape, 8-bit cells (wrapping only if claimed in the wrapping category), starting at all zeros, halts with the pointer on a cell holding n (mod 256 rules exactly as the page defines), never moves left of the start cell, and whose instruction count is strictly less than the smallest listed count for n in that category (and for numbers > 255, the page's stated cell-size conventions).

### Verbatim page conventions (extracted directly from `claim/table_evidence_brainfuck_constants.html`, line 41)

> The shortest known Brainfuck code sequences are listed for each constant, along with number of program instructions and cells taken. Cells for values 0..255 are assumed to be unsigned 8 bits and initialized to zero. Wrapping indicates that any cell over/underflows are allowed and wrap using normal modular arithmetic. The non-wrapping solutions do not require this though the ones marked with "(soft)" do require cell values outside the 0-255 range (For numbers greater than 255 "soft" means that it uses negative cells). Some methods of representing a number (e.g. as a product of factors) yield several solutions (e.g. by reordering the factors, or by incrementing/clearing in the other direction in wrapping implementations) which are the same length and use the same number of cells. To keep the page length more manageable, we include only one of these isomorphic programs for each number. By convention, to ensure these sequences can be easily dropped into another program, none of the sequences here modify or rely on the contents of any cell to the left of the data pointer's initial location.

---

## 3. Independent Check of Saved Files, Execution, Metadata, and Section 90 Table

### 3.1 Hashes and exact byte sizes

Command (run from parent of `claim/`):

```bash
sha256sum claim/object/program.bf claim/table_evidence_brainfuck_constants.html && wc -c claim/object/program.bf claim/table_evidence_brainfuck_constants.html
```

Observed output:

```text
3de22463ce1c3f743eb7d17f18405ba6d0fb51dc293dcf1fa0ec326bdb86df7b  claim/object/program.bf
d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4  claim/table_evidence_brainfuck_constants.html
    18 claim/object/program.bf
136940 claim/table_evidence_brainfuck_constants.html
136958 total
```

### 3.2 Independent Python 3 checker (written from definitions prior to reading `claim/REPRODUCE.md`)

An independent Python 3 checker was executed directly from stdin (`python3 - <<'EOF' ...`) verifying:
- exact raw bytes, byte length, SHA-256, core Brainfuck alphabet (`+-<>[]` only, no trailing newline/whitespace), and balanced bracket pairs of `claim/object/program.bf`;
- byte size, SHA-256, canonical URL, `wgRevisionId`, `wgCurRevisionId`, permalink `oldid`, and `footer-info-lastmod` of `claim/table_evidence_brainfuck_constants.html`;
- two independent runs of a strict 8-bit non-wrapping interpreter (`0 <= cell <= 255` at every step, fail immediately on underflow/overflow; unbounded right tape initialized to 0; fail immediately on `ptr < 0`; step cap `10,000,000`) confirming deterministic execution;
- direct HTML parsing of section `90` (confirming uniqueness of the `90` heading) and execution of every listed entry in its category mode;
- exhaustive field-by-field comparison against every key in `claim/object/metadata.json`.

Observed output:

```text
=== 1. PROGRAM FILE AUDIT ===
raw_bytes: b'>>+[>++<[-<<]>>>]>'
byte_length: 18
sha256: 3de22463ce1c3f743eb7d17f18405ba6d0fb51dc293dcf1fa0ec326bdb86df7b
alphabet_only_bf_core: True (chars=['+', '-', '<', '>', '[', ']'])
trailing_whitespace: False
bracket_pairs: [(3, 16), (8, 12)]

=== 2. SNAPSHOT HTML AUDIT ===
byte_size: 136940
sha256: d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4
canonical_url: https://esolangs.org/wiki/Brainfuck_constants
wgRevisionId: 160357
wgCurRevisionId: 160357
permalink_oldid: 160357
footer_lastmod: This page was last edited on 25 June 2025, at 15:33.
html_cache_comment: Cached 20260807104859

=== 3. STRICT NON-WRAPPING EXECUTION (2 RUNS FOR DETERMINISM) ===
determinism_check (run1 == run2): PASS
  program: >>+[>++<[-<<]>>>]>
  length: 18
  steps: 6012
  final_ptr: 22
  final_value: 90
  min_ptr: 0
  max_ptr: 23
  left_of_origin: False
  cells_used: 24
  cells_modified: 22
  cells_modified_span: [2, 23]
  ever_nonzero_count: 22
  min_cell_value: 0
  max_cell_value: 108
  nonzero_cells_at_halt: {'20': 14, '22': 90, '23': 108}
  final_tape: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 14, 0, 90, 108]

=== 4. SECTION 90 TABLE PARSE & EXECUTION OF ALL LISTED ENTRIES ===
  [1] mode=non-wrapping listed=(25, 2) actual_len=25 actual_cells=2 val=90 ptr=1 steps=137 val_range=[0..90] ok=True code=+++++++++[>++++++++++<-]>
  [2] mode=non-wrapping listed=(24, 4) actual_len=24 actual_cells=4 val=90 ptr=1 steps=213 val_range=[0..90] ok=True code=>+>+[->+++[-<+++++>]<<]>
  [3] mode=non-wrapping listed=(23, 5) actual_len=23 actual_cells=5 val=90 ptr=1 steps=317 val_range=[0..91] ok=True code=>+>+>+[>++[-<+++>]<<]>-
  [4] mode=wrapping     listed=(15, 2) actual_len=15 actual_cells=2 val=90 ptr=1 steps=603 val_range=[0..90] ok=True code=-[>+<---]>+++++
  [5] mode=wrapping     listed=(14, 4) actual_len=14 actual_cells=4 val=90 ptr=2 steps=1040 val_range=[0..255] ok=True code=-[+[+<]>>+]<++
smallest_listed_nonwrap_any: 23
smallest_listed_nonwrap_nonsoft: 23
strictly_shorter_check (18 < 23 and 18 < 23): True

=== 5. METADATA.JSON EXHAUSTIVE FIELD VERIFICATION ===
  target_id: MATCH ('brainfuck-constants-shorter')
  claim_level: MATCH ('solution_claim')
  category: MATCH ('non-wrapping')
  n: MATCH (90)
  program: MATCH ('>>+[>++<[-<<]>>>]>')
  length: MATCH (18)
  cells_used: MATCH (24)
  cells_modified: MATCH (22)
  cells_modified_span: MATCH ([2, 23])
  final_ptr: MATCH (22)
  final_tape: MATCH ([0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 14, 0, 90, 108])
  nonzero_cells_at_halt: MATCH ({'20': 14, '22': 90, '23': 108})
  min_cell_value: MATCH (0)
  max_cell_value: MATCH (108)
  steps: MATCH (6012)
  left_of_origin: MATCH (False)
  live_table_fetch_utc: MATCH ('2026-11-29T11:54:08Z')
  live_table_http_status: MATCH (200)
  live_table_sha256: MATCH ('d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4')
  table_smallest_nonwrap_any: MATCH (23)
  table_smallest_nonwrap_nonsoft: MATCH (23)

ALL INDEPENDENT CHECKS PASSED WITH ZERO MISMATCHES.
```

A follow-up pass also corrected the wrapping-mode min/max reporter (`max_val` updated on underflow wrap `0 -> 255`) and confirmed that entries `[4]` and `[5]` genuinely fail strict non-wrapping execution while entries `[1]`–`[3]` succeed strictly within `[0..91]`:

```text
[1] mode=non-wrapping listed=(25,2) actual=(25,2) val=90 ptr=1 steps=137 range=[0..90] strict_nonwrap_ok=True
[2] mode=non-wrapping listed=(24,4) actual=(24,4) val=90 ptr=1 steps=213 range=[0..90] strict_nonwrap_ok=True
[3] mode=non-wrapping listed=(23,5) actual=(23,5) val=90 ptr=1 steps=317 range=[0..91] strict_nonwrap_ok=True
[4] mode=wrapping     listed=(15,2) actual=(15,2) val=90 ptr=1 steps=603 range=[0..255] strict_nonwrap_ok=False
[5] mode=wrapping     listed=(14,4) actual=(14,4) val=90 ptr=2 steps=1040 range=[0..255] strict_nonwrap_ok=False
```

Section `90` contains no `(soft)` entries; the smallest listed non-wrapping count is `23` (both any non-wrapping and non-soft non-wrapping), and `18 < 23` strictly (a reduction of 5 instructions). Across all 5 listed entries, the page's "cells taken" count equals `max_ptr + 1`, matching `cells_used = 24` for the candidate.

---

## 4. Analytical Re-Derivation of `>>+[>++<[-<<]>>>]>`

### 4.1 Instruction layout and step-count law

Index the 18 instructions `0..17`:
- `0..2`: `>>+` (prefix: moves pointer `0 -> 2`, sets `T[2] = 1`; **3 steps**).
- `3`: `[` (matches `16`; entered once since `T[2] = 1 != 0`; **1 step**).
- `4..16`: outer loop body `>++<[-<<]>>>]`, where `8` (`[`) matches `12` (`]`).
- `17`: `>` (post-loop step executed once upon exit; **1 step**).

In every outer iteration $k \in \{1, \dots, K\}$ starting at `ip = 4` with `ptr = p` and `T[p] > 0`:
1. `>++<` (`4..7`): adds `2` to `T[p+1]` and returns to `p` (**4 steps**). Note `T[p]` remains `> 0`.
2. `[-<<]` (`8..12`): executes `[` once (**1 step**), then executes `-<<]` exactly $m_k \ge 1$ times (**$4m_k$ steps**), decrementing $T[p], T[p-2], \dots, T[p-2(m_k-1)]$ each by 1 until landing on the first zero cell $q = p - 2m_k$ of the same parity, where `]` exits.
3. `>>>]` (`13..16`): moves pointer to $p' = q + 3 = p - 2m_k + 3$ (flipping parity) and tests $T[p']$ at `]` (**4 steps**). If $T[p'] \neq 0$, jumps directly to `ip = 4`; if $T[p'] = 0$, exits to `ip = 17`.

Each outer iteration therefore takes exactly $4 + 1 + 4m_k + 4 = 9 + 4m_k$ steps. Summing over $K$ outer iterations with $M = \sum_{k=1}^K m_k$ inner decrements, plus prefix `>>+` (3), outer `[` (1), and trailing `>` (1), yields the exact step count identity:
$$\text{steps} = 5 + 9K + 4M.$$

### 4.2 Sentinel invariant (`min_ptr = 0`, `cells_modified_span = [2, 23]`)

Because $T[0] = 0$ and $T[1] = 0$ initially, and $p = 2$ on entry to outer iteration 1:
- On every even-cell start ($p \ge 2$ even), `[-<<]` steps left by 2 along even indices and must halt at or to the right of the zero sentinel $T[0] = 0$, so $q \ge 0$ and $p' = q + 3 \ge 3$ (odd).
- On every odd-cell start ($p \ge 3$ odd), `[-<<]` steps left by 2 along odd indices and must halt at or to the right of the zero sentinel $T[1] = 0$, so $q \ge 1$ and $p' = q + 3 \ge 4$ (even).

By induction, $p \ge 2$ on every outer iteration, so `>++<` only writes to $p + 1 \ge 3$. Hence $T[0] = T[1] = 0$ forever, the pointer never moves left of cell `0` (`min_ptr = 0`, achieved on iteration 1 when $p = 2 \to q = 0$), and cells `0` and `1` are never modified.

### 4.3 Exact 3-cell sliding-window recurrence

Define macro-state $S(i; a, b, c)$ (`ptr = i`, $a > 0$, $b \ge 0$, $c \ge 0$) to mean $T[i]=a$, $T[i+1]=b$, $T[i+2]=c$, and all cells outside $\{i, i+1, i+2\}$ are `0`.

Outer iteration 1 from `T[2] = 1, ptr = 2` sets `T[3] = 2`, zeroes `T[2]`, lands at `q = 0`, and moves to `ptr = 3` ($K = 1, M = 1$), entering $S(3; 2, 0, 0)$.

From any $S(i; a, b, c)$:
- **Case 1 ($a = 1$)**: One outer iteration (`p = i`, $m = 1$) increments $T[i+1] \to b+2$, zeroes $T[i]$, lands at $q = i-2$, and moves to $p' = i+1$, directly reaching $S(i+1; b+2, c, 0)$ with $\Delta K = 1, \Delta M = 1$.
- **Case 2 ($a \ge 2$)**:
  - Iteration 1 (`p = i`, $m = 1$): $(T[i], T[i+1], T[i+2], T[i+3]) = (a-1, b+2, c, 0)$, `ptr = i+1`.
  - Iteration 2 (`p = i+1`, $m = 1$): $(u, v, w, d) = (a-1, b+1, c+2, 0)$, `ptr = i+2`.
  - Now a ping-pong cycle runs between `p = i+2` and `p = i+1`:
    - Half-step from `p = i+2` (with $u > 0, w > 0$): $d \leftarrow d+2$, `[-<<]` decrements $w$ and $u$ and stops at $i-2$ ($m = 2$), `>>>` lands at `i+1`. **Halts here iff $v = 0$.**
    - Half-step from `p = i+1` (with $v > 0$): $w \leftarrow w+2$, `[-<<]` decrements $v$ and stops at $i-1$ ($m = 1$), `>>>` lands at `i+2`.
    - Each full pair maps $(u, v, w, d) \mapsto (u-1, v-1, w+1, d+2)$ with $\Delta K = 2, \Delta M = 3$.
  - **Subcase 2a ($2 \le a \le b + 2$, i.e. $u_0 = a-1 \le b+1 = v_0$)**: After $a - 2$ full pairs plus one final half-step from `p = i+2`, $u$ hits `0` while $v = b - a + 3 \ge 1 > 0$, landing at `ptr = i+1` in state
    $$S(i+1;\; b - a + 3,\; c + a - 1,\; 2(a - 1)), \quad \Delta K = 2a - 1, \quad \Delta M = 3a - 2.$$
    Notice this formula also matches Case 1 ($a = 1$) identically!
  - **Subcase 2b ($a \ge b + 3$, i.e. $u_0 > v_0$)**: After $b + 1$ full pairs, $v$ reaches `0` while $u = a - b - 2 \ge 1$, $w = c + b + 3$, $d = 2b + 2$, at `ptr = i+2`. One final half-step from `p = i+2` sets:
    - $T[i] = a - b - 3$,
    - $T[i+1] = 0$,
    - $T[i+2] = b + c + 2$,
    - $T[i+3] = 2b + 4$,
    with $\Delta K = 2b + 5$, $\Delta M = 3b + 7$, lands at `ptr = i+1` where $T[i+1] = 0$ exits the outer loop, and the final `>` halts at **`final_ptr = i + 2`** holding **`T[i+2] = b + c + 2`**.

### 4.4 Epoch-by-epoch evaluation from $S(3; 2, 0, 0)$ to halt

Independent Python verification of the closed-form recurrence alone (without running the BF interpreter):

```text
Epoch i |        (a, b, c) |       Rule |   dK |   dM | cum K | cum M | epoch peak
----------------------------------------------------------------------------------
      3 | ( 2,  0,  0)       | continue   |    3 |    4 |     4 |     5 |          2
      4 | ( 1,  1,  2)       | continue   |    1 |    1 |     5 |     6 |          3
      5 | ( 3,  2,  0)       | continue   |    5 |    7 |    10 |    13 |          4
      6 | ( 2,  2,  4)       | continue   |    3 |    4 |    13 |    17 |          6
      7 | ( 3,  5,  2)       | continue   |    5 |    7 |    18 |    24 |          7
      8 | ( 5,  4,  4)       | continue   |    9 |   13 |    27 |    37 |          9
      9 | ( 2,  8,  8)       | continue   |    3 |    4 |    30 |    41 |         10
     10 | ( 9,  9,  2)       | continue   |   17 |   25 |    47 |    66 |         16
     11 | ( 3, 10, 16)       | continue   |    5 |    7 |    52 |    73 |         19
     12 | (10, 18,  4)       | continue   |   19 |   28 |    71 |   101 |         20
     13 | (11, 13, 18)       | continue   |   21 |   31 |    92 |   132 |         29
     14 | ( 5, 28, 20)       | continue   |    9 |   13 |   101 |   145 |         30
     15 | (26, 24,  8)       | continue   |   51 |   76 |   152 |   221 |         50
     16 | ( 1, 33, 50)       | continue   |    1 |    1 |   153 |   222 |         50
     17 | (35, 50,  0)       | continue   |   69 |  103 |   222 |   325 |         68
     18 | (18, 34, 68)       | continue   |   35 |   52 |   257 |   377 |         86
     19 | (19, 85, 34)       | continue   |   37 |   55 |   294 |   432 |         87
     20 | (69, 52, 36)       | HALT       |  109 |  163 |   403 |   595 |        108
----------------------------------------------------------------------------------
Analytical totals: K=403, M=595, steps = 5 + 9*403 + 4*595 = 6012
Analytical halt: final_ptr=22, final_value=90, nonzero={20: 14, 22: 90, 23: 108}, global_peak=108
EXACT MATCH WITH INTERPRETER TRACE.
```

Specifically at Epoch $i = 20$, $(a, b, c) = (69, 52, 36)$ satisfies $a = 69 \ge 52 + 3 = 55$, triggering Subcase 2b for the first time:
- `final_ptr` $= 20 + 2 = 22$
- `T[20]` $= 69 - 52 - 3 = 14$
- `T[21]` $= 0$
- `T[22]` $= 52 + 36 + 2 = 90$ (peaking at `91` just prior to the final decrement)
- `T[23]` $= 2(52) + 4 = 108$ (the global maximum cell value across the entire run, well inside `0..255`)
- `max_ptr` $= 23 \implies$ `cells_used = 24` (`0..23`), `cells_modified = 22` (`2..23`)
- `steps` $= 5 + 9(403) + 4(595) = 5 + 3627 + 2380 = 6012$.

Every analytically derived quantity matches the Brainfuck interpreter execution identically.

---

## 5. Cross-Check of `claim/REPRODUCE.md` and `claim/scout_table.md`

Only after completing Sections 2–4 were `claim/REPRODUCE.md` and `claim/scout_table.md` read.

### 5.1 Running the exact command from `claim/REPRODUCE.md` inside `claim/`

Observed output:

```text
PASS len=18 val=90 ptr=22 cells=24 steps=6012 tape=[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 14, 0, 90, 108]
```

This matches the independent checker output on every value (`len=18`, `val=90`, `ptr=22`, `cells=24`, `steps=6012`, `tape`).

### 5.2 Cross-check of `claim/scout_table.md` against the staged HTML snapshot

All recorded file attributes in `claim/scout_table.md` match `claim/table_evidence_brainfuck_constants.html` and `claim/object/metadata.json` with zero discrepancies:
- Size: `136,940` bytes (verified: `136940`)
- SHA-256: `d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4` (verified)
- Page revision metadata in HTML: last edited `25 June 2025`, `oldid 160357` (verified: `This page was last edited on 25 June 2025, at 15:33.`, `wgRevisionId: 160357`, `wgCurRevisionId: 160357`, permalink `oldid=160357`)
- Fetch metadata consistency (`2026-11-29T11:54:08Z`, HTTP `200`): matches `claim/CLAIM.md` and `claim/object/metadata.json`.

---

## 6. Verdict

Every saved artifact, hash, byte count, execution property, determinism check, metadata field, section `90` table entry, analytical recurrence step, and `claim/REPRODUCE.md` cross-check passed with zero mismatches.

pass: true
