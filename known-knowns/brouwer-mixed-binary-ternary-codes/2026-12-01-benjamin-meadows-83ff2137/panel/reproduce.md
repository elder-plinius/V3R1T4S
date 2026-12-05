# REPRODUCE verdict: brouwer-mixed-binary-ternary-codes, cell N(3,11,3)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T03:37:10Z

## 1. Own checker on the object

I wrote my checker (my scratch folder, mycheck.py, Python standard library, run with `-I`) from the definition before reading anything in verify-it-yourself/, and did not use the claimant's checker for any result below.

How it covers every pair: for each place p (14 places) and symbol s, a bitset B[p][s] has bit j set when word j has symbol s at place p. For word i, the 14 bitsets B[p][w_i[p]] are shifted right by i+1, so bit k stands for word i+1+k, and they are summed in a bit-sliced 4-bit counter. That gives the number of agreeing places for every pair (i, j) with j > i; distance = 14 - agreements. The histogram is taken over every pair, and its total is compared with C(40824, 2). Tested first on two small hand-checked files (one with known distances 1, 2, 3, 3, 5, 5, one with a duplicated word, which it rejected with a distance-0 pair).

Output on object/N-3-11-3-40824words.txt (2.4 s):

```
sha256 83ff2137117ca24fb832065ffebfcd16fcdf08d70f861296e5bab2af18eb8f4e
comment lines 1 word lines 40824
bad length/alphabet lines 0
distinct 40824
pairs counted 833279076 expected 833279076
distance histogram 3:1558602 4:6872283 5:19494189 6:53933607 7:110296971 8:158627484 9:180901350 10:157698009 11:93242745 12:39167712 13:10339407 14:1146717
minimum distance 3
PASS
```

The sha256, the word count 40824, the minimum distance 3 and the full distance distribution are identical to README.md and RUN_IT_YOURSELF.md. Every line is 14 characters, 3 binary then 11 ternary.

## 2. The live table

One plain curl request, taken at 2026-12-01T03:36:13Z (date -u just before):

- HTTP status: 200
- Date: Tue, 01 Dec 2026 03:36:14 GMT
- Last-Modified: Thu, 26 Nov 2026 21:32:30 GMT
- ETag: "cb11-66134ae426095"
- Content-Length: 51985 (body 51985 bytes)
- sha256 of the body: 652d59273303e54edef4915dd5dbb076b42bfc3f66a3bc9057d49d2bbd4c03d4

This is the same sha256, Last-Modified and ETag as in the-record-we-beat/RECORD.md, so the page has not changed since the claimant's fetch.

Axes: the d = 3 section says "with m indexing the rows and n indexing the columns"; the second d = 3 table's header row is `m\n | 8 9 10 11 12 13 14`. Row `<th>3</th>` reads 1944-2464 (n=8), 5832-6846 (n=9), 17496-18589 (n=10), `<td>40095-52488</td><!--Codigo-->` (n=11). So N(3,11,3): lower bound 40095, upper bound 52488.

Note on the page: "The bounds ... N(3,11,3) ≥ 40095 were announced by Código. All follow from the last two. No explicit construction was given." It is followed by an HTML comment with "11T03D_D3_40095 / Matriz de triples: 11000 10100 01100 21100 12100 11200 / (that is: 55 cosets of a 3^6 code given by the above)". This matches RECORD.md.

40095 < 40824 <= 52488 holds (margin 729).

## 3. Rebuild

Copied the package into my scratch folder and, from the copy, ran `nice -n 15 sh how-we-built-it/rebuild.sh` once (Apple clang version 21.0.0, target arm64-apple-darwin27.2.0; python3 on PATH is Python 3.15.2). Output, exit 0, 4.3 s wall:

```
built coset graph V=1944 E=173016 target=56
ARW final best=56 moves=488934
search reached the target size
search output equals how-we-built-it/cosets.txt, byte for byte
expanded words: 40824
expanded cosets equal the object (without its first line), byte for byte
PASS
```

It ends in PASS and matches logs/rebuild-run.log line for line, including the move count 488934, on a different compiler/architecture from whatever produced the log (so the search is seed-deterministic as claimed).

Reading how-we-built-it/:
- Self-contained: rebuild.sh uses only how-we-built-it/coset_search.cpp, how-we-built-it/cosets.txt, how-we-built-it/expand_cosets.py and object/; the matrix A is hard-coded in both programs (the same six rows as the page comment). Temporary files go to a mktemp folder. No network, no outside files.
- Honest comparison: the search output is compared with cosets.txt by `cmp -s`; then cosets.txt is expanded and compared by `cmp -s` with `grep -v '^#' object/...`. The object has exactly one `#` line (its first line), so this is a byte-for-byte comparison against the object without its first line. Because the search output must equal cosets.txt first, expanding cosets.txt instead of the search output is equivalent.
- The search program does what COMMANDS.md says: builds C from [I6 | A], computes the least weight of each of the 243 cosets (0,...,0,z) + C, joins cosets (b,z), (b',z') when popcount(b xor b') + minweight(z - z') < 3 (173016 edges), then a random greedy fill and (1,1)-swaps (a vertex outside with exactly one neighbour inside replaces that neighbour, then refill), stopping at the target; splitmix64 RNG; time only decides when to stop. Two details not mentioned in COMMANDS.md: when no swap candidate is found in 64 tries it removes 3 random vertices, and after 200000 non-improving moves it restarts from the best set. Neither affects correctness, since the output is checked directly. Line 48 has a dead assignment overwritten on the next line; harmless. The fixed-size second phase was not reached (output says "ARW final best=56", SUCCESS from the first phase).

## 4. Independent coset structure

My own script (my scratch folder, mycosets.py) read the six rows from the HTML comment for 11T03D_D3_40095 in my fetched page source, built C = {u | uA mod 3 : u in F3^6}, and checked each consecutive 729-word block of the object against b x (r + C) with b, r taken from how-we-built-it/cosets.txt (b bits in order bit0 bit1 bit2, r = (0^6, base-3 digits of z)):

```
matrix rows from page comment: ['11000', '10100', '01100', '21100', '12100', '11200']
|C| = 729
min nonzero weight of C (= min distance, linear code): 3
object words 40824 cosets listed 56
blocks equal to b x (r + C): True
distinct cosets: 56
union size 40824 equals object set: True object distinct: 40824
min over coset pairs of d(b,b') + minwt(r-r'+C): 3
PASS
```

So the object is exactly the union of 56 distinct cosets of {0}^3 x C, and (as a cross-check of the exhaustive pair count) every pair of cosets satisfies the compatibility condition with minimum 3. A side observation: the last two columns of A are zero, so C is zero in its last two places (a [9,6,3] code padded with two zeros); this does not affect anything above.

After finishing my own checks I looked at verify-it-yourself/ only to confirm that its expected output (RUN_IT_YOURSELF.md) agrees with mine; I relied on none of it.

## Problems found

none (the two undocumented search details in section 3 are descriptive gaps, not errors).

## Reasoning

The object file has the stated sha256 and is 40824 distinct words of 3 binary plus 11 ternary places with minimum distance 3, shown by an exhaustive all-pairs count of my own. The live table, unchanged since the claimant's fetch, gives 40095-52488 for N(3,11,3), so the size is strictly above the lower bound and within the upper bound. The rebuild runs from the package alone, reproduces the coset list and the object byte for byte and ends in PASS, and my independent construction of C from the page's matrix confirms the 56-coset structure. The literature search on the day is outside the REPRODUCE role and is not judged here.

pass: true
