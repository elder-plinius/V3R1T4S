# NOVELTY
context: subagent

> Path note (added 2026-12-04): the `claim/...` paths quoted in this report are the original run paths from the panel session and are not shipped paths. In this package, `claim/object/program.bf` is `object/program.bf` and `claim/object/metadata.json` is `object/metadata.json`; `claim/table_evidence_brainfuck_constants.html` is not included (the live table is https://esolangs.org/wiki/Brainfuck_constants).

## 1. Primary table verification (on-file live snapshot audit)

Per the offline-sandbox panel protocol, `https://esolangs.org/wiki/Brainfuck_constants` was not re-fetched over the network from this sandbox. Instead, the verified on-file live snapshot `claim/table_evidence_brainfuck_constants.html` (recorded in `claim/scout_table.md` as fetched `2026-11-29T11:54:08Z`, HTTP 200, single plain `curl -sS -L`, no retry) and `claim/object/program.bf` were independently audited for byte size, SHA-256 digest, revision metadata, and cross-checked against the prior merged snapshot in `repo/known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/`.

Real command output (run from the claim parent directory):

```text
136940 claim/table_evidence_brainfuck_constants.html
    17 claim/object/program.bf
136957 total
d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4  claim/table_evidence_brainfuck_constants.html
7be1c6610df40f33cda5a0f650b3ca77e68d53e2f68c7ad87d8aa91fff74a71e  claim/object/program.bf
title: ['Brainfuck constants - Esolang']
canonical: ['https://esolangs.org/wiki/Brainfuck_constants']
wgCurRevisionId: ['160357']
oldid mentions (unique): ['160357']
lastmod: ['This page was last edited on 25 June 2025, at 15:33.']
```

Cross-check against `repo/known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/`:

```text
known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/the-record-we-beat/record.md:10:| page sha256 | d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4 |
known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/panel/novelty.md:10:- Page sha256: `d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4` — byte-identical to the
```

Summary of primary status source:
- URL: `https://esolangs.org/wiki/Brainfuck_constants`
- On-file fetch time (UTC): `2026-11-29T11:54:08Z` (HTTP 200, 136,940 bytes)
- Revision metadata in HTML: `wgCurRevisionId = 160357`, last edited `25 June 2025, at 15:33`
- SHA-256: `d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4` — byte-identical to the prior independently live-fetched snapshot recorded in `repo/known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/the-record-we-beat/record.md` (fetched `2026-11-03T19:45:41Z`) and `repo/known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/panel/novelty.md` (fetched `2026-11-03T20:29:11Z`).
- Claimed object `claim/object/program.bf`: 17 bytes (`+[>+++++<-[-<]>]>`), SHA-256 `7be1c6610df40f33cda5a0f650b3ca77e68d53e2f68c7ad87d8aa91fff74a71e`.

## 2. Independent verification of the claimed object and section 100

An independent Python 3 Brainfuck interpreter was written and executed on `claim/object/program.bf` and on every entry listed in section `100` of `claim/table_evidence_brainfuck_constants.html` under strict 8-bit non-wrapping semantics (`0 <= cell <= 255` at every step, `ptr >= 0`, unbounded right tape initialized to zero), soft non-wrapping semantics, and 8-bit wrapping semantics.

Real command output:

```text
=== INDEPENDENT VERIFICATION OF claim/object/program.bf ===
program: '+[>+++++<-[-<]>]>'  len=17  charset=['+', '-', '<', '>', '[', ']']
strict 8-bit non-wrapping: ('OK', 100, 4, 5, 442, 0, 100, [0, 0, 0, 0, 100])
8-bit wrapping           : ('OK', 100, 4, 5, 442, 0, 100, [0, 0, 0, 0, 100])

=== VERIFICATION OF SECTION 100 ENTRIES ===
  ++++++++++[>++++++++++<-]>  listed=(26, 2) non-wrapping
    actual_len=26 strict_nw=('OK', 100, 1, 2, 152, 0, 100) soft_nw=('OK', 100, 1, 2, 152, 0, 100) wrap=('OK', 100, 1, 2, 152, 0, 100)
  >+>+[>+[-<+++++++++>]<<]>  listed=(25, 4) non-wrapping
    actual_len=25 strict_nw=('OK', 100, 1, 4, 174, 0, 100) soft_nw=('OK', 100, 1, 4, 174, 0, 100) wrap=('OK', 100, 1, 4, 174, 0, 100)
  >+>+>++[>++[-<+++>]<<]>  listed=(23, 5) non-wrapping
    actual_len=23 strict_nw=('OK', 100, 1, 5, 345, 0, 100) soft_nw=('OK', 100, 1, 5, 345, 0, 100) wrap=('OK', 100, 1, 5, 345, 0, 100)
  -[>++<-----]>--  listed=(15, 2) wrapping
    actual_len=15 strict_nw=('UNDERFLOW', 0, 0, -1) soft_nw=('TIMEOUT', 1000000, 0, 2) wrap=('OK', 100, 1, 2, 515, 0, 255)
```

Direct inspection of the HTML block between `id="100"` and `id="101"` confirmed that section `100` contains exactly these four entries and no additional notes or unnumbered entries:
- `++++++++++[>++++++++++<-]>` — `(26, 2) non-wrapping`
- `>+>+[>+[-<+++++++++>]<<]>` — `(25, 4) non-wrapping`
- `>+>+>++[>++[-<+++>]<<]>` — `(23, 5) non-wrapping`
- `-[>++<-----]>--` — `(15, 2) wrapping`

Key comparisons for `n = 100`:
- Zero `(soft)` entries are listed for `n = 100`.
- Smallest listed non-wrapping instruction count (both non-soft and including soft): **23** (5 cells).
- Claimed object `+[>+++++<-[-<]>]>`: **17** instructions, **5** cells, strict 8-bit non-wrapping (`min_cell = 0`, `max_cell = 100`, never moves left of cell 0, halts in 442 steps with `ptr = 4` on `tape = [0, 0, 0, 0, 100]`).
- Margin: **17 strictly beats 23 by 6 instructions** (not a tie). It matches `claim/object/metadata.json` on every field.

## 3. Neighbouring cells (97..103) and full-page table extraction

Full-page parsing of `claim/table_evidence_brainfuck_constants.html` extracted **1,429** numbered `(prog, len, cells)` entries (980 non-wrapping including soft, 449 wrapping) plus **11** bracket-balanced `Algorithms` snippets.

Real command output for neighbouring cells `97..103`:

```text
=== SUMMARY OF NEIGHBOURING CELLS 97..103 ===
  n= 97: total=7 | nonwrap_nonsoft_min=24 (all=[27, 24]) | nonwrap_soft_min=22 (all=[22]) | wrap_min=15
  n= 98: total=6 | nonwrap_nonsoft_min=24 (all=[27, 24]) | nonwrap_soft_min=23 (all=[23]) | wrap_min=14
  n= 99: total=7 | nonwrap_nonsoft_min=24 (all=[26, 25, 24]) | nonwrap_soft_min=24 (all=[24]) | wrap_min=14
  n=100: total=4 | nonwrap_nonsoft_min=23 (all=[26, 25, 23]) | nonwrap_soft_min=None (all=[]) | wrap_min=15
  n=101: total=4 | nonwrap_nonsoft_min=24 (all=[27, 24]) | nonwrap_soft_min=23 (all=[23]) | wrap_min=14
  n=102: total=4 | nonwrap_nonsoft_min=24 (all=[27, 24]) | nonwrap_soft_min=23 (all=[23]) | wrap_min=13
  n=103: total=6 | nonwrap_nonsoft_min=24 (all=[28, 25, 24]) | nonwrap_soft_min=22 (all=[24, 22]) | wrap_min=14
```

Every published non-wrapping entry across `97..103` (both non-soft and soft) has instruction count at least `22` (22–28). Thus 17 instructions is strictly shorter than every non-wrapping entry in `n = 100` and all six neighbouring cells.

## 4. Structural distinctness and edit-closure audit

### 4.1 Mechanism of the claimed object

Outer-loop trace of `+[>+++++<-[-<]>]>`:

```text
=== CLAIM: +[>+++++<-[-<]>]> (non-wrap) ===
Result: ('OK', 100, 4, 5, 442, [0, 0, 0, 0, 100])
  iter  0: step=  2 ptr=0 tape=[1]
  iter  1: step= 13 ptr=1 tape=[0, 5]
  iter  2: step= 27 ptr=1 tape=[0, 3, 5]
  iter  3: step= 41 ptr=1 tape=[0, 1, 10]
  iter  4: step= 52 ptr=2 tape=[0, 0, 15]
  ...
  iter 12: step=161 ptr=3 tape=[0, 0, 0, 40]
  ...
  iter 31: step=427 ptr=3 tape=[0, 0, 0, 2, 95]
```

At each cell `ptr`, the loop decrements `cell[ptr]` by 2 per cycle (`<-` then `[-<]>` using the zero at `cell[ptr-1]` to exit `[-<]` immediately) while adding 5 to `cell[ptr+1]`. On iteration 0 at `ptr = 0`, `cell[0] = 1` becomes `0` at `<-`, so `[-<]` is skipped and `ptr` never goes below 0 (eliminating any need for a leading `>` sentinel cell). Thereafter:
- Odd cell value `x`: advances to `ptr + 1` with value `5 * (x + 1) / 2`.
- Even cell value `x`: halts outer loop at `cell[ptr] = 0`, and the final `>` lands on `cell[ptr + 1] = 5 * (x / 2)`.
- Trajectory from `1`: `1 -> 5 -> 15 -> 40 -> 100`.

### 4.2 Full-page structural skeleton comparison

Stripping `+` and `-` yields the movement/bracket skeleton `[><[<]>]>`. Comparing against all 1,429 table entries:

```text
Total entries: 1429 | non-wrap: 980 (17 skeletons) | wrap: 449 (23 skeletons)
Total entries with [+-+<] inner loop: 112
  non-wrapping: 0
  wrapping    : 112

Occurrences of '[><[<]>]>' or '>[><[<]>]>':
  ('38', '>--[>+<--[-<]>]>', 16, 5, 'wrapping')
  ('218', '>++[>-<++[+<]>]>', 16, 5, 'wrapping')
```

Key structural findings:
1. **Zero of 980 published non-wrapping entries** on the entire page use the skeleton `[><[<]>]>` or even contain any `[+-+<]` inner skip-shift loop. Every non-wrapping entry in `97..103` (and across the page) uses multiplication loops, power series, tape-hungry drift-folds, or 3-cell nested transfers.
2. **Zero of 1,429 published entries** on the entire page have exact skeleton `[><[<]>]>` (without a leading `>`).
3. **Two distant wrapping entries** share the shifted skeleton `>[><[<]>]>`: section `38` (`>--[>+<--[-<]>]>`, 16 instructions, wrapping) and its exact sign-flip at section `218` (`>++[>-<++[+<]>]>`, 16 instructions, wrapping). Both rely essentially on 8-bit modular wrap-around (`>--` underflows `0 -> 254` at step 1 in section `38`; `>-` underflows `0 -> 255` at step 5 in section `218`) and require the leading `>` sentinel cell so `[-<]`/`[+<]` does not step left of origin.

Exact run-vector comparison between these two wrapping entries and the claimed object:

```text
=== RUN-VECTOR COMPARISON (same movement/bracket skeleton [><[<]>]> modulo leading >) ===
  claim (n=100, non-wrap)  : +[>+++++<-[-<]>]>     mb=[><[<]>]>     runs=[1, 5, -1, -1]
  sec 38 (n=38, wrap)      : >--[>+<--[-<]>]>      mb=>[><[<]>]>    runs=[-2, 1, -2, -1]
  sec 218 (n=218, wrap)    : >++[>-<++[+<]>]>      mb=>[><[<]>]>    runs=[2, -1, 2, 1]

=== DIFFERENCES IN (runs, shift) BETWEEN SEC 38/218 AND CLAIM ===
  sec 38                : runs=[-2, 1, -2, -1] -> claim=[1, 5, -1, -1] | diffs=[3, 4, 1, 0] | runs_changed=3/4 | sign_flips=1 | L1=8 (+ drop leading '>')
  sec 38 sign-flipped   : runs=[2, -1, 2, 1] -> claim=[1, 5, -1, -1] | diffs=[-1, 6, -3, -2] | runs_changed=4/4 | sign_flips=3 | L1=12 (+ drop leading '>')
  sec 218               : runs=[2, -1, 2, 1] -> claim=[1, 5, -1, -1] | diffs=[-1, 6, -3, -2] | runs_changed=4/4 | sign_flips=3 | L1=12 (+ drop leading '>')
  sec 218 sign-flipped  : runs=[-2, 1, -2, -1] -> claim=[1, 5, -1, -1] | diffs=[3, 4, 1, 0] | runs_changed=3/4 | sign_flips=1 | L1=8 (+ drop leading '>')
```

Transforming the closest wrapping cousin (`>--[>+<--[-<]>]>`, Levenshtein distance 7 on a 16-character string) into `+[>+++++<-[-<]>]>` requires simultaneously deleting the leading `>` shift prefix AND altering 3 of the 4 `+/-` runs (`-2 -> +1`, flipping sign out of wrapping underflow; `+1 -> +5`; `-2 -> -1`; total L1 run-delta = 8). This is not a trivial local polish or symmetry edit of a published entry, and operates in a completely different computational regime (strict non-wrapping `1 -> 5 -> 15 -> 40 -> 100` vs wrapping modular arithmetic `254 -> 85 -> ... -> 38`).

### 4.3 Computational edit-closure tests

Edit-closure tests were executed over all published entries using single-character deletions, shift prefixes (add/strip `>`), global sign flips (`+ <-> -`), direction mirrors (`< <-> >`), single-run local numerical polishes (`±3`), propagation-rule edits (run lengths `1..12` same sign and `1..6` flipped sign), and simultaneous 2-run edits combined with shift and sign-flip transformations. Every candidate was evaluated under strict 8-bit non-wrapping semantics (`0 <= cell <= 255`, `ptr >= 0`, step limit 50,000).

Real command output:

```text
=== GROUP: Neighbours 97..103 (with 2-run edits) (parents=38, distinct_tested=45978) ===
  exact target hits: []
  strict non-wrapping n=100 hits with len < 23: 0
  strict non-wrapping n=100 hits with len == 23: 1
    (23, '>+>+>++[>++[-<+++>]<<]>', '99', '>+>+>++[>++[-<+++>]<<]>-', 'non-wrapping')

=== GROUP: All non-wrapping + Algorithms (1-run + sym/shift/del/prop) (parents=991, distinct_tested=42033) ===
  exact target hits: []
  strict non-wrapping n=100 hits with len < 23: 0
  strict non-wrapping n=100 hits with len == 23: 1
    (23, '>+>+>++[>++[-<+++>]<<]>', '61', '>+>+>++[>+[-<+++>]<<]>', 'non-wrapping')

=== GROUP: All wrapping (1-run + sym/shift/del/prop) (parents=449, distinct_tested=126889) ===
  exact target hits: []
  strict non-wrapping n=100 hits with len < 23: 0
  strict non-wrapping n=100 hits with len == 23: 0

=== ALL NON-WRAPPING ENTRIES (len<=28): 2-RUN SIMULTANEOUS EDITS (+ shift + sign-flip) ===
  distinct candidates tested (len < 23): 74390
  strict non-wrapping n=100 hits (len < 23): 0

=== ALL WRAPPING ENTRIES (449 parents): 2-RUN SIMULTANEOUS EDITS (+ shift + sign-flip) ===
  distinct candidates tested (len < 23): 271472
  strict non-wrapping n=100 hits (len < 23): 0

=== FULL PARAMETER SPACE OF (>?) R0 [ > R1 < R2 [ R3 < ] > ] > (R in -6..6, len < 23) ===
  strict non-wrapping n=100 hits in entire 4-run skeleton space (len < 23): 3
    (17, '+[>+++++<-[-<]>]>', ('', 1, 5, -1, -1))
    (18, '>+[>+++++<-[-<]>]>', ('>', 1, 5, -1, -1))
    (22, '>+++++[>+++++<-[-<]>]>', ('>', 5, 5, -1, -1))
```

Summary of edit-closure results:
- Across all five closures (neighbours `97..103` with 2-run edits, all 991 non-wrapping + `Algorithms` parents with 1-run and 2-run edits, and all 449 wrapping parents with 1-run and 2-run edits): **zero** strict non-wrapping programs for `n = 100` shorter than the published 23 were produced, and **zero** matches to `+[>+++++<-[-<]>]>` were produced.
- The only length-23 edit products recovered were the already-published 23-instruction `>+>+>++[>++[-<+++>]<<]>`.
- In the entire 4-run parameter space `(>?) R0 [ > R1 < R2 [ R3 < ] > ] >` with `R_i in [-6..6]` and `len < 23`, only three strict non-wrapping `n = 100` solutions exist (all sharing the same loop core `[>+++++<-[-<]>]>`), and the claimed 17-instruction `+[>+++++<-[-<]>]>` is the unique shortest member.

## 5. Repository, PR, and recent literature / code prior-art checks

### 5.1 Repository check (`repo/TROPHY_CASE.md` and `repo/known-knowns/`)

Real command output (run from `repo/`):

```text
known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/HOW_WE_FOUND_IT.md
known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/README.md
known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/RUN_IT_YOURSELF.md
known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/how-we-built-it/PREREG.md
known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/panel/criterion.md
known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/panel/gate.md
known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/panel/novelty.md
known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/panel/reproduce.md
known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/the-record-we-beat/record.md
```

- `repo/TROPHY_CASE.md`: zero Brainfuck or `n = 100` entries.
- `repo/known-knowns/`: only one Brainfuck record exists, `repo/known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/` (`n = 114514` in 41 instructions, `over-255` partial win using a tape-hungry drift-fold). No entry exists for `n = 100`.
- On-file GitHub PR check (`claim/scout_table.md`, checked `2026-11-29`): only PR #926 (merged `2026-11-17T10:00:17Z`, corresponding to the `n = 114514` entry above); no other open or closed PRs for `brainfuck-constants-shorter` or `n = 100`.

### 5.2 Public web / literature / code search (last 24 months)

Ten `search_web` queries were run during this session (without fetching `esolangs.org` directly):
1. `"+[>+++++<-[-<]>]>"` — 0 matching public pages containing this exact string (only generic Brainfuck overview pages returned).
2. `"+[>+++++<-[-<]>]>" brainfuck` — 0 matching pages containing this program.
3. `"Brainfuck" "100" "17 instructions" OR "17 bytes" non-wrapping` — no prior 17-instruction non-wrapping program found; sources cited only the esolangs wiki listings (26, 25, 23).
4. `"Brainfuck constants" "non-wrapping" shorter OR optimal 2024 OR 2025 OR 2026` — no newer non-wrapping constant record beyond the esolangs wiki.
5. `"crunchingbrains" OR "bf_constants" OR "brainfuck-constants" non-wrapping 100` — sources cited only the esolangs wiki listings (26, 25, 23).
6. `site:codegolf.stackexchange.com "Brainfuck" constant "100" "non-wrapping" OR "[-<]>"` — no shorter non-wrapping `n = 100` sequence found; references point to the esolangs wiki (26, 25, 23).
7. `site:github.com "Brainfuck_constants" OR "brainfuck constants" "non-wrapping" 2024..2026` — 0 matching 2024–2026 GitHub repositories with a newer non-wrapping constant table.
8. `site:github.com "elder-plinius/V3R1T4S" "brainfuck-constants-shorter"` — no `n = 100` claim or PR indexed.
9. `"V3R1T4S" "brainfuck-constants-shorter"` — no `n = 100` claim or PR indexed.
10. `"crunchingbrains" OR "bf-constants" OR "brainfuck constants" "2025" OR "2026"` — returned a tool error (`no summary returned from GenerateContent`); recorded honestly without retry.

Caveat recorded transparently: direct HTTP access from this offline sandbox to GitHub API / esolangs page history is unavailable, so the PR and table-revision checks rely on the verified on-file snapshot `claim/table_evidence_brainfuck_constants.html` (corroborated byte-identically by the prior merged repo snapshot), `claim/scout_table.md`, and the `search_web` queries above.

## 6. Verdict

- **Strictly beats the table (no tie):** `+[>+++++<-[-<]>]>` is verified in strict 8-bit non-wrapping mode (`0 <= cell <= 100 <= 255`, `ptr >= 0`, halts in 442 steps with `tape[4] = 100`) at **17 instructions** (5 cells), strictly beating the smallest listed non-wrapping count for `n = 100` (**23**, 5 cells; zero `(soft)` entries) by 6 instructions, and beating every non-wrapping entry (soft or non-soft) across neighbouring cells `97..103` (minima 22–24).
- **Genuinely novel / not a trivial edit:** Zero of the 980 published non-wrapping entries on the entire page use an inner `[+-+<]` skip-shift loop or `[><[<]>]>` skeleton. Bounded edit-closure testing across all 1,429 published entries and 11 `Algorithms` snippets (560,762 per-group distinct candidates evaluated across five 1-run and 2-run closures covering deletions, shift prefixes, sign flips, direction mirrors, local numerical polishes, and propagation rules) yielded **0** strict non-wrapping `n = 100` programs shorter than 23. Even against the two distant wrapping skeleton cousins (`n = 38` and `n = 218`), reaching `+[>+++++<-[-<]>]>` requires simultaneously dropping the leading `>` shift prefix and rewriting 3 of 4 `+/-` runs (L1 delta 8, sign-flipping out of wrapping underflow, Levenshtein distance 7).
- **No prior art found:** Nothing in `repo/TROPHY_CASE.md`, `repo/known-knowns/`, the on-file PR record, or `search_web` queries for the exact program and last 24 months of Brainfuck constant literature/code supersedes or duplicates this result.

pass: true
