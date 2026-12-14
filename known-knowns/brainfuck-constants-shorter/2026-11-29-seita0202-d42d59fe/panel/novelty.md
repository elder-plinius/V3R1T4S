# NOVELTY
context: subagent

## 1. Primary table evidence and artifact integrity

Verified `claim/table_evidence_brainfuck_constants.html` and `claim/object/program.bf` directly by hash, byte length, and embedded MediaWiki revision metadata, and cross-checked against `claim/scout_table.md` and `repo/known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/the-record-we-beat/record.md`:

```text
$ sha256sum claim/table_evidence_brainfuck_constants.html claim/object/program.bf
d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4  claim/table_evidence_brainfuck_constants.html
d42d59fe631175fa483944d4762a24d78b00295435532abc885b2fc4e5cd7772  claim/object/program.bf

$ wc -c claim/table_evidence_brainfuck_constants.html claim/object/program.bf
136940 claim/table_evidence_brainfuck_constants.html
    18 claim/object/program.bf
136958 total

$ grep -oE 'wgCurRevisionId":[0-9]+|oldid=[0-9]+|This page was last edited[^<]*' claim/table_evidence_brainfuck_constants.html | head -n 10
wgCurRevisionId":160357
oldid=160357
oldid=160357
oldid=160357
This page was last edited on 25 June 2025, at 15:33.
```

- Primary table URL: `https://esolangs.org/wiki/Brainfuck_constants`
- On-file live fetch (recorded in `claim/scout_table.md`): `2026-11-29T11:54:08Z`, HTTP 200, 136,940 bytes, sha256 `d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4`.
- Revision metadata in HTML: `wgCurRevisionId: 160357`, `oldid=160357`, `This page was last edited on 25 June 2025, at 15:33.`
- Cross-check with `repo/known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/the-record-we-beat/record.md`: exact byte-for-byte match (same sha256 `d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4`, same size 136,940 bytes, same oldid 160357, same last-edited timestamp). The wiki page has not changed between `2026-11-03` and `2026-11-29`.
- Object `claim/object/program.bf`: exact 18 ASCII bytes `>+[>>++<+<[-<]>>]>`, sha256 `d42d59fe631175fa483944d4762a24d78b00295435532abc885b2fc4e5cd7772`, no trailing newline.

## 2. Independent verification of the claimed object

Executed `claim/object/program.bf` with an independent Python 3 Brainfuck interpreter enforcing strict 8-bit non-wrapping semantics (`0 <= tape[i] <= 255` at every step, `ptr >= 0` at every step, unbounded right tape initialized to all zeros), as well as soft arbitrary-integer non-wrapping and 8-bit wrapping modes:

```text
=== INDEPENDENT CHECK OF claim/object/program.bf ===
Program: '>+[>>++<+<[-<]>>]>' (len=18)
  mode=strict8: OK val=181 ptr=22 visited=24 modified=23 min=0 max=214 steps=6795 nonzero={20: 29, 22: 181, 23: 214}
  mode=soft: OK val=181 ptr=22 visited=24 modified=23 min=0 max=214 steps=6795 nonzero={20: 29, 22: 181, 23: 214}
  mode=wrap8: OK val=181 ptr=22 visited=24 modified=23 min=0 max=214 steps=6795 nonzero={20: 29, 22: 181, 23: 214}
```

The program halts cleanly in 6,795 steps (403 outer-loop iterations) with the data pointer on cell 22 holding `181`, never moving left of cell 0, never modifying cell 0 (used once as a zero-sentinel), and keeping all cell values strictly inside `[0, 214]`. Identical behavior holds under strict 8-bit non-wrapping, arbitrary-precision non-wrapping, and 8-bit wrapping.

## 3. Direct HTML parse of `n = 181`, neighbours `178..184`, and `128..255`

Parsed every section (`0-99`, `100-149`, `150-199`, `200-255`, `Over 255`, `Algorithms`) of `claim/table_evidence_brainfuck_constants.html`: 1,450 total Brainfuck program entries/snippets (714 strict `non-wrapping`, 267 `non-wrapping (soft)`, 448 `wrapping`, 20 unnumbered `snippet` entries in `Over 255`/`Algorithms`, and 1 uncategorized entry under `257`).

### Full-HTML search for `181`

A raw text search across the entire 136,940-byte HTML document confirms that `181` appears ONLY in the section heading `id="181">181</span>` (no footnotes, comments, `Over 255` cross-references, or hidden entries exist for `181`).

### All listed entries for `n = 181` (independently executed)

```text
=== ALL LISTED ENTRIES FOR n = 181 ===
  +++++[>++++++<-]>[<++++++>-]<+ | listed=(30, 2) 'non-wrapping' | actual_len=30 | strict8=181 | soft=181 (min=0,max=181) | wrap8=181
  ++[->++[->+++<]>[-<+++>]<<]>+ | listed=(29, 3) 'non-wrapping' | actual_len=29 | strict8=181 | soft=181 (min=0,max=181) | wrap8=181
  >+>++[>++++[-<++++++>]<<]> | listed=(26, 4) 'non-wrapping' | actual_len=26 | strict8=181 | soft=181 (min=0,max=181) | wrap8=181
  >+>+>++>+[>[-<+++++>]<<]> | listed=(25, 6) 'non-wrapping' | actual_len=25 | strict8=181 | soft=181 (min=0,max=181) | wrap8=181
  >+>->+[>++[-<++++>]<<]> | listed=(23, 5) 'non-wrapping (soft)' | actual_len=23 | strict8=UNDERFLOW | soft=181 (min=-1,max=181) | wrap8=181
  -[>-<-------]>-- | listed=(16, 2) 'wrapping' | actual_len=16 | strict8=UNDERFLOW | soft=TIMEOUT | wrap8=181
```

Summary for `n = 181` in the claimed `non-wrapping` category:
- Smallest listed strict 8-bit `non-wrapping`: **25** instructions (`>+>+>++>+[>[-<+++++>]<<]>`, 6 cells).
- Smallest listed any `non-wrapping` including `(soft)`: **23** instructions (`>+>->+[>++[-<++++>]<<]>`, 5 cells, underflows to `-1`).
- Claimed object: **18** instructions in strict 8-bit `non-wrapping` (`0 <= cell <= 214`).
- Strict margin: **-7 instructions** vs. smallest strict non-wrapping (18 vs. 25), and **-5 instructions** vs. smallest non-wrapping of any kind including `(soft)` (18 vs. 23). (The 16-instruction `-[>-<-------]>--` is in the separate `wrapping` category and immediately underflows in `strict8` and diverges in `soft`.)

### Neighbouring cells `n = 178..184` and range `128..255`

```text
=== NEIGHBOURING CELLS n = 178..184 ===
  n=178: total=8, min_strict_nw=25, min_soft_nw=24, min_any_nw=24, min_wrap=15
  n=179: total=9, min_strict_nw=26, min_soft_nw=23, min_any_nw=23, min_wrap=15
  n=180: total=9, min_strict_nw=25, min_soft_nw=24, min_any_nw=24, min_wrap=15
  n=181: total=6, min_strict_nw=25, min_soft_nw=23, min_any_nw=23, min_wrap=16
  n=182: total=6, min_strict_nw=25, min_soft_nw=24, min_any_nw=24, min_wrap=15
  n=183: total=5, min_strict_nw=26, min_soft_nw=24, min_any_nw=24, min_wrap=14
  n=184: total=5, min_strict_nw=25, min_soft_nw=23, min_any_nw=23, min_wrap=15

=== NON-WRAPPING LENGTH STATS FOR n = 128..255 ===
  Overall min any non-wrapping in 128..255: (22, 134) (max: (25, 249))
  Overall min strict non-wrapping in 128..255: (23, 130) (max: (27, 246))
  Values in 128..255 with any non-wrapping <= 18: []
  Values in 128..255 with strict non-wrapping <= 20: []
```

All 960 published `0..255` non-wrapping programs halt in our independent interpreter at their exact listed values (maximum step count across all 960 is 2,754 steps). Across all of `n = 128..255`, no listed non-wrapping program is shorter than 22 (soft, at `n = 134`) or 23 (strict, at `n = 130`).

## 4. Structural comparison and computational edit-closure test

### 4a. Structural comparison against the entire page

Compared `>+[>>++<+<[-<]>>]>` (movement/bracket skeleton `>[>><<[<]>>]>`) against all 1,001 non-wrapping + snippet entries and all 448 wrapping entries on the page:

```text
=== STRUCTURAL COMPARISON AGAINST ALL PUBLISHED ENTRIES ===
Claimed program: >+[>>++<+<[-<]>>]>
Claimed skeleton (no +-): >[>><<[<]>>]>
Exact skeleton matches on entire page: 0
Idiom '[-<]': total=36 (non-wrapping/snippet=0, wrapping=36)
Idiom '[+<]': total=36 (non-wrapping/snippet=0, wrapping=36)
Idiom '[<]': total=56 (non-wrapping/snippet=0, wrapping=56)

--- Closest 5 in ALL NON-WRAPPING + SNIPPETS (n=1001) ---
  d_min=9 (raw=9, sf=13, mr=12, both=14) | n=    15 (14,  2) non-wrapping         | +++[>+++++<-]> | skel=[><]>
  d_min=10 (raw=10, sf=14, mr=12, both=14) | n=    16 (14,  2) non-wrapping         | ++++[>++++<-]> | skel=[><]>
  d_min=10 (raw=10, sf=15, mr=13, both=15) | n=    17 (15,  2) non-wrapping         | ++++[>++++<-]>+ | skel=[><]>
  d_min=10 (raw=10, sf=13, mr=12, both=14) | n=    18 (15,  2) non-wrapping         | +++[>++++++<-]> | skel=[><]>
  d_min=10 (raw=10, sf=14, mr=12, both=14) | n=    20 (15,  2) non-wrapping         | ++++[>+++++<-]> | skel=[><]>

--- Closest 6 in ALL WRAPPING (n=448) ---
  d_min=6 (raw=6, sf=7, mr=11, both=12) | n=    16 (13,  8) wrapping             | >+[>-[-<]>>]> | skel=>[>[<]>>]>
  d_min=6 (raw=6, sf=10, mr=10, both=12) | n=    35 (15,  6) wrapping             | >+[++<[-<]>>+]< | skel=>[<[<]>>]<
  d_min=6 (raw=6, sf=10, mr=12, both=14) | n=    78 (15, 24) wrapping             | +[+[>>+<+<-]>]> | skel=[[>><<]>]>
  d_min=6 (raw=7, sf=6, mr=12, both=11) | n=   240 (13,  8) wrapping             | >-[>+[+<]>>]> | skel=>[>[<]>>]>
  d_min=6 (raw=10, sf=6, mr=14, both=12) | n=   178 (15, 24) wrapping             | -[-[>>-<-<+]>]> | skel=[[>><<]>]>
  d_min=6 (raw=10, sf=6, mr=12, both=10) | n=   221 (15,  6) wrapping             | >-[--<[+<]>>-]< | skel=>[<[<]>>]<
```

Key structural findings:
- **Zero exact skeleton matches** on the entire page (`>[>><<[<]>>]>` never appears in any category).
- **Zero occurrences of `[-<]`, `[+<]`, or `[<]`** among all 1,001 published non-wrapping entries and `Algorithms`/`Over 255` snippets. Every published non-wrapping entry uses unary runs, 2/3-cell multiply-accumulate loops, or Rdebath's fixed-base digit drift-fold (`[>...[-<+++...>]<<]`). In contrast, `>+[>>++<+<[-<]>>]>` is a tape-marching nonlinear recurrence driven by a decrementing leftward zero-scan (`[-<]`), sweeping cells `1..23` across 403 outer iterations without ever hitting negative values or exceeding 214.
- **Large edit distance even under symmetries**: minimum Levenshtein distance (taking the minimum over raw, sign-flip `+ <-> -`, mirror `< <-> >`, and both combined) is **9** to any non-wrapping/snippet entry (`+++[>+++++<-]>` for `n = 15`), and **6** to any wrapping entry.
- **Closest wrapping entries fundamentally depend on 8-bit wraparound**: executing the 5 closest wrapping entries (`n = 16, 35, 78, 178, 240`) confirms every single one immediately underflows or overflows in `strict8` and diverges (`TIMEOUT` at 200,000 steps) in `soft` non-wrapping mode:

```text
=== COMPARISON WITH CLOSEST WRAPPING ENTRIES ===
  n=16 wrap >+[>-[-<]>>]>: strict8=('UNDERFLOW', 4) soft=('TIMEOUT', 200000) wrap8=('OK', 16, 7, 8, 7624, 0, 16)
  n=35 wrap >+[++<[-<]>>+]<: strict8=('OVERFLOW', 1562) soft=('TIMEOUT', 200000) wrap8=('OK', 35, 4, 6, 1565, 0, 35)
  n=78 wrap +[+[>>+<+<-]>]>: strict8=('OVERFLOW', 3580) soft=('TIMEOUT', 200000) wrap8=('OK', 78, 23, 24, 14867, 0, 78)
  n=178 wrap -[-[>>-<-<+]>]>: strict8=('UNDERFLOW', 0) soft=('TIMEOUT', 200000) wrap8=('OK', 178, 23, 24, 14867, 0, 178)
  n=240 wrap >-[>+[+<]>>]>: strict8=('UNDERFLOW', 1) soft=('TIMEOUT', 200000) wrap8=('OK', 240, 7, 8, 7624, 0, 254)
```

### 4b. Computational edit-closure enumeration

Ran an independent Python 3 edit-closure enumeration across five parent suites, evaluating every balanced candidate in exact `soft` arbitrary-integer non-wrapping mode while tracking `[min_cell, max_cell]` (which simultaneously determines exact `strict8` validity when `0 <= min_cell` and `max_cell <= 255`) with a 50,000-step budget (over 18x the maximum step count of all 960 published `0..255` non-wrapping programs and 7.3x the claimed object's 6,795 steps). Edit operators included:
- symmetry/relabelling: identity, sign-flip (`+ <-> -`), mirror (`< <-> >`), combined mirror + sign-flip;
- prefix/suffix shifts (`>`, `>>`, `<`, `+`, `-`, `++`, `--`, `>+`, `>-`);
- single-character deletions, double-character deletions, and balanced `[...]` block deletions;
- local `+/-` numerical polishes (`±1, ±2` on any run, single-run sign-flip, single/double `+/-` insertions at any position, and simultaneous pairs of run polishes);
- propagation-rule constant edits (setting any in-loop `+/-` run to any value in `-10..10`), plus combined propagation-rule + local `+/-` polish and symmetry + edit combinations in deep suites.

```text
Sanity check: ALL 960 published 0..255 non-wrapping programs halt; max steps = 2754

=== CLOSURE SUITE: (a1) n=178..184 non-wrapping (deep) ===
  Parents: 35 | Distinct candidates (len<=36): 147,938 | Elapsed: 25.66s
  Halted OK: 30,318 | Timeouts (>=50000 steps): 41,656
  Claimed program '>+[>>++<+<[-<]>>]>' generated? False
  Strict 8-bit non-wrapping hits for 181: 62 (min len = 25)
    [strict8] len=25 steps=  427 [0,181] >+>+>++>+[>[-<+++++>]<<]>  <-- from ('181', 25, 'non-wrapping', '>+>+>++>+[>[-<+++++>]<<]>')
    [strict8] len=26 steps=  427 [0,181] >++>+>++[->+[-<+++++>]<<]>  <-- from ('180', 25, 'non-wrapping', '>+>+>++[->+[-<+++++>]<<]>')
  Soft-only non-wrapping hits for 181: 46 (min len = 23)
    [soft]    len=23 steps=  493 [-1,181] >+>->+[>++[-<++++>]<<]>  <-- from ('179', 23, 'non-wrapping (soft)', '>->->+[>++[-<++++>]<<]>')
    [soft]    len=24 steps=  496 [-1,181] >+>->+[>++[-<++++>]+<<]>  <-- from ('181', 23, 'non-wrapping (soft)', '>+>->+[>++[-<++++>]<<]>')
  Beats listed 181 strict (<25): 0 | Beats listed 181 any non-wrap (<23): 0

=== CLOSURE SUITE: (a2) n=178..184 ALL incl. wrapping (deep) ===
  Parents: 48 | Distinct candidates (len<=36): 169,902 | Elapsed: 31.24s
  Halted OK: 32,310 | Timeouts (>=50000 steps): 49,386
  Claimed program '>+[>>++<+<[-<]>>]>' generated? False
  Strict 8-bit non-wrapping hits for 181: 62 (min len = 25)
  Soft-only non-wrapping hits for 181: 46 (min len = 23)
  Beats listed 181 strict (<25): 0 | Beats listed 181 any non-wrap (<23): 0

=== CLOSURE SUITE: (b) ALL published non-wrapping + snippets (standard) ===
  Parents: 1002 | Distinct candidates (len<=32): 315,972 | Elapsed: 65.52s
  Halted OK: 148,233 | Timeouts (>=50000 steps): 108,687
  Claimed program '>+[>>++<+<[-<]>>]>' generated? False
  Strict 8-bit non-wrapping hits for 181: 98 (min len = 25)
    [strict8] len=25 steps=  427 [0,181] >+>+>++>+[>[-<+++++>]<<]>  <-- from ('156', 24, 'non-wrapping', '>+>+>+>+[>[-<+++++>]<<]>')
  Soft-only non-wrapping hits for 181: 61 (min len = 23)
    [soft]    len=23 steps=  493 [-1,181] >+>->+[>++[-<++++>]<<]>  <-- from ('76', 23, 'non-wrapping (soft)', '>+>->+[->+[-<++++>]<<]>')
  Beats listed 181 strict (<25): 0 | Beats listed 181 any non-wrap (<23): 0

=== CLOSURE SUITE: (c1) Wrapping entries with [-<]/[+<]/[<] (deep) ===
  Parents: 128 | Distinct candidates (len<=28): 141,510 | Elapsed: 25.74s
  Halted OK: 14,272 | Timeouts (>=50000 steps): 42,790
  Claimed program '>+[>>++<+<[-<]>>]>' generated? False
  Strict 8-bit non-wrapping hits for 181: 0
  Soft-only non-wrapping hits for 181: 0
  Beats listed 181 strict (<25): 0 | Beats listed 181 any non-wrap (<23): 0

=== CLOSURE SUITE: (c2) ALL 448 published wrapping entries (standard) ===
  Parents: 448 | Distinct candidates (len<=28): 70,917 | Elapsed: 24.41s
  Halted OK: 10,970 | Timeouts (>=50000 steps): 43,746
  Claimed program '>+[>>++<+<[-<]>>]>' generated? False
  Strict 8-bit non-wrapping hits for 181: 0
  Soft-only non-wrapping hits for 181: 0
  Beats listed 181 strict (<25): 0 | Beats listed 181 any non-wrap (<23): 0
```

Across all five suites (hundreds of thousands of distinct edited candidates covering `178..184`, all 1,002 published non-wrapping/snippet entries, all 128 `[-<]`/`[+<]`/`[<]` wrapping entries, and all 448 published wrapping entries):
- `>+[>>++<+<[-<]>>]>` is **never** produced by trivial edits of any published object.
- **Zero** trivial edits of any published object produce a non-wrapping program for `181` beating the already-listed `23` (soft) or `25` (strict) instruction counts (best strict hit is the already-listed 25-instruction program; best soft hit is the already-listed 23-instruction program; wrapping parents yield **0** non-wrapping hits for `181` at any length).

## 5. Repo, PR, and 24-month literature/code audit

- `repo/TROPHY_CASE.md`: audited via `grep -niE 'brainfuck|esolang|181' repo/TROPHY_CASE.md` -> **0 matches**.
- `repo/known-knowns/`: audited all 65 family directories. Exactly one Brainfuck entry exists: `repo/known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/`, which is a 41-instruction tape-hungry drift-fold program for `n = 114514` (`over-255` partial win). No entry exists for `n = 181` or any `0..255` constant.
- Open and closed pull requests (`elder-plinius/V3R1T4S`): direct GitHub API calls are unavailable in this offline sandbox; the on-file live check recorded in `claim/scout_table.md` (checked `2026-11-29`) confirms PR #926 (merged `2026-11-17T10:00:17Z`, adding `2026-11-03-feelvm-aaad18d3/` for `n = 114514`) is the only `brainfuck-constants-shorter` PR, with no open or closed PRs for `n = 181`.
- 24-month literature, wiki, and public code web search (`search_web` queries covering `"brainfuck constants" 181`, `">+[>>++<+<[-<]>>]>"`, `site:github.com "[-<]>>]>" OR ">>++<+<[-<]"`, `site:github.com/elder-plinius/V3R1T4S`, `rdebath/crunchingbrains`, `Talk:Brainfuck constants`, and 2024–2026 non-wrapping Brainfuck constants):
  - Zero occurrences of `>+[>>++<+<[-<]>>]>` or its inner substrings `[-<]>>]>` / `>>++<+<[-<]` on GitHub or esolangs.org.
  - No paper, blog post, wiki talk-page entry, or repository entry in the last 24 months reports a non-wrapping Brainfuck program for `n = 181` shorter than the esolangs table (23 soft / 25 strict).
  - Prior brute-force repository `rdebath/crunchingbrains` (`run1b/run.txt`, documented in `repo/known-knowns/brainfuck-constants-shorter/2026-11-03-feelvm-aaad18d3/panel/novelty.md`) searched 8-bit **wrapping** programs (values `9..247`); its 16-instruction wrapping solution for `181` (`-[>-<-------]>--`) is already listed on the esolangs page and fails in non-wrapping mode.
  - Limitations honestly noted: one web-search query scoped to `site:codegolf.stackexchange.com` returned a tool-side empty-summary error, and direct HTTP access to esolangs revision history or live GitHub API is disabled in the sandbox; however, the on-file HTML snapshot is byte-identical to the independently fetched `2026-11-03` snapshot (oldid 160357, last edited 25 June 2025).

## 6. Verdict

Genuine novelty is confirmed:
1. Primary table evidence is verified (oldid 160357, last edited 25 June 2025, sha256 `d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4`, byte-identical to the `2026-11-03` known-knowns baseline).
2. The 18-instruction strict 8-bit non-wrapping program `>+[>>++<+<[-<]>>]>` strictly beats every listed non-wrapping count for `n = 181` (18 vs. 23 `(soft)` and 18 vs. 25 strict, and below the minimum 22/23 across all of `128..255`).
3. Structural analysis and exhaustive computational edit-closure tests across `178..184`, all 1,002 non-wrapping/snippet entries, and all 448 wrapping entries confirm that `>+[>>++<+<[-<]>>]>` is structurally distinct (skeleton `>[>><<[<]>>]>` never appears on the page; minimum Levenshtein distance 9 from non-wrapping and 6 from wrapping) and is not reachable by trivial edits of any published object, nor does any trivial edit beat the listed 23/25 bounds.
4. No conflicting prior art appears in `repo/TROPHY_CASE.md`, `repo/known-knowns/`, the on-file PR audit, or 24-month web/code searches.

pass: true
