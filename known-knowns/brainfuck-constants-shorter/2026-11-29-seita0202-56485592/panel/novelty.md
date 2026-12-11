# NOVELTY
context: subagent

## 1. Snapshot and Object Integrity Audit

Independent hash, byte-size, and HTML revision metadata checks on `claim/table_evidence_brainfuck_constants.html` and `claim/object/program.bf`:

```text
$ sha256sum claim/table_evidence_brainfuck_constants.html claim/object/program.bf && wc -c claim/table_evidence_brainfuck_constants.html claim/object/program.bf
d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4  claim/table_evidence_brainfuck_constants.html
5648559268388552985a88dac4c24f7165bfa1b3078d524a83e4f2d49ae0c37f  claim/object/program.bf
136940 claim/table_evidence_brainfuck_constants.html
    18 claim/object/program.bf
136958 total
```

HTML metadata extracted directly from `claim/table_evidence_brainfuck_constants.html`:

```text
=== HTML METADATA ===
canonical: ['https://esolangs.org/wiki/Brainfuck_constants']
title: ['Brainfuck constants - Esolang']
wgCurRevisionId: ['160357']
wgRevisionId: ['160357']
oldid_links: ['160357']
last_edited: ['This page was last edited on 25 June 2025, at 15:33.']
```

Cross-check results:
- Matches `claim/scout_table.md` verbatim (`136,940` bytes, SHA-256 `d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4`, `oldid 160357`, last edited `25 June 2025`).
- Independently matches the byte-identical SHA-256 (`d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4`), size (`136940` bytes), and revision (`oldid 160357`, `25 June 2025, 15:33`) recorded in the prior repository record `repo/known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/the-record-we-beat/record.md` (which was fetched independently on `2026-11-03` by four separate actors).

## 2. Independent Strict Non-Wrapping Verification of `claim/object/program.bf`

Executed with an independent Python 3 strict 8-bit non-wrapping interpreter (enforcing alphabet `+-<>[]`, balanced brackets, `ptr >= 0` at every step, `0 <= tape[i] <= 255` at every step, unbounded right tape initialized to zero):

```text
=== INDEPENDENT STRICT NON-WRAPPING INTERPRETER ===
raw_repr='+[->++++[>+<<]>-]>' byte_len=18 char_len=18
HALTED=True len=18 output_val=183 ptr=5 cells_touched=7 ptr_range=0..6 cell_bounds=[0,183] steps=1083 final_tape=[0, 0, 0, 0, 0, 183, 34]
```

Mechanism trace (outer-loop entry at `ip == 2`):

```text
outer_iter= 1 step=   2 ptr=0 tape=[1]
outer_iter= 2 step=  17 ptr=1 tape=[0, 3, 1]
outer_iter= 3 step=  37 ptr=1 tape=[0, 1, 6, 1]
outer_iter= 4 step=  52 ptr=2 tape=[0, 0, 9, 2]
outer_iter= 5 step=  72 ptr=2 tape=[0, 0, 7, 7, 1]
outer_iter= 6 step=  92 ptr=2 tape=[0, 0, 5, 12, 2]
outer_iter= 7 step= 112 ptr=2 tape=[0, 0, 3, 17, 3]
outer_iter= 8 step= 132 ptr=2 tape=[0, 0, 1, 22, 4]
outer_iter= 9 step= 147 ptr=3 tape=[0, 0, 0, 25, 5]
outer_iter=10 step= 167 ptr=3 tape=[0, 0, 0, 23, 10, 1]
outer_iter=20 step= 367 ptr=3 tape=[0, 0, 0, 3, 60, 11]
outer_iter=30 step= 562 ptr=4 tape=[0, 0, 0, 0, 52, 53, 8]
outer_iter=40 step= 762 ptr=4 tape=[0, 0, 0, 0, 32, 103, 18]
outer_iter=50 step= 962 ptr=4 tape=[0, 0, 0, 0, 12, 153, 28]
FINAL outer_iters=55 inner_iters=106 steps=1083 ptr=5 val=183 tape=[0, 0, 0, 0, 0, 183, 34]
```

Every claimed metric (`length=18`, `output_val=183`, `ptr=5`, `cells_touched=7`, `cell_bounds=[0, 183]`, `steps=1083`, `final_tape=[0, 0, 0, 0, 0, 183, 34]`, no left-of-origin access, no wrap/underflow/overflow) is independently confirmed.

## 3. Primary Table Audit (`183`, `180..186`, and `128..255`)

Searching the entire parsed page text of `claim/table_evidence_brainfuck_constants.html` for `183` yields exactly one occurrence (the section heading `id="183"`), with zero non-`<pre>` footnotes, comments, or alternate entries:

```text
=== ALL LINES CONTAINING '183' IN PAGE TEXT ===
L1270: 183
```

Every listed entry in section `183`, extracted verbatim and verified independently across strict 8-bit non-wrapping (`strict`), unbounded-integer non-wrapping (`soft`), and 8-bit wrapping (`wrap8`):

```text
+++++[>+++++<-]>+[<+++++++>-]<+  listed=(31,2) actual_len=31 cat=non-wrapping
  strict: {'ok': True, 'val': 183, 'ptr': 0, 'cells': 2, 'bounds': [0, 183], 'steps': 342}
  soft  : {'ok': True, 'val': 183, 'ptr': 0, 'cells': 2, 'bounds': [0, 183], 'steps': 342}
  wrap8 : {'ok': True, 'val': 183, 'ptr': 0, 'cells': 2, 'bounds': [0, 183], 'steps': 342}
+++[->[->+++<]>[-<+++>]<++<]>+  listed=(30,3) actual_len=30 cat=non-wrapping
  strict: {'ok': True, 'val': 183, 'ptr': 1, 'cells': 3, 'bounds': [0, 183], 'steps': 652}
  soft  : {'ok': True, 'val': 183, 'ptr': 1, 'cells': 3, 'bounds': [0, 183], 'steps': 652}
  wrap8 : {'ok': True, 'val': 183, 'ptr': 1, 'cells': 3, 'bounds': [0, 183], 'steps': 652}
>+>++[>+++[-<+++++++>]<<]>  listed=(26,4) actual_len=26 cat=non-wrapping
  strict: {'ok': True, 'val': 183, 'ptr': 1, 'cells': 4, 'bounds': [0, 183], 'steps': 342}
  soft  : {'ok': True, 'val': 183, 'ptr': 1, 'cells': 4, 'bounds': [0, 183], 'steps': 342}
  wrap8 : {'ok': True, 'val': 183, 'ptr': 1, 'cells': 4, 'bounds': [0, 183], 'steps': 342}
>-->+>+[>+[-<+++++>]<<]>  listed=(24,5) actual_len=24 cat=non-wrapping (soft)
  strict: {'ok': False, 'err': 'underflow'}
  soft  : {'ok': True, 'val': 183, 'ptr': 1, 'cells': 5, 'bounds': [-2, 183], 'steps': 432}
  wrap8 : {'ok': True, 'val': 183, 'ptr': 1, 'cells': 5, 'bounds': [0, 255], 'steps': 432}
-[>-<-------]>  listed=(14,2) actual_len=14 cat=wrapping
  strict: {'ok': False, 'err': 'underflow'}
  soft  : {'ok': False, 'err': 'timeout'}
  wrap8 : {'ok': True, 'val': 183, 'ptr': 1, 'cells': 2, 'bounds': [0, 255], 'steps': 806}
```

Comparison for `n = 183`:
- Claimed program (`claim/object/program.bf`): **18** instructions, strict 8-bit non-wrapping (`bounds=[0, 183]`).
- Smallest listed non-wrapping `(soft)` for `183`: **24** instructions -> claimed program strictly beats it by **6 instructions** (`18 < 24`).
- Smallest listed strict non-wrapping (non-soft) for `183`: **26** instructions -> claimed program strictly beats it by **8 instructions** (`18 < 26`).

Neighbouring cells `180..186` and overall non-wrapping shortest lengths across `128..255`:

```text
=== NEIGHBOURING CELLS 180..186 ===
n=180: nonwrap_any_min=24 nonwrap_nonsoft_min=25 wrap_min=15 nonpre=''
n=181: nonwrap_any_min=23 nonwrap_nonsoft_min=25 wrap_min=16 nonpre=''
n=182: nonwrap_any_min=24 nonwrap_nonsoft_min=25 wrap_min=15 nonpre=''
n=183: nonwrap_any_min=24 nonwrap_nonsoft_min=26 wrap_min=14 nonpre=''
n=184: nonwrap_any_min=23 nonwrap_nonsoft_min=25 wrap_min=15 nonpre=''
n=185: nonwrap_any_min=24 nonwrap_nonsoft_min=24 wrap_min=16 nonpre=''
n=186: nonwrap_any_min=23 nonwrap_nonsoft_min=23 wrap_min=15 nonpre=''

=== OVERALL NON-WRAPPING SHORTEST LENGTHS ACROSS 128..255 ===
128..255 non-wrapping (any, incl. soft): min=22 (at n=134), max=25 (at n=249)
  shortest 10 (any): [(22, 134), (22, 160), (23, 128), (23, 130), (23, 131), (23, 133), (23, 135), (23, 136), (23, 140), (23, 142)]
128..255 non-wrapping (strict non-soft): min=23 (at n=130), max=27 (at n=246)
  shortest 10 (non-soft): [(23, 130), (23, 160), (23, 186), (23, 189), (24, 129), (24, 131), (24, 133), (24, 137), (24, 139), (24, 142)]
Count in 128..255 with listed nonwrap (any) <= 18: 0
Histogram of min nonwrap (any) in 128..255: [(22, 2), (23, 39), (24, 72), (25, 15)]
Histogram of min nonwrap (non-soft) in 128..255: [(23, 4), (24, 28), (25, 62), (26, 31), (27, 3)]
```

Not a single constant in `128..255` has a listed non-wrapping program of length `<= 21` (even allowing `(soft)`).

## 4. Structural Distinctness and Computational Edit-Closure Audit

### 4.1 Structural Comparison Across All 1,449 Published Entries

Extracted all 1,449 program entries across the entire page (`0..255`, `>255`, and `Algorithms`/`Power_Series`/`Free-form_Series`/`Perfect_Powers`, including the unlabeled non-wrapping `(33, 2)` entry at `sec=257`):

```text
Total extracted program entries across entire page: 1449
By kind: Counter({'nonwrap_strict': 713, 'wrapping': 448, 'nonwrap_soft': 267, 'algo_or_unnumbered': 20, 'other:': 1})

Target: +[->++++[>+<<]>-]>
  <>[] skeleton:        [>[><<]>]>
  +/- collapsed:        +[->+[>+<<]>-]>
  [+-] -> # collapsed:  #[#>#[>#<<]>#]>

=== INNER LOOP SUBSTRING MATCHES ON PAGE ===
  pattern '[>+<<]': 6 matches
    sec=27 kind=wrapping len=16 prog=>+[--[>+<<]>-]>-
    sec=28 kind=wrapping len=15 prog=>+[--[>+<<]>-]>
    sec=61 kind=wrapping len=15 prog=+[-[>+<<]>-]>--
    sec=62 kind=wrapping len=14 prog=+[-[>+<<]>-]>-
    sec=63 kind=wrapping len=13 prog=+[-[>+<<]>-]>
    sec=64 kind=wrapping len=13 prog=-[+[>+<<]>+]>
  pattern '[>-<<]': 6 matches
    sec=192 kind=wrapping len=13 prog=+[-[>-<<]>-]>
    sec=193 kind=wrapping len=13 prog=-[+[>-<<]>+]>
    sec=194 kind=wrapping len=14 prog=-[+[>-<<]>+]>+
    sec=195 kind=wrapping len=15 prog=-[+[>-<<]>+]>++
    sec=228 kind=wrapping len=15 prog=>-[++[>-<<]>+]>
    sec=229 kind=wrapping len=16 prog=>-[++[>-<<]>+]>+
  pattern '[>+++<<]': 1 matches
    sec=186 kind=wrapping len=15 prog=+[-[>+++<<]>-]>

=== EXACT <>[] SKELETON MATCHES ([>[><<]>]>) : 0 ===
=== EXACT +/- COLLAPSED MATCHES : 0 ===
=== EXACT [+-]-># COLLAPSED MATCHES : 0 ===

=== TOP 5 CLOSEST NON-WRAPPING / ALGO ENTRIES BY LEVENSHTEIN DISTANCE ===
  lev=8 sec=15 kind=nonwrap_strict len=14 skel=[><]> prog=+++[>+++++<-]>
  lev=8 sec=16 kind=nonwrap_strict len=14 skel=[><]> prog=++++[>++++<-]>
  lev=8 sec=18 kind=nonwrap_strict len=15 skel=[><]> prog=+++[>++++++<-]>
  lev=8 sec=21 kind=nonwrap_strict len=16 skel=[><]> prog=+++[>+++++++<-]>
  lev=8 sec=25 kind=nonwrap_strict len=16 skel=[><]> prog=+++++[>+++++<-]>

=== TOP 5 CLOSEST WRAPPING ENTRIES BY LEVENSHTEIN DISTANCE ===
  lev=5 sec=63 kind=wrapping len=13 skel=[[><<]>]> prog=+[-[>+<<]>-]>
  lev=5 sec=186 kind=wrapping len=15 skel=[[><<]>]> prog=+[-[>+++<<]>-]>
  lev=6 sec=192 kind=wrapping len=13 skel=[[><<]>]> prog=+[-[>-<<]>-]>
  lev=6 sec=62 kind=wrapping len=14 skel=[[><<]>]> prog=+[-[>+<<]>-]>-
  lev=6 sec=28 kind=wrapping len=15 skel=>[[><<]>]> prog=>+[--[>+<<]>-]>
```

Key structural findings:
- **Zero published entries** anywhere on the page share the movement-bracket skeleton `[>[><<]>]>`, the `+/-`-collapsed skeleton `+[->+[>+<<]>-]>`, or the `[+-]->#` skeleton `#[#>#[>#<<]>#]>`.
- **Zero published non-wrapping or algorithm entries** contain `[>+<<]` (or `[>-<<]`); the closest non-wrapping entry is at Levenshtein distance **8** (simple 2-cell multiplication `[><]>`).
- The closest wrapping entries (`+[-[>+<<]>-]>` at `sec=63` and `+[-[>+++<<]>-]>` at `sec=186`) are at Levenshtein distance **5** with a different loop skeleton `[[><<]>]>` (missing the pre-inner-loop `>++++` cell advance and increment). Mechanistically, they rely on immediate 8-bit wrapping underflow (`0 - 1 = 255`) and fail immediately in non-wrapping modes:

```text
sec=63 wrapping (+[-[>+<<]>-]>): strict=underflow<0 at step 5 ip=10 ptr=1 | soft=non-halting (>50000 steps; ptr=2, tape[:4]=[0, -10000, 4999])
sec=186 wrapping (+[-[>+++<<]>-]>): strict=underflow<0 at step 5 ip=12 ptr=1 | soft=non-halting (>50000 steps; ptr=1, tape[:4]=[0, -8334, 12498])
```

### 4.2 Computational Edit-Closure Enumeration

Trivial edit classes enumerated per parent program:
1. Single-character deletions (bracket-balanced) and single `+/-`-run deletions.
2. Double-character deletions (bracket-balanced, for all parents with length `<= 45` or in wide mode).
3. Local `+/-` run-length polishes (`±1, ±2`; wide mode `±1..±3`) plus prefix/suffix `+/-` polishes (`±1..±3`).
4. Propagation-rule edits replacing any in-loop `+/-` run with `+^m` or `-^m` (`m = 1..10`; wide mode `1..15`).
5. Combined propagation-rule edit (`m = 1..9`; wide mode `1..12`) + simultaneous polish of another `+/-` run (`±1, ±2`) or suffix (`±1, ±2`).
6. Sign-flips (global `+ <-> -`, single-run sign-flips, and global sign-flip + suffix polish).
7. Direction mirrors (`< <-> >`) with `>` shift padding (`0..8` leading `>`), both plain and sign-flipped.
8. `>` prefix shifts (prepend `1..4` leading `>`, or strip `1..2` leading `>`).
9. In wide mode (cohorts `(a)` and `(c2)`), additionally the full Levenshtein-1 substitution/insertion ball over `+-<>`.

Execution methodology:
- Fast RLE + sound flat zero-shift loop non-wrapping interpreter (`op_limit=20,000`, `cell_cap=10,000,000`, `max_tape=2048`), first A/B-verified against a slow per-instruction exact reference interpreter across all 959 published `0..255` non-wrapping entries (`959/959` exact match, `0` mismatches).
- Every candidate halting with `tape[ptr] == 183` was independently re-verified by the slow exact per-instruction reference interpreter (`step_limit=2,000,000`) to classify strict 8-bit non-wrapping (`0 <= cell <= 255`) vs soft-only non-wrapping (`0` discrepancies).

Actual output:

```text
Loaded 1449 entries from HTML.
A/B interpreter check on 0..255 non-wrapping entries: 959/959 exact match, 0 mismatches.

=== COHORT: (a) n=180..186 all categories (wide closure) ===
  parents=41 unique_edits=83485 target_prog_generated=False time=1.27s
  verified_hits_n183: strict=77 soft_only=29 (discrepancies=0)
  shortest_strict_len=26
    STRICT len=26 cells=5 steps=613 prog=>++>+>+[+>++++[-<+++>]<<]>  <- from sec=182 (nonwrap_strict) >+>+>+[+>++++[-<+++>]<<]>
    STRICT len=26 cells=4 steps=342 prog=>+>++[>+++[-<+++++++>]<<]>  <- from sec=181 (nonwrap_strict) >+>++[>++++[-<++++++>]<<]>
    STRICT len=26 cells=5 steps=506 prog=>+>+>++[->++[-<++++>]<<]>-  <- from sec=184 (nonwrap_strict) >+>+>++[->++[-<++++>]<<]>
    STRICT len=26 cells=5 steps=613 prog=>+>+>+[+>++++[-<+++>]<<]>+  <- from sec=182 (nonwrap_strict) >+>+>+[+>++++[-<+++>]<<]>
    STRICT len=26 cells=5 steps=434 prog=>+>+>+[>+[-<+++++>]<<]>---  <- from sec=185 (nonwrap_strict) >+>+>+[>+[-<+++++>]<<]>-
  shortest_soft_len=24
    SOFT   len=24 min=-2 max=183 cells=5 steps=432 prog=>-->+>+[>+[-<+++++>]<<]>  <- from sec=184 (nonwrap_soft) >->+>+[>+[-<+++++>]<<]>
    SOFT   len=24 min=-1 max=184 cells=5 steps=432 prog=>->+>+[>+[-<+++++>]<<]>-  <- from sec=184 (nonwrap_soft) >->+>+[>+[-<+++++>]<<]>

=== COHORT: (b) ALL non-wrapping + >255 + Algorithms across entire page ===
  parents=998 unique_edits=1061547 target_prog_generated=False time=8.65s
  verified_hits_n183: strict=146 soft_only=79 (discrepancies=0)
  shortest_strict_len=26
    STRICT len=26 cells=5 steps=613 prog=>++>+>+[+>++++[-<+++>]<<]>  <- from sec=104 (nonwrap_strict) >+>+>+[+>++[-<+++>]<<]>
    STRICT len=26 cells=4 steps=342 prog=>+>++[>+++[-<+++++++>]<<]>  <- from sec=65 (nonwrap_strict) >+>+[>+++[-<++++>]<<]>
    STRICT len=26 cells=5 steps=506 prog=>+>+>++[->++[-<++++>]<<]>-  <- from sec=167 (nonwrap_strict) >+>+>+[->++[-<++++>]<<]>-
    STRICT len=26 cells=5 steps=613 prog=>+>+>+[+>++++[-<+++>]<<]>+  <- from sec=104 (nonwrap_strict) >+>+>+[+>++[-<+++>]<<]>
    STRICT len=26 cells=5 steps=434 prog=>+>+>+[>+[-<+++++>]<<]>---  <- from sec=185 (nonwrap_strict) >+>+>+[>+[-<+++++>]<<]>-
  shortest_soft_len=24
    SOFT   len=24 min=-2 max=183 cells=5 steps=432 prog=>-->+>+[>+[-<+++++>]<<]>  <- from sec=88 (nonwrap_soft) >-->+>+[>++[-<+++>]<<]>
    SOFT   len=24 min=-1 max=184 cells=5 steps=432 prog=>->+>+[>+[-<+++++>]<<]>-  <- from sec=103 (nonwrap_soft) >->+>+[>+[-<++++>]<<]>

=== COHORT: (c) ALL wrapping entries across entire page ===
  parents=448 unique_edits=208690 target_prog_generated=False time=23.56s
  verified_hits_n183: strict=0 soft_only=0 (discrepancies=0)

=== COHORT: (c2) Wrapping entries closest in structure ([[><<]>]> / [>+<<] / [>-<<], wide closure) ===
  parents=14 unique_edits=14594 target_prog_generated=False time=1.77s
  verified_hits_n183: strict=0 soft_only=0 (discrepancies=0)
```

Summary of edit-closure results:
- Across all four cohorts (**1,368,316** cohort edit evaluations in total), `+[->++++[>+<<]>-]>` is **never generated** (`target_prog_generated=False` in every cohort).
- No edit of any published entry anywhere on the page (non-wrapping, `>255`, `Algorithms`, or wrapping) produces a strict non-wrapping program for `n = 183` shorter than **26** or a soft non-wrapping program for `n = 183` shorter than **24**. Every shortest edit product merely ties the table's existing listed minimums (`26` strict / `24` soft).
- The claimed 18-instruction strict non-wrapping program strictly beats every edit-closure product by 6 instructions (`18 < 24` soft) and 8 instructions (`18 < 26` strict), and is structurally unreachable by trivial edits of any published program on the page.

## 5. Repository and Prior-Record Audit

Read-only checks against local repository files (`repo/TROPHY_CASE.md` and `repo/known-knowns/`):

```text
$ grep -rn "183" repo/known-knowns/brainfuck-constants-shorter/ || echo "NO_183_IN_BF_KNOWN_KNOWNS"
NO_183_IN_BF_KNOWN_KNOWNS

$ ls -1 repo/known-knowns/ | grep -i -E "brain|bf|esolang|const"
brainfuck-constants-shorter
constant-weight-codes
komlos-constant-lower-bound
```

- `repo/TROPHY_CASE.md`: 0 Brainfuck / esolang entries (only earlier result families; `183` appears only as a substring of `27183` in a constant-weight-code row).
- `repo/known-knowns/brainfuck-constants-shorter/`: contains only one prior record, `repo/known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/`, which covers `n = 114514` (`over-255` partial win, 41 instructions, `object/program.bf` = `>++>+++>+++>+++>+>++>++>+[>+[-<++++>]<<]>`). It contains zero references to `n = 183` and uses the standard tape-hungry drift-fold family rather than the claimed `[>[><<]>]>` parity-cascade construction.
- On-file GitHub PR record (`claim/scout_table.md`): records a human-side check of `elder-plinius/V3R1T4S` PRs on `2026-11-29` showing only PR #926 (merged `2026-11-17T10:00:17Z`, adding `known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/` for `n = 114514`) and no other open or closed PRs for `brainfuck-constants-shorter` or `n = 183`.
- Scope boundary note: this audit ran inside an offline sandbox with no live external web, wiki-history, or GitHub API queries; external state is verified from the authenticated on-file HTML snapshot (independently hash-matched to the prior repository record) and the on-file PR record in `claim/scout_table.md`.

## 6. Verdict

The claimed 18-instruction strict 8-bit non-wrapping program `+[->++++[>+<<]>-]>` for `n = 183`:
1. Strictly beats every listed non-wrapping entry for `n = 183` on the primary table (`18 < 24` soft, `18 < 26` strict non-soft) as well as every listed non-wrapping entry across all of `128..255` (`min = 22` soft / `23` strict).
2. Uses a movement-bracket skeleton (`[>[><<]>]>`) and non-wrapping parity-cascade mechanism that appear nowhere on the primary table (0 exact skeleton matches across all 1,449 entries; minimum Levenshtein distance 8 to any non-wrapping entry and 5 to any wrapping entry).
3. Is not produced by—and strictly beats every valid output of—an independent computational trivial-edit closure across `180..186`, all non-wrapping/`>255`/`Algorithms` entries, and all wrapping entries on the page (1,368,316 cohort edit evaluations; best edit products tie the existing table minimums at 24 soft / 26 strict).
4. Has no overlap with any prior record in `repo/TROPHY_CASE.md`, `repo/known-knowns/`, or the on-file GitHub PR check.

pass: true
