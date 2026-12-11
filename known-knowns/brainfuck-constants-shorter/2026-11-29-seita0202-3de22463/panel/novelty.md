# NOVELTY
context: subagent

## 1. Primary Table Audit & On-File Live Snapshot Integrity

Direct outbound network access is disabled in this offline sandbox, so per panel protocol `esolangs.org` was not fetched from inside the sandbox. Instead, the on-file live HTML snapshot `claim/table_evidence_brainfuck_constants.html` was audited directly and cross-checked against both `claim/scout_table.md` and the pinned repository prior-art record `repo/known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/the-record-we-beat/record.md`.

### Recorded fetch metadata (`claim/scout_table.md`)
- **URL**: `https://esolangs.org/wiki/Brainfuck_constants`
- **Fetch time (UTC)**: `2026-11-29T11:54:08Z`
- **Fetch method**: single plain `curl -sS -L` request (default curl user-agent, no spoofing, no retries)
- **HTTP status**: `200` (curl exit `0`)
- **Initial offline-sandbox attempt recorded**: `2026-11-29T11:13:42Z`, HTTP `000` (`Could not resolve host: esolangs.org`), no retry.

### Independent snapshot verification (real command outputs)
```text
$ sha256sum claim/table_evidence_brainfuck_constants.html claim/object/program.bf && wc -c claim/table_evidence_brainfuck_constants.html claim/object/program.bf
d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4  claim/table_evidence_brainfuck_constants.html
3de22463ce1c3f743eb7d17f18405ba6d0fb51dc293dcf1fa0ec326bdb86df7b  claim/object/program.bf
136940 claim/table_evidence_brainfuck_constants.html
    18 claim/object/program.bf
136958 total
```

```text
size_bytes: 136940
sha256: d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4
title: Brainfuck constants - Esolang
canonical: https://esolangs.org/wiki/Brainfuck_constants
oldid_first: 160357
wgCurRevisionId: 160357
wgRevisionId: 160357
last_edited: 25 June 2025, at 15:33
```

### Cross-check against pinned prior-art record
`repo/known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/the-record-we-beat/record.md` records an independent live fetch of `https://esolangs.org/wiki/Brainfuck_constants` on `2026-11-03T19:45:41Z` (and three panel re-fetches on `2026-11-03` 20:18–20:29 UTC) with:
- `page sha256`: `d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4`
- `size`: `136940 bytes`
- `page last edited`: `25 June 2025, 15:33 (oldid 160357)`

The snapshot in `claim/table_evidence_brainfuck_constants.html` is **byte-identical** to the independently audited `2026-11-03` fetch and matches `claim/scout_table.md` verbatim.

---

## 2. Independent Execution of the Claimed Object (`claim/object/program.bf`)

Executed `claim/object/program.bf` in an independent Python 3 strict 8-bit non-wrapping interpreter (unbounded right tape initialized to `0`, pointer starting at `0`, abort on `ptr < 0`, abort on cell `< 0` or `> 255`, alphabet restricted to `+-<>[]`):

```text
program_bytes: 18 sha256: 3de22463ce1c3f743eb7d17f18405ba6d0fb51dc293dcf1fa0ec326bdb86df7b
program: '>>+[>++<[-<<]>>>]>'
halted: True
n (tape[final_ptr]): 90
len: 18
steps: 6012
final_ptr: 22
min_cell: 0, max_cell: 108
min_ptr: 0, max_ptr: 23, cells_used: 24
cells_modified: 22, span: [2, 23]
nonzero_cells: {20: 14, 22: 90, 23: 108}
final_tape: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 14, 0, 90, 108]
```

Every claimed property in `claim/CLAIM.md` and `claim/object/metadata.json` is independently confirmed.

### Dynamical trace of the mechanism
Tracing the start of the outer loop body (`ip == 4`):
```text
outer_iter=   1 ptr= 2 nz={2: 1}
outer_iter=   2 ptr= 3 nz={3: 2}
outer_iter=   3 ptr= 4 nz={3: 1, 4: 2}
outer_iter=   4 ptr= 5 nz={3: 1, 4: 1, 5: 2}
outer_iter=   5 ptr= 4 nz={4: 1, 5: 1, 6: 2}
outer_iter=   6 ptr= 5 nz={5: 3, 6: 2}
outer_iter=   7 ptr= 6 nz={5: 2, 6: 4}
outer_iter=   8 ptr= 7 nz={5: 2, 6: 3, 7: 2}
outer_iter= 100 ptr=15 nz={14: 1, 15: 27, 16: 23, 17: 6}
outer_iter= 200 ptr=19 nz={17: 12, 18: 29, 19: 24, 20: 44}
outer_iter= 300 ptr=21 nz={20: 66, 21: 52, 22: 38, 23: 4}
outer_iter= 400 ptr=21 nz={20: 16, 21: 2, 22: 88, 23: 104}
Final: outer_iters=403, steps=6012, ptr=22, val=90
```

Each outer iteration adds `2` to cell `p+1` (`>++<`), walks leftward in stride-2 steps decrementing every nonzero cell `p, p-2, ...` by `1` until hitting a zero cell `z` (`[-<<]`), then jumps right `3` to `z+3` (`>>>`). After 403 outer iterations, `z+3` lands on cell 21 (which is `0`), exiting the loop, and the final `>` positions the pointer on cell 22 holding `90`. Cells 0 and 1 remain zero throughout, serving as the left zero-guard for stride-2 `[-<<]`.

---

## 3. Extracted Table Cell (`n = 90`), Neighbours (`n = 87..93`), and Full-Page Statistics (`0..255`)

Independent parsing of all `0..255` sections in `claim/table_evidence_brainfuck_constants.html` recovered `1,408` entries (`701` strict non-wrapping, `259` soft non-wrapping, `448` wrapping, `0` uncategorized; the only 3 non-matching lines with dashes were range anchors `100-149`, `150-199`, `200-255`).

### All listed entries for `n = 90` (extracted and independently executed)

```text
=== EXECUTE ALL LISTED ENTRIES FOR n=90 ===
prog=+++++++++[>++++++++++<-]> listed=(25,2) actual_len=25 cat='non-wrapping'
  strict_nw=('OK', {'val': 90, 'ptr': 1, 'cells': 2, 'steps': 137, 'min_c': 0, 'max_c': 90})
  soft_nw  =('OK', {'val': 90, 'ptr': 1, 'cells': 2, 'steps': 137, 'min_c': 0, 'max_c': 90})
  wrap8    =('OK', {'val': 90, 'ptr': 1, 'cells': 2, 'steps': 137, 'min_c': 0, 'max_c': 90})
prog=>+>+[->+++[-<+++++>]<<]> listed=(24,4) actual_len=24 cat='non-wrapping'
  strict_nw=('OK', {'val': 90, 'ptr': 1, 'cells': 4, 'steps': 213, 'min_c': 0, 'max_c': 90})
  soft_nw  =('OK', {'val': 90, 'ptr': 1, 'cells': 4, 'steps': 213, 'min_c': 0, 'max_c': 90})
  wrap8    =('OK', {'val': 90, 'ptr': 1, 'cells': 4, 'steps': 213, 'min_c': 0, 'max_c': 90})
prog=>+>+>+[>++[-<+++>]<<]>- listed=(23,5) actual_len=23 cat='non-wrapping'
  strict_nw=('OK', {'val': 90, 'ptr': 1, 'cells': 5, 'steps': 317, 'min_c': 0, 'max_c': 91})
  soft_nw  =('OK', {'val': 90, 'ptr': 1, 'cells': 5, 'steps': 317, 'min_c': 0, 'max_c': 91})
  wrap8    =('OK', {'val': 90, 'ptr': 1, 'cells': 5, 'steps': 317, 'min_c': 0, 'max_c': 91})
prog=-[>+<---]>+++++ listed=(15,2) actual_len=15 cat='wrapping'
  strict_nw=('UNDERFLOW', None)
  soft_nw  =('TIMEOUT', None)
  wrap8    =('OK', {'val': 90, 'ptr': 1, 'cells': 2, 'steps': 603, 'min_c': 0, 'max_c': 90})
prog=-[+[+<]>>+]<++ listed=(14,4) actual_len=14 cat='wrapping'
  strict_nw=('UNDERFLOW', None)
  soft_nw  =('TIMEOUT', None)
  wrap8    =('OK', {'val': 90, 'ptr': 2, 'cells': 4, 'steps': 1040, 'min_c': 0, 'max_c': 255})
```

- Smallest listed non-wrapping count for `n = 90` (strict or soft): **`23`** (`>+>+>+[>++[-<+++>]<<]>-`, 5 cells, non-soft).
- Claimed object: **`18`** instructions (strict 8-bit non-wrapping, non-soft).
- **Strict improvement**: `18 < 23`, a margin of **5 instructions** (not a tie).

### Neighbouring cells `n = 87..93` and full-page non-wrapping statistics (`0..255`)

```text
=== SUMMARY FOR n=87..93 ===
n=87: count=5, min_nw_strict=24, min_nw_any=24, min_wrap=12
n=88: count=6, min_nw_strict=24, min_nw_any=23, min_wrap=12
n=89: count=6, min_nw_strict=24, min_nw_any=22, min_wrap=13
n=90: count=5, min_nw_strict=23, min_nw_any=23, min_wrap=14
n=91: count=5, min_nw_strict=22, min_nw_any=22, min_wrap=15
n=92: count=5, min_nw_strict=23, min_nw_any=23, min_wrap=15
n=93: count=9, min_nw_strict=24, min_nw_any=22, min_wrap=15

=== FULL-PAGE NON-WRAPPING STATS (0..255) ===
0..255 covered: any=256/256, strict=256/256
missing any: [], missing strict: []
n=64..255 best_nw_any: min=22, max=25, avg=23.45
n=64..255 best_nw_strict: min=22, max=27, avg=24.56
All n >= 30 in 0..255 with best_nw_any <= 19:
  n=30: [('+++++[>++++++<-]>', 17, 'non-wrapping')]
  n=31: [('+++++[>++++++<-]>+', 18, 'non-wrapping')]
  n=32: [('++++[>++++++++<-]>', 18, 'non-wrapping')]
  n=33: [('++++[>++++++++<-]>+', 19, 'non-wrapping')]
  n=34: [('+++++[>+++++++<-]>-', 19, 'non-wrapping')]
  n=35: [('+++++[>+++++++<-]>', 18, 'non-wrapping')]
  n=36: [('++++++[>++++++<-]>', 18, 'non-wrapping')]
  n=37: [('++++++[>++++++<-]>+', 19, 'non-wrapping')]
  n=40: [('+++++[>++++++++<-]>', 19, 'non-wrapping')]
  n=42: [('++++++[>+++++++<-]>', 19, 'non-wrapping')]
```

Across the entire `0..255` table, **no constant `n >= 37`** has a listed non-wrapping program (strict or soft) of length `<= 18`, and across `n = 64..255` the shortest listed non-wrapping length is at least `22` (average `23.45` any / `24.56` strict).

---

## 4. Structural Comparison & Computational Edit-Closure Tests

### 4.1 Substring, skeleton, inner-loop displacement, and Levenshtein analysis
Compared `>>+[>++<[-<<]>>>]>` against all `960` non-wrapping entries (`0..255`), all `448` wrapping entries (`0..255`), and all Brainfuck snippets in the over-255 (`256`, `257`, `333`, `45306`, `114514`, `97104`) and `Algorithms` sections (`Power Series`, `Free-form Series`, `Perfect Powers`):

```text
Target: >>+[>++<[-<<]>>>]>
  <>[] skeleton: >>[><[<<]>>>]>
  [] skeleton:   [[]]
  collapsed +/-: >>+[>+<[-<<]>>>]>

Substring '>>+[>++<[-<<]>>>]>': nw=0, wr=0, extra=0
Substring '[-<<]': nw=0, wr=0, extra=0
Substring '[-<<]>>>': nw=0, wr=0, extra=0
Substring '<[-<<]': nw=0, wr=0, extra=0
Substring '[>++<[-<<]>>>]': nw=0, wr=0, extra=0

Exact <>[] skeleton '>>[><[<<]>>>]>': nw=0, wr=0, extra=0
Core <>[] skeleton (strip leading >) '[><[<<]>>>]>': nw=0, wr=0

Nested loops with nonzero-displacement inner loop: nw=0, wr=213
  NW examples: []
  WR examples: [('16', '>+[>-[-<]>>]>', '[-<]', -1), ('17', '>+[>-[-<]>>]>+', '[-<]', -1), ('21', '-[+[-<]>>++++]<', '[-<]', -1), ...]

Closest NW entries by Levenshtein distance:
  (9, '52', '>+>+[>++++[-<+++>]<<]>', 'non-wrapping')
  (9, '65', '>+>+[>+++[-<++++>]<<]>', 'non-wrapping')
  (10, '110', '>->+>-[>+++[-<+++>]<<]>', 'non-wrapping (soft)')
  (10, '112', '>+>+>-[>+++[-<+++>]<<]>', 'non-wrapping (soft)')
  (10, '122', '>->->+[>+++[-<+++>]<<]>', 'non-wrapping (soft)')

Closest WR entries by Levenshtein distance:
  (5, '35', '>+[++<[-<]>>+]<', 'wrapping')
  (6, '16', '>+[>-[-<]>>]>', 'wrapping')
  (7, '17', '>+[>-[-<]>>]>+', 'wrapping')
  (7, '228', '>-[++[>-<<]>+]>', 'wrapping')
  (7, '240', '>-[>+[+<]>>]>', 'wrapping')
  (7, '76', '>+[+<[-<]>>++]<', 'wrapping')

Closest Extra (over-255/Algorithms) entries by Levenshtein distance:
  (12, '114514', '[>]<[[-]<]')
  (12, '256', '>+>->->+[>++[-<+++>]<<]>')
```

For `n = 87..93` specifically, minimum Levenshtein distance from `>>+[>++<[-<<]>>>]>` is `10` to any non-wrapping entry (`11` to any `n = 90` non-wrapping entry) and `9` to any wrapping entry (`+[->---[-<]>-]>` for `n = 92`).

Crucially, **0 of the 960 published non-wrapping entries** use a nonzero-displacement inner loop; every published non-wrapping nested loop on the page uses a balanced zero-displacement transfer loop (`[-<+++>]`, `[>+++++<-]`, etc.). The closest wrapping programs (`>+[++<[-<]>>+]<` at `d = 5`, `>+[>-[-<]>>]>` at `d = 6`, etc.) all rely intrinsically on 8-bit modular wraparound and immediately overflow, underflow, or diverge in non-wrapping mode:
```text
Closest WR entries tested in wrap / strict_nw / soft_nw:
n=35  >+[++<[-<]>>+]<      wrap=('OK', (35, 4, 6, 1565)) strict_nw=('OVERFLOW', None) soft_nw=('TIMEOUT', None)
n=16  >+[>-[-<]>>]>        wrap=('OK', (16, 7, 8, 7624)) strict_nw=('UNDERFLOW', None) soft_nw=('TIMEOUT', None)
n=17  >+[>-[-<]>>]>+       wrap=('OK', (17, 7, 8, 7625)) strict_nw=('UNDERFLOW', None) soft_nw=('TIMEOUT', None)
n=228 >-[++[>-<<]>+]>      wrap=('OK', (228, 3, 4, 1253)) strict_nw=('UNDERFLOW', None) soft_nw=('TIMEOUT', None)
n=240 >-[>+[+<]>>]>        wrap=('OK', (240, 7, 8, 7624)) strict_nw=('UNDERFLOW', None) soft_nw=('TIMEOUT', None)
n=76  >+[+<[-<]>>++]<      wrap=('OK', (76, 7, 9, 4581)) strict_nw=('OVERFLOW', None) soft_nw=('TIMEOUT', None)
```

### 4.2 Computational edit-closure searches
An exact run-length-encoded non-wrapping interpreter (tracking exact `min_cell` and `max_cell` simultaneously to test both strict `0..255` and soft unbounded non-wrapping semantics; `max_ops = 50,000`, `|cell| <= 10,000`, `tape <= 512`) was first sanity-checked against the claimed object and all three listed non-wrapping `n = 90` programs:
```text
claimed_18   len=18 -> ('OK', 90, 0, 108, 4207)
listed_23    len=23 -> ('OK', 90, 0, 91, 229)
listed_24    len=24 -> ('OK', 90, 0, 90, 123)
listed_25    len=25 -> ('OK', 90, 0, 90, 48)
```

Four edit-closure experiments were then run, testing deletions (1-char, 2-char in wide mode, whole-run), local `+/-` numerical polishes (`±1..3`, up to `±5` in wide mode, plus trailing `+/-` and `</>` polishes), propagation-rule edits (in-loop `+/-` runs `1..12` of either sign; `</>` stride edits `1..4`), sign-flips (global and per-run), direction mirrors (`< <-> >`), `>` prefix shifts (`0..4`, plus leading-`>` stripping), and pairwise combinations of propagation/stride edits with local polishes/sign-flips/prefix shifts, filtering for any candidate of length `<= 22` (strictly beating the listed `23`):

```text
=== EXP A: n=87..93 (all 41 entries, wide closure, len<=22) ===
Distinct candidates tested: 162886 in 135.51s
Target exact match in closure: False
Strict non-wrapping n=90 hits (len<=22): 0
Soft non-wrapping n=90 hits (len<=22): 0

=== EXP B: All 960 non-wrapping entries (0..255, len<=22) ===
Distinct candidates tested: 21403 in 8.33s
Target exact match in closure: False
Strict non-wrapping n=90 hits (len<=22): 0
Soft non-wrapping n=90 hits (len<=22): 0

=== EXP C1: All 448 wrapping entries (0..255, standard closure, len<=22) ===
Distinct candidates tested: 94032 in 117.03s
Target exact match in closure: False
Strict non-wrapping n=90 hits (len<=22): 0
Soft non-wrapping n=90 hits (len<=22): 0

=== EXP C2: 36 closest wrapping entries (lev<=8, wide pairwise closure, len<=22) ===
Distinct candidates tested: 349522 in 390.36s
Target exact match in closure: False
Strict non-wrapping n=90 hits (len<=22): 0
Soft non-wrapping n=90 hits (len<=22): 0
```

Across **627,843** distinct edited programs tested across all four closures:
- **0** reproduced `>>+[>++<[-<<]>>>]>`,
- **0** produced *any* strict 8-bit non-wrapping program for `n = 90` of length `<= 22`, and
- **0** produced *any* soft non-wrapping program for `n = 90` of length `<= 22`.

The claimed object is neither a trivial edit of any published entry nor seeded from a published non-wrapping construction.

---

## 5. Repository Records, PR Audit, and 24-Month Literature/Code Search

- **`repo/TROPHY_CASE.md`**: Inspected all 53 rows across all listed families (degree-diameter graphs, constant-weight codes, Lehmer's totient problem, fast matrix multiplication, Bouchaudy cipher commitments, VNN-COMP 2026, RobustBench CIFAR-100). Zero Brainfuck or esolangs entries.
- **`repo/known-knowns/`**: Inspected all 65 subdirectories. Only `repo/known-knowns/brainfuck-constants-shorter/` is relevant, containing a single prior claim `2026-11-03-feelvm-aaad18d3/` for `n = 114514` (`>++>+++>+++>+++>+>++>++>+[>+[-<++++>]<<]>`, length 41, `over-255` partial win; companion unpanelled objects mentioned in its `README.md` are for `257` and `97104`). That prior claim's `panel/novelty.md` also documents `rdebath/crunchingbrains` (`run1b/run.txt`: 8-bit *wrapping* brute-force log covering 9..247) and User Primo's 2017 talk-page 2-cell/3-cell optimality notes; neither addresses a 24-cell non-wrapping program for `n = 90` at length 18.
- **Pull request audit (`claim/scout_table.md`)**: Direct GitHub API access is unavailable in this offline sandbox; `claim/scout_table.md` records a human-side GitHub API check of `elder-plinius/V3R1T4S` pull requests on `2026-11-29` showing only PR #926 (merged `2026-11-17T10:00:17Z`, adding `known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/` for `n = 114514`) and no other open or closed PRs for `brainfuck-constants-shorter` or `n = 90`.
- **24-month web/literature/code search (`search_web`)**: The `search_web` tool was available (grounded web search; note that it does not provide raw GitHub code-search or release-asset enumeration APIs, and the sandbox itself cannot open direct HTTP connections). Queries executed:
  1. `">>+[>++<[-<<]>>>]>" brainfuck` — 0 published matches (returned only a generic synthetic explanation of the snippet).
  2. `"Brainfuck constants" "90" non-wrapping esolangs OR github OR "code golf"` — surfaced only the Esolang wiki `Brainfuck_constants` table listing `25`, `24`, and `23` (`>+>+>+[>++[-<+++>]<<]>-`) for `n = 90` non-wrapping.
  3. `site:codegolf.stackexchange.com "brainfuck" constant "90" OR "short" non-wrapping` — surfaced only the Code Golf SE constant-generator challenge referencing the Esolang wiki table; no shorter non-wrapping `n = 90` entry.
  4. `site:github.com "brainfuck" constants "non-wrapping" OR "crunchingbrains" OR "bf-constants" 2024 OR 2025 OR 2026` and `"Brainfuck constants" "non-wrapping" shorter OR optimal OR search 2024 OR 2025 OR 2026` — pointed back to Esolang wiki (`Brainfuck_constants`, `Brainfuck_constants/Crunchfuck`) and general Brainfuck collections; no 2024–2026 publication beating `23` for `n = 90` non-wrapping.
  5. `"[-<<]>>>" OR ">++<[-<<]" brainfuck` and `"Brainfuck_constants/Crunchfuck" OR "rdebath/crunchingbrains" OR "elder-plinius/V3R1T4S" "brainfuck"` — 0 matches for the claimed program or stride-2 non-wrapping constant cascade.

---

## 6. Verdict

Novelty is established:
1. The on-file live table snapshot (`claim/table_evidence_brainfuck_constants.html`, `136,940` bytes, `sha256 d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4`, `oldid 160357`, last edited `25 June 2025, at 15:33`) is intact and byte-identical to the independently audited `2026-11-03` repository snapshot, with a recorded single-shot HTTP 200 live fetch on `2026-11-29T11:54:08Z`.
2. Independent execution confirms `>>+[>++<[-<<]>>>]>` halts in strict 8-bit non-wrapping mode (`0 <= cell <= 108`, `ptr >= 0`) in `6,012` steps with `tape[22] == 90` at length **`18`**, strictly beating the smallest listed non-wrapping count for `n = 90` (**`23`**, non-soft, 5 cells) by **5 instructions** (not a tie), and strictly below every listed non-wrapping length on the page for `n = 64..255` (minimum listed: `22`).
3. The construction is structurally disjoint from all 960 published non-wrapping entries (0 use `[-<<]` or any nonzero-displacement inner loop; minimum Levenshtein distance `9` to non-wrapping, `5` to wrapping), and exhaustive computational edit-closure checks over `627,843` distinct edited candidates from `n = 87..93`, all 960 non-wrapping entries, and all 448 wrapping entries (including wide pairwise closures on the 36 closest wrapping entries) produced `0` exact matches and `0` strict or soft non-wrapping `n = 90` programs of length `<= 22`.
4. No prior art for `>>+[>++<[-<<]>>>]>` or any non-wrapping `n = 90` Brainfuck constant shorter than `23` was found in `repo/TROPHY_CASE.md`, `repo/known-knowns/`, the recorded GitHub PR check, or grounded web searches over the last 24 months (with the honest caveat that the sandbox has no direct outbound network access for raw GitHub code/release API checks).

pass: true
