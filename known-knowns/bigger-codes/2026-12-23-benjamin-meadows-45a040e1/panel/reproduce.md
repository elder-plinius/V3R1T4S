# REPRODUCE verdict: constant-weight-codes, cell A(25,6,9)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-23T08:30:23Z

## 1. Own check of the object

I wrote my own checker from the definition (mycheck.py in my scratch folder) before reading verify-it-yourself/. It skips `#` lines, requires every other line to be exactly 25 characters of 0/1, stores each word as a Python int, and computes the popcount of x ^ y for all pairs (no sampling).

Output on object/A-25-6-9-4303words.txt:

```
sha256 45a040e18a067e4754b1f03aa3b617bd509ad47db673697936cb23898ac68c5d
bad lines 0
{'M': 4303, 'weights': {9: 4303}, 'distinct': 4303, 'mind': 6, 'pairs': 9255753, 'hist': {6: 272157, 8: 957831, 10: 2548037, 12: 3032767, 14: 1871192, 16: 521596, 18: 52173}, 'ok': True}
```

The file has 4304 lines: one `#` header and 4303 words, with no blank lines. The sha256, the size, the minimum distance 6 and the distance histogram all equal README.md and RUN_IT_YOURSELF.md. After my own check I read verify-it-yourself/check_cw.py. It is an exhaustive all-pairs check that reaches the same histogram.

## 2. The table cell

Fetched once with curl at 2026-12-23T08:12:31Z (copy in my scratch folder). Result: HTTP 200, Date Wed, 23 Dec 2026 08:12:32 GMT, Last-Modified Mon, 21 Dec 2026 20:43:07 GMT, Content-Length 133813, sha256 c08a2b7e80945bbfd90e19de81ec8d0a4d3dc8401b814a1ab027c1ef122e9aaf.

- In the section "Bounds on A(n,6,w)", the columns are w = 4..14. Row n = 25 has 9 cells, w = 4..12. The w = 9 cell reads `<td><span class="nw"><a href="cwc/d6/a25.6.9.4260H">4260</a><sup>sb</sup></span>-12620</td>`. So the lower bound is 4260, the label is sb, the upper bound is 12620, and the cell has the page's yellow background (`span.nw`).
- The page explains the label as: "sb: shortened code (from code of length n+1 and weight w), using explicit inspection." For the yellow background it says: "For n ≤ 28, the lower bounds first given here are shown with a yellow background."
- The mirror cell A(25,6,16) is not printed anywhere. The table stops at w = 12 for n = 25, and the page has no "a25.6.16" link.
- 4303 > 4260 and 4303 <= 12620: both hold. The margin is 43.

## 3. Start code and its parent

I downloaded each file once with curl:

- cwc/d6/a25.6.9.4260H: HTTP 200, Last-Modified Sun, 18 Apr 2010 16:21:55 GMT, Content-Length 34089, sha256 549e4d560b2a0f45a8ef187345c8b1df699cc97712895ed98277ce0f41f7280f. This equals HOSTED_SHA in how-we-built-it/rebuild.sh and the value in how-we-built-it/COMMANDS.md.
- cwc/d6/a26.6.9.5760H: HTTP 200, Last-Modified Sun, 18 Apr 2010 16:18:02 GMT, Content-Length 46089, sha256 47697f5b9adfb7da4225531499766738e0ff89a222e55e72504fd9880c85a457. This equals COMMANDS.md.

My own program (mystruct.py) checks that the first line is `$BASE=16`, reads the hexadecimal numbers, and expands each to 25 or 26 binary digits. Results:

- The 4260 file is a valid (25,6,9) code: 4260 words, all of weight 9, distinct, minimum distance 6.
- The 5760 file is a valid (26,6,9) code: 5760 words, all of weight 9, distinct, minimum distance 6.
- Shortening sizes at bit 2^k of the 5760 code, for k = 0..25: 3768, 3759, 3754, 3749, 3744, 3747, 3744, 3744, 3744, 3744, 3746, 3744, 3744, 3744, 3744, 3745, 3744, 3744, 3744, 3744, 3744, 3744, 3744, 3744, 3744, 4260.
- At bit 2^25, the shortened code equals the 4260 file both as a set and in file order. This agrees with how-we-built-it/logs/start-code-as-shortening.txt line by line.
- My own 0/1 rows file of the 4260 code has sha256 31b93d0efe7beef7366c090729e2b5140f0f36a2a88d02613b8930ab9f5affc6, equal to ROWS_SHA in rebuild.sh.
- Structure, from the definitions in COMMANDS.md (point (g,j) = coordinate 5g+j, character i = coordinate i):
  - T keeps 4230 words and B keeps 4206.
  - 4200 words lie in full orbits of <T,B>: 168 orbits, all of size 25.
  - <T> and <B> each have 4200 full-orbit words.
  - The 24 non-trivial translations keep 4200 to 4230 words.
  - All of these equal how-we-built-it/logs/structure-of-start-code.txt.
- how-we-built-it/g25.txt has a comment line and exactly two generator lines. Line 1 is T (i -> 5g + (j+1 mod 5)) and line 2 is B (i -> i+5 mod 25), as defined.
- 3837 of the object's words are in the 4260-word code.

## 4. Rebuild

### Bounded replay

I made one independent bounded replay on a Linux x86-64 machine:

- Compiler: g++ (Ubuntu 13.3.0-6ubuntu2~24.04.2) 13.3.0, with the flags rebuild.sh uses on x86-64: `-O2 -mpopcnt -std=c++17 [-pthread]`.
- Setup:
  - The package went over as a tar file.
  - I downloaded the hosted 4260 file once there: HTTP 200, the same sha256 549e4d56....
  - hex_to_rows.py converted it, giving sha256 31b93d0e....
  - g25.txt went to scan/gens/25.6.9/g25.txt.
- Everything ran at nice 12, in the background, one process at a time, with one thread.

(a) Stage 1, with the rebuild.sh arguments except `--threads 1`:

- The run took 10:52 wall, 319.69 s user and 5.06 s system. Maximum resident set size was 1414020 kB.
- The header of my g25.t0.txt equals the header that COMMANDS.md quotes for the 3-thread run, except that it reads `--threads 1`. It ends `--start both | thread 0 start smith chunk 1 orbits 170 shortwords 0 M=4250`.
- It has 4250 word lines. The sha256 of the word lines is a8fd7d642ed57e873cf55205ea8573f1dce86a1c9f3cbe1eb1a49e3a1a3a3598.
- With `--threads 1 ` replaced by `--threads 3 ` in the header, the whole file has sha256 d2eaf6a4247f8feea41410a96dc5cdc972aee012dc62f4c9b7991ae0470978ed. That is the stage 1 hash pinned in rebuild.sh and stated in COMMANDS.md, so the words are identical to the package's stage 1 output.
- My run's lines compared with logs/original-orb3-run.log:
  - The preamble lines (orbit counts; graph V 80615, E 175621340) are equal.
  - All 12 thread 0 lines are equal, in order.
  - The THREAD 0 summary line is equal.
- My own check of this 4250-word code: weight 9, distinct, minimum distance 6. It is invariant under G (170 full orbits).

(b) Stage 2, the rr command on my g25.t0.txt with `--rounds 300`:

- The run took 4:54 wall and 144.24 s user. Maximum resident set size was 24300 kB.
- It ends `RESULT start 4250 best 4289 rounds 300`. The output header is `... --rounds 300 ... | round 285 M=4289`.
- Every `start M`, `fill`, `IMPROVE` and `round` line up to round 300 (28 lines) equals the same lines of stage 2 in logs/rebuild-run.log and in logs/original-rr-seed5305-run.log.

I did not repeat the full replay. Stage 3, and stage 2 beyond round 300, were not run by me.

### Program comparison of the claimant's logs (cmplogs.py in my scratch folder)

- Stage 1 of rebuild-run.log against original-orb3-run.log: both have 46 lines, and as multisets the lines are equal. Per thread (0, 1, 2), the lines are also equal in order.
- Stage 2 of rebuild-run.log against original-rr-seed5305-run.log, up to round 1301: 48 lines, all equal.
- Stage 3 against original-rr-seed7301-run.log, up to round 1357: 19 lines, all equal.
- Each stage's sha256 line in rebuild-run.log equals the hash pinned in rebuild.sh and stated in COMMANDS.md (each hash occurs once in each of the three files): d2eaf6a4..., c8c7c5a0..., 45a040e1....

### Source reading

- **Inputs.** The rebuild depends only on the package files plus the pinned hosted file. rebuild.sh checks that file's sha256 before use, and needs nothing else from the network.
- **Randomness, clock and threads.**
  - rr.cpp uses one std::mt19937_64 seeded with `--seed`. It reads no clock and uses no threads. The only hash containers (CountMap, and an unordered_map in the scan-mode blocker) are used for membership counts. Their iteration order feeds no decision.
  - orb3.cpp gives each thread its own mt19937_64(S*1000003+t), its own ILS state and its own output file.
  - The threads share the graph, which is read-only after it is built. The multithreaded graph build fills fixed per-vertex slots with sorted neighbour lists, so it does not depend on timing or on the thread count.
  - Shared output is limited to printf under a mutex (which affects only line order) and the tbest[t] slots.
  - The final best is chosen by size and then lowest t.
  - So a thread's output cannot depend on timing or on other threads, apart from the header recording `--threads`. My one-thread run confirms this for thread 0.
- **`--rounds`.** In rr.cpp, `--rounds` only bounds the loop `for r = 1..rounds` and is copied into the header and the RESULT line. Runs with 1301 and 1357 therefore match runs with 1500 and 20000 up to those rounds. My 300-round run is consistent with this.
- **Reading code files.** read_code in cwlib.hpp drops everything after `#` on a line, and rr.cpp sorts the code after reading. Stage 3's input with header `--rounds 1301` is therefore read as the same code as the original file with header `--rounds 1500`.
- **Stage 3 header.** rr.cpp writes the header as "rr", n, d, w, two fixed file-name markers and then the options exactly as given, followed by `| round 1357 M=4303`. For the rebuild's stage 3 arguments this is `--seed 7301 --rounds 1357 --iters 50000 --fmin 0.005 --fmax 0.03 | round 1357 M=4303` after the markers. That is the object's first line exactly.
- **cwlib64.hpp.** It differs from cwlib.hpp only in the CSR offset type: `vector<long long> off`, `long long deg`, and long long loop indices over offsets. The graph has 175621340 edges, so its adjacency array has about 3.5x10^8 entries and needs 64-bit offsets. This matches the package's description of it as a 64-bit-offset variant used by orb3.
- **rebuild.sh checks.**
  - The checks are honest. It checks the hosted file, the rows file and each stage output against fixed hashes, stops with FAIL on any mismatch, and compares the final file with the object using `cmp -s`.
  - It does not check program exit codes. A failed run would still fail at the next sha256 check.
- **Log consistency and stated figures.** logs/rebuild-run.log ends with `equals the object, byte for byte` and `PASS`, so it is consistent with a run that ends with the object.
  - Start 06:51:46Z and end 08:08:04Z give 1 h 16 min, as COMMANDS.md says.
  - 45m33.05s user + 55.94s system = 2789.0 CPU seconds, as README.md, RUN_IT_YOURSELF.md and COMMANDS.md state.
- **What is replayed.** The package states plainly what is replayed: three stages from the hosted file. HOW_WE_FOUND_IT.md says that the other groups' and seeds' runs are not part of the claim and are not included.

## 5. Lineage (lineage.py in my scratch folder)

The three codes are the object, my stage 1 output and the start code (as 25-digit binary expansions). Shared words, pairwise:

- object and start code: 3837
- stage 1 and start code: 3825
- object and stage 1: 4016

Stage 1's 170 orbits include 153 of the start code's 168 full orbits. These equal README.md and COMMANDS.md (153 orbits, 3825 words, 3837 words). The package does not state the object and stage 1 overlap.

## Problems found

These are minor and do not affect the claim:

- The peak memory of 1.4 GB stated in COMMANDS.md, README.md and RUN_IT_YOURSELF.md is attributed to `/usr/bin/time -v`, but that output is not in logs/rebuild-run.log, so it cannot be checked against the log. My one-thread stage 1 peaked at 1414020 kB, which is consistent with it. The header comment of how-we-built-it/rebuild.sh says "about 1.5 GB", which does not match the 1.4 GB elsewhere.
- I could not check two package statements: that the originally compiled orb3.cpp (sha256 1a21c439...) differed only in comments, and that rr.cpp is byte-identical to earlier pull requests. Neither file is in the package. They do not matter for the result, because the package's own sources reproduce the logged lines and the pinned hashes.

## Reasoning

The object passes my exhaustive check, and its size is strictly between the lower bound 4260 and the upper bound 12620 that I read from the page today. The mirror cell is not printed. The start code and its parentage check out exactly.

My independent bounded replay reproduces three things:

- stage 1's words exactly, including the pinned hash after the documented header change;
- stage 2 line for line up to round 300;
- the claimant's full rebuild log, which agrees with the original logs line for line through rounds 1301 and 1357, with all stage hashes matching the pins.

The sources support the determinism statements. The full three-stage replay was not repeated by me.

pass: true
