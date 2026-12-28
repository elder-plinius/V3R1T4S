# Novelty review of CAN(3, 38, 5) ≤ 343

context: fresh subagent

I find a strict improvement of **18 rows** over the applicable live step and 22 over the historical step. No equal or smaller published witness at this width or wider turned up. My decision covers this bound only. The projective construction, shifted copies and related repair methods already have precedents. I do not infer optimality or priority over unpublished work.

## Evidence and reproduction

One GET of [Smolen’s primary CSV](https://raw.githubusercontent.com/chrispbsmolen/ca-tools/main/table/ca_table.csv) returned HTTP 200 at **2026-12-28 16:22:19 UTC** (Date header, cache HIT, source age 254 seconds). [Headers](novelty-table.headers) and [body](novelty-table.csv) are retained. SHA-256 `0b01d63e24c3b8a4533a76cb248dac086b997c9f62f4278a6d98d587b6e56f48` matches the scout bytes. Line 14466 reads `3,5,44,361,VERIFIED,S7` in t,v,k,N,tier,source order. The credited [Bai XunDi submission](https://github.com/chrispbsmolen/ca-tools/pull/8) gives **361** for k=38 after width projection. Taking the exact width row alone (NIST 546) would be wrong.

From the review directory run `python3 -B panel/novelty-compare.py` with NumPy. See [independent code](novelty-compare.py), [results](novelty-comparison.txt) and [search receipts](novelty-search.json). I checked the shape, integer range and all 8,436 triples in the literal array, using a histogram of the base-five tuple codes. All 125 bins were present each time. Every row was uniquely necessary for at least 119 triples. The witness SHA-256 is `16ce24ff880ee9fa22608a144b45fc0ed4f4325b95602a65e6df5ae130cb9f52`.

## Stair steps and propagation

At t=3, v=5 and k≥38 the download contains 136 CITED and 32 VERIFIED rows. I kept all these, without excluding disputed twins. Even including the one SCREENED entry gives nothing at or below 343.

| Width | 36 | 37 | 38–44 | 45–52 | 53–54 | 55–61 | 62 | 63 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Live N | 325 | 339 | 361 | 365 | 365 | 372 | 373 | 404 |

I read the [supplied image](../claim/colbourn.png) directly. It shows Colbourn eCAN 349 at 36, 365 at 37, 48 and 52, and 373 at 55. The CAs 0.25-1 column is separate. The image does not itself establish the URL, snapshot date or later steps. The entire CSV series labelled `colbourn-2024-11-ug` places its minimum for widths ≥38 at (52,365), line 1736. I used [the supplied provenance](../claim/manual-source.md) and did not reaccess the unavailable original, homepage, ASU, legacy endpoints or restricted PR web views.

* [Bergeron](https://github.com/MichelBacon/covering-arrays-rms-extension) and the [78-entry list](../claim/bergeron.csv) end five-symbol improvements at k=37 with 350. Substitution of seven copied columns into his formula gives five layers and 250 + 125 = 375. The [40 Numaro results](../claim/numaro.json) contain no (t,v)=(3,5). [Derived entries](../claim/derived-v5.csv) start at 1,425 rows.
* For each eligible t≥3 and v≥5 I also checked the standard guaranteed residual bound floor(N / v^(t−3)) for k≥38+t−3, then unrestricted symbol fusion to five. For v=5 and t=4,5,6 the minima are 493, 672, 849. Larger alphabets give at least 624 across all strengths. These are recipe bounds, not lower bounds on particular slices. The usual one-column addition to 339 costs 100 rows. [Chateauneuf–Kreher doubling](https://rdrr.io/cran/CAs/man/CK_doubling.html) from width 19 gives 245 + 4 × 40 = 405.
* [Shokri and Moura](https://doi.org/10.1002/jcd.21963) give the related 385 at width 62 by 2-plication. [Shokri, Moura and Stevens](https://arxiv.org/abs/2510.13122) extend the 31-column RMS starting point to strength four. [Generalized Bush CPHFs](https://arxiv.org/abs/2612.15106) at q=5, t=3 need n≥3 to reach width 38, hence at least five family rows (even the Sherwood expansion uses 605 rows). Neither the [order-seven paper](https://doi.org/10.3390/math12121908), [balanced arrays](https://arxiv.org/abs/2510.17596), [qualitative independence](https://arxiv.org/abs/2607.18674), nor the [IRSI strength-three report](https://irsi.ai/notes/ca-strength3-note/) yielded an applicable tie.

## Deletions, symmetry and small edits

Every one of Bai’s 361 rows has **seven pairwise column-disjoint triples** on each of which that row uniquely supplies a tuple. I found them by scanning the 13,244 triples and accepting a disjoint singleton witness for each row whenever possible. Removing six arbitrary columns leaves a witness for every row. No further row deletion can preserve coverage, even after column or symbol permutations.

I also bounded the number of changes to retained entries needed to obtain this literal witness. Allow arbitrary row and column permutations and independent symbol permutations within columns. Allow arbitrary additions or deletions of exactly the dimensional differences, including arbitrary values in new rows and columns. For every column pair sort the 25 joint counts. These signatures are invariant under the permitted symmetries. One changed cell can increase the positive discrepancy by at most one per incident pair, at most m−1 units across m retained columns. Sorting cannot increase this cost. A free added or deleted row changes each pair by one unit in just one direction.

For each rank of the 25 counts I sorted across pairs and summed positive excesses in each direction separately. Matching sorted values minimizes positive excess by uncrossing. With surplus pairs, using the smallest required counts on the high side and largest on the low side can only weaken the test. I subtracted the free row allowance in its applicable direction and divided by m−1, rounding up. The code also checks the flattened counts and top-five sums. The resulting lower bounds exclude a simple projection, padding, relabelling or a few cell substitutions.

| Input, rows × columns | Minimum edits to retained cells |
|---|---:|
| Bergeron 325 × 36 | 61 |
| [Gettings 339 × 37](https://github.com/chrispbsmolen/ca-tools/pull/302) | 57 |
| [Go Check Yourself 343 × 37](https://gocheckyourself.org/covering-arrays/) | 95 |
| [LaVerdi 344 × 37](https://github.com/alexanderlvdi/covering-array-search) | 70 |
| Bergeron 350 × 37 | 45 |
| Bai 361 × 44 | 501 |
| CPHF 373 × 56 and Singer certificate 373 × 62 | 437 each |
| Shokri–Moura 385 × 62 | 135 |

The stored live matrices match their table hashes. I computed pair histograms directly from the supplied Singer certificate using nonzero vectors and one zero row. These edit bounds concern the supplied seeds and the stated operations. They do not exclude arbitrary replacement of whole blocks. The 339-row predecessor already uses 75 plane rows and a 20-row grid. The new schedule handles seven shifted pairs and 123 + 125 projective rows alongside 95 completion rows. The shared method is material prior work. In particular, GCY’s matching row count is **one column short**.

## Searches and limitations

On 28 December 2026 I searched the preceding 24 months and included 2024 literature. I used web and arXiv literature searches for the spaced and compact CAN(3,38,5) and CA(343,3,38,5) parameters, strength-three bounds, RMS extensions, CPHF, five symbols, ALCA, LFSR and covering-array records. GitHub code searches included the literal filename and parameter strings. A [RuffledZest run log](https://github.com/RuffledZest/covering-arrays/blob/1e4f694db5befe830e6f5547fb7623f01e39f5d9/docs/phase-5a/runs.csv) listed a target marked unrun. A second CSV hit was a substring of a different cell. Two exact commit searches gave no hits. A broader commit query encountered a 403 rate limit and was not retried.

I screened titles and available bodies of 415 closed Smolen PRs in six date windows and two open PRs via the GitHub connector. The open submissions concern strength two and [five arrays](https://github.com/chrispbsmolen/ca-tools/pull/417) over 3, 22 or 24 symbols as checked in the changed file list. The [V3R1T4S](https://github.com/elder-plinius/V3R1T4S/pull/1508) all-state title searches yielded only the 339 × 37 claim. I found no matching entry in the supplied [trophy list](../claim/TROPHY_CASE.md) or [4,310 paths](../claim/known-paths.txt) pinned at f3b19b475065f35d0a7f93e8a6078c9b2f12566e.

I checked [Sitjar’s releases](https://github.com/tns-research/covering-array-records/releases) and [array inventory](https://github.com/tns-research/covering-array-records), including v1.10 at 291 × 32, and the [Bai deposit](https://doi.org/10.5281/zenodo.23787055) file references and matching supplied 361 × 44 and 385 × 62 arrays. [Bergeron](https://github.com/MichelBacon/covering-arrays-rms-extension/releases) and [Falconcine](https://github.com/falconcine/cphf-covering-arrays/releases) showed no releases. [Yuan’s release listing](https://github.com/JackYBT/improved-math-records/releases) concerned packings. The Zenodo record pages, LaVerdi release page and some dynamic asset lists were unavailable, so this is a check of accessible manifests, listed assets and supplied matrices, not every archive. I found no contrary numerical result. No new construction search or publication was made.

pass: true
