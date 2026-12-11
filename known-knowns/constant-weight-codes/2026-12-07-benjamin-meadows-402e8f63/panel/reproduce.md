# REPRODUCE verdict: constant-weight-codes, cell A(76,14,8)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-07T20:57:41Z

## 1. The object, checked by my own checker

I wrote my own checker (mycheck.py in my scratch folder) from the definition before reading verify-it-yourself/. It reads the file, skips the one `#` line, and for each word checks length 76, alphabet {0,1} and weight 8 (as a Python int), then distinctness, then the Hamming distance of every one of the M(M-1)/2 pairs (no sampling). Output on object/A-76-14-8-90words.txt:

```
sha256 402e8f63009c9fca24981af86feb8a318a1971841f386035bf914fbd66f644f6
header lines 1 word lines 90
M 90 pairs 4005 min distance 14
histogram {14: 3126, 16: 879}
RESULT OK
```

This matches README.md (sha256 402e8f63..., 90 words, length 76, weight 8, minimum distance 14, 4005 pairs). After my own check I ran the claimant's verify-it-yourself/check_cw.py: same sha256, same distribution `14:3126 16:879`, PASS.

## 2. The table

One plain curl request to https://aeb.win.tue.nl/codes/Andw.html (headers and body saved in my scratch folder):

- HTTP status 200 (`curl -w '%{http_code}'`), fetched 2026-12-07T20:52:51Z (`date -u` right after the request)
- Date: Mon, 07 Dec 2026 20:52:50 GMT
- Last-Modified: Mon, 07 Dec 2026 13:02:33 GMT
- Content-Length: 131721 (131721 bytes downloaded)
- sha256 of the body: 60020fb9c3d685ffd3a7e27b85a04725c9c4d23b1bdd0feac9a6c494a6bb1d14

The Last-Modified header and the body sha256 are identical to those in the-record-we-beat/RECORD.md, so the page has not changed since the claimant's fetch.

From the page source, section "Bounds on A(n,14,w)", table "Values of A(n,14,8)", row n = 61 to 76:

```
<td>-78</td><td>80<sup>s</sup>-87</td><td>89-90</td>
<td>-91</td><td>-92</td><td>-93</td><td>-95</td>
```

So n = 72: `89-90`; n = 73: `-91`; n = 74: `-92`; n = 75: `-93`; n = 76: `-95`. The cell for n = 76 shows no lower bound and the upper bound 95. The note reads: "We have 89 ≤ A(72,14,8) ≤ 90, where the lower bound follows by deleting the points of one line from AG(2,9), and removing a point from the eight lines parallel to it." Padding that 89-word code with four zero coordinates gives A(76,14,8) >= 89, which is the bar the package uses.

Mirror cell: the page's tables for d = 14 stop at w = 14 ("Lower bounds for A(n,14,14)"); a search of the source for a w = 68 entry found none. A(76,14,68) is not printed anywhere on the page, so it adds no bound beyond the w = 8 cell.

89 < 90 <= 95 holds.

## 3. Rebuild

Compiler and architecture: gcc (Debian 14.2.0-19) 14.2.0 on x86_64, Python 3.13.5, on a Linux x86-64 machine. I copied the package unchanged and ran `nohup nice -n 10 sh how-we-built-it/rebuild.sh` from the package folder. Its full output (rebuild.out in my scratch folder):

```
start code sha256 c5c043372c88af09675dd4b827d2a8a5d720552aec25ce40a40b5c2a89556e50 (89 words)
cwcsearch NW=2 n=76 d=14 w=8 mode=exchange seed=4 start=start.txt
start size 89
span dimension 75
span dimension 75 > --span-maxdim 24: span/coset enumeration skipped
one-swap neighbours: 48416 new pool words
pool size 48416
round 0: no exchange applies
final size 89 (start 89) written to s2.txt
cwcsearch NW=2 n=76 d=14 w=8 mode=tabu seed=4 start=s2.txt
start size 89, target 90
iter 1000000: size 90 conflicts 3 (best 1 at this size)
iter 2000000: size 90 conflicts 2 (best 1 at this size)
iter 2047637: size 90 found, written to best.txt
final: best size 90 (start 89) in best.txt
CPU seconds of all steps (user+system): 103.8
search output equals the object (without its first line), byte for byte
PASS
```

It ends in PASS. `diff` against how-we-built-it/logs/rebuild-run.log: identical, including the 103.8 CPU seconds the package states. `diff` of the search lines against logs/original-exchange.log plus logs/original-tabu.log: the only difference is the start file name in the first line (`start=start.txt` in the replay, `start=s1.txt` in the original log); every count (span dimension 75, 48416 pool words, conflicts 3 and 2 at iterations 1,000,000 and 2,000,000, found at iteration 2047637) agrees.

Independent replay: since rebuild.sh deletes its temporary folder, I ran the four commands of how-we-built-it/COMMANDS.md myself (gcc -O2 -DNW=2, ag29_start.py 76 4, exchange seed 4, tabu seed 4 with the stated flags) in my own folder and kept the output. best.txt sha256 028cf9c58d01182faa5a9c81d77aab22200454ea75ecdc7d7a53738dd0e6bb04, equal to the sha256 of the object without its first line; `cmp` of the two reports no difference; my checker on best.txt gives 90 words, minimum distance 14, the same histogram.

Reading of how-we-built-it/:

- Self-contained: rebuild.sh compiles cwcsearch.c, runs ag29_start.py and the two search steps, and compares with object/. None of rebuild.sh, ag29_start.py or cwcsearch.c downloads anything (the only URL is in a docstring); the start code is built locally and its sha256 checked.
- Randomness: cwcsearch.c seeds xoshiro256** from `--seed` through splitmix64 (`rseed`), uses rejection sampling for unbiased draws, and calls no clock, pid or system RNG. The start code's random choices come from Python's `random.Random(4)`. Both match COMMANDS.md.
- Add stage (`tabu_addword`): up to `--add-samples` (default 2000) random weight-8 words from the seeded generator, keeping the one with the fewest conflicts and stopping early at zero. A conflict is `inter > T` with T = w - (d+1)/2 = 1, i.e. two shared 1s, i.e. distance below 14. Matches COMMANDS.md.
- Move rule: per step K = min(16, number of conflicting words) words are evaluated; when the list has no more than 16 words the whole list is used, otherwise 16 random draws (with replacement). For each word every move of a 1 to a 0 position is scored by the exact change in conflicting pairs (the delta table counts pairs at intersection T that would become conflicts and pairs at T+1 that would be resolved; I checked this is correct for all intersection values). Best delta wins, ties at random. Both moved positions become tabu in that word for 10 + rbelow(11) = 10 to 20 steps, unless the move leaves zero conflicts (aspiration). It stops at zero conflicts or `--iters`. Matches COMMANDS.md.
- The comparison in rebuild.sh is `grep -v '^#' object/... | cmp -s - best.txt`: a byte-for-byte compare of the object without its one comment line, as stated. The program writes the code sorted, so the comparison is against a fixed canonical order. Honest.
- CPU time: the 103.8 s stated in README.md and COMMANDS.md agrees with logs/rebuild-run.log, and my replay reported the same 103.8 s.

## 4. AG(2,9), built independently

ag29check.py in my scratch folder implements GF(9) as pairs (a, b) = a + b·i over GF(3) with i^2 = -1 (checked: every nonzero element has exactly one inverse, multiplication distributes over addition), builds the lines of AG(2,9) as all point sets {P + tD : t in GF(9)} for every point P and nonzero direction D, and checks 90 distinct lines of 9 points with every pair of the 81 points on exactly one line. The coordinates are the 76 points left after deleting the five points (0, y), y = 0..4, of the line x = 0, in the order x then y, which is how the claimant's docstring defines the coordinates.

ag29_start.py 76 4 run in my scratch folder: sha256 c5c043372c88af09675dd4b827d2a8a5d720552aec25ce40a40b5c2a89556e50 (equal to the value in COMMANDS.md and rebuild.sh), 89 lines. My check:

```
GF(9) field checks OK
AG(2,9): 81 points, 90 lines of 9, every pair of points on exactly one line
start words 89 distinct 89
words not an 8-subset of exactly one line: 0 ; distinct lines used: 89
the deleted line x=0 used: False
start weights [8] min distance 14
object words in start code: 0 of 90
```

Every start word is an 8-point subset of a line of AG(2,9) on the 76 remaining points, each from a different line (89 of the 90 lines; the partly deleted line is the one dropped); 89 words, weight 8, minimum distance 14. None of the object's 90 words is in the start code, as README.md says.

## Problems found

- Minor wording, not affecting the claim: README.md says the search "took 2,047,637 steps" and COMMANDS.md says it reaches the code "at step 2,047,637". In cwcsearch.c the zero-conflict test runs at the top of iteration `it` before any move of that iteration, so the logged `iter 2047637` means 2,047,636 moves had been applied.
- The original exchange log names its start file s1.txt while the replay uses start.txt; only a file name, every count agrees.

No problem bearing on the claim.

## Reasoning

The object is exactly what README.md says: 90 distinct weight-8 words of length 76 with all 4005 pairwise distances at least 14, checked by my own code. The live table (unchanged since the claimant's fetch, same Last-Modified and body sha256) gives no lower bound for A(76,14,8), upper bound 95, and the mirror cell A(76,14,68) is not printed; the best implied lower bound is 89 from padding the A(72,14,8) code, and 89 < 90 <= 95. The rebuild depends only on the package, ends in PASS on a Linux x86-64 machine with gcc 14.2.0, and a separate replay of the documented commands produced a file byte-identical to the object without its first line. The program's source does what COMMANDS.md says, and the start code is, by my own AG(2,9) construction, the stated line-subset code. The arXiv papers named in the success criterion are outside this role's checks and were not examined here.

pass: true
