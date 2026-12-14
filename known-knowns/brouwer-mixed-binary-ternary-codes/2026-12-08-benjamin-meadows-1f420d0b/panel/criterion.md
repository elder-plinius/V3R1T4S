# CRITERION verdict: brouwer-mixed-binary-ternary-codes, cell N(3,10,5)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T16:19:34Z

## 1. Bank entry

One curl request at 2026-12-08T16:14:28Z to https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json: HTTP 200, 6427050 bytes, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.

A script in my scratch folder found exactly one entry with id brouwer-mixed-binary-ternary-codes and compared its fields with the brief's quoted text by string equality:

```
matches 1
success_criterion equal: True
verification_method equal: True
```

## 2. My own all-pairs check (written and run before I read verify-it-yourself/)

My script reads every non-empty line that does not start with `#`, requires length 13, symbols 0/1 in the first 3 places and 0/1/2 in the last 10, checks distinctness, and computes the Hamming distance of every pair in a plain double loop (no sampling):

```
sha256 1f420d0bde06f16f6d5838cf90d1c11b84e8aee82bb080a9cbc832241ab42d78
M 767 bad_lines 0 distinct 767
pairs 293761 expected 293761 min_distance 5 pairs_below_d 0
```

Distance distribution from a second script of mine: `5:25810 6:37752 7:25261 8:80641 9:65557 10:34847 11:18214 12:5144 13:535`, identical to the one in RUN_IT_YOURSELF.md.

Mutation check of my checker: appending the word 0000000000001 gave `min_distance 1 pairs_below_d 20`; putting a 2 in a binary place of one word gave `bad_lines 1` (766 words read). Both planted faults were caught.

Afterwards I ran the claimant's verify-it-yourself/check_mixed.py on the object: exit 0, last line PASS, same sha256, pair count and distribution as above, 0.245 s wall time (README's "seconds on a laptop" holds).

The file has exactly one comment line (the first) and 767 lines of 13 characters; the words are in lexicographic order.

## 3. Live table cell and literature

One curl request at 2026-12-08T16:14:29Z to https://aeb.win.tue.nl/codes/23codes.html: HTTP 200, 52065 bytes, sha256 846761159fcca6e798ad80433cdccf757497382644f0513c2a53f4538e6af8e7. This is the same sha256 as recorded in the-record-we-beat/RECORD.md, so the page has not changed since the claimant's fetch at 15:53:28Z.

Section "d = 5" has two tables. The second has header row `m\n | 8 9 10 11 12 13 14`; in its row m = 3 the cells are `216`, `486-601`, `736-1519`, `1944-3964`, so column n = 10 holds:

```
<td>736-<font color="purple">1519</font></td>
```

Lower bound 736, upper bound 1519. 767 > 736 (margin 31) and 767 <= 1519; m = 3 >= 1 and n = 10 >= 1. The only note naming this cell reads: "The bounds N(7,4,5) ≥ 45, N(8,4,5) ≥ 85, N(9,4,5) ≥ 144, N(10,4,5) ≥ 235, N(7,5,5) ≥ 104, N(5,8,5) ≥ 513, N(3,10,5) ≥ 736 are due to Oscar Sanchez." It gives no date and no construction.

Literature search: one request at 2026-12-08T16:18:08Z to the arXiv search for "mixed binary ternary codes", all fields, sorted newest first: HTTP 200, 10 results. None of them reports a value for N(3,10,5); the only coding-bounds paper among them is arXiv:1606.06930 (Litjens, semidefinite upper bounds, already cited on the table page). No result at or above 767 was found.

## 4. The package's statements

Scope sentence (README, first paragraph under "## What"): it claims 767 distinct words in {0,1}^3 x {0,1,2}^10 with minimum distance 5, above the lower bound 736 and not above the upper bound 1519 of the cell as fetched at a stated time. Each part is established above. It claims nothing more.

Credits: the 736 is credited to Oscar Sanchez "credited on the page in the note quoted in the-record-we-beat/RECORD.md (the note gives no date and no construction)": this matches the page, and RECORD.md quotes the note verbatim. The table is credited to A. E. Brouwer with the URL, and the original 1998 paper (Brouwer, Hämäläinen, Östergård, Sloane) is cited as the page cites it.

Banned words: a case-insensitive search for solved, first ever, breakthrough, world record, record-breaking and unprecedented over the whole package finds only "solved exactly over GF(K)" in a code comment of how-we-built-it/mk_pslq.py (linear algebra, not a claim). No overstatement.

(a) Other people's codes: a search for 13-symbol code words finds them only in object/N-3-10-5-767words.txt. Step 1 runs without ILS_INIT (from the empty code), per COMMANDS.md, rebuild.sh and logs/original-step1.log.

(b) Run times: README.md, RUN_IT_YOURSELF.md and COMMANDS.md each give 52.6 CPU seconds for the replay; logs/rebuild-run.log reads "CPU seconds of all steps (user+system): 52.6". rebuild.sh takes this from the shell's `times` (all child processes), so the documents are right to say it includes compiling and writing the group files. The log's own label ("of all steps") is narrower than what it measures. This is a wording nit and not material. COMMANDS.md says the original logs record no times, and they record none.

(c) Counts and settings, checked against the logs and by running the scripts in my scratch folder:
- Step results 738 at 2964 (target 737, 8000 steps), 764 at 27378 of 40000, 765 at 14322 of 40000, 767 at 11299 of 40000: these match logs/original-step1..4.log and logs/rebuild-run.log.
- `mk_pslq.py 3 10 5 736 40 2 DIR 0 3 1` wrote 120 files (120 listing lines). Its spec_pgl9_o12_1-3-6_bs_32.txt is byte-identical to spec-step1.txt. `subgroups.py spec-step1.txt 3` and `subgroups.py spec-step2.txt 1` reproduce spec-step2.txt and spec-step3.txt byte for byte.
- `groupord.py` prints 12, 4 and 2. `subgroups.py spec-step1.txt` lists 8 classes with orders 6,6,6,4,3,2,2,2, which matches the sub0_o6 to sub7_o2 labels in logs/subgroups-from-step1.txt. `subgroups.py spec-step2.txt` lists 3 subgroups of order 2. Number 0 is generated by a, number 1 is spec-step3.txt (b), and number 2 is a product of a and b.
- I read the generators off the spec files with the image rule y[p_j] = x_j. They equal the cycle notation given for a, g and b. All symbol maps are the identity, so "none of the maps changes symbols" holds.
- On the object, with my own script: closed under b, 93 words fixed, 337 swapped pairs, 430 orbits, as stated.
- In orbit_ils.c, tabu tenure is 7 + rnd(0..20) when there are more than 1000 candidates and 7 + rnd(0..5) otherwise, so "7 to 27; 7 to 12 when at most 1000" is correct. Restarts are controlled by ILS_STALL=4000, and the random generator is seeded only from the seed argument (the program reads no clock).
- Log-file summaries: from step 1, sizes 738 to 764 over seeds 1 and 2, with sub3_o4 seed 1 = 764 (step 2). From step 2, sizes 764 to 766. More runs: k4 seeds 7 to 12 give 750 to 756; a_from765 and triv_from765 give 765 each; triv_from765b gives 765 and 766; k4sub1_from765b gives 767 (s1) and 765 (s2). From the object: 6 runs, all 767. All of these match the four files.

(d) Runs and files outside the package are named as such: the run folder names are marked "(not included)", the earlier build of orbit_ils.c without ILS_INIT is stated plainly, and the o18 line and the other 765-word code are stated not to be part of the route.

(e) Over the whole package: no AI system, model or company is named, there are no absolute or home-relative paths, no e-mail addresses, and no host names. The only matches for host-name patterns were substrings of "improved"/"improvement". The platform string "macOS 27.2.1 arm64" names no machine.

I did not run how-we-built-it/rebuild.sh; byte-for-byte reproduction is outside this role. The run times and counts above were checked against the logs and against the scripts I could run cheaply.

## Problems found

None material. One wording nit: the logs/rebuild-run.log label "CPU seconds of all steps" understates what `times` measures, though the three documents describe it correctly.

## Reasoning

The bank text matches the brief verbatim. The object is 767 distinct words with the correct alphabets and minimum distance 5, checked exhaustively by my own script. The live cell, re-fetched now and byte-identical to the claimant's snapshot, reads 736-1519, so 767 is strictly greater than the lower bound and within the upper bound. My same-day arXiv search shows no prior value at or above 767. The package's scope sentence, credits and counts agree with the page, the logs and the scripts, and it uses no overclaiming language.

pass: true
