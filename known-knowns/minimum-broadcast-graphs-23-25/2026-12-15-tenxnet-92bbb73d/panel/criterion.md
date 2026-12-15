# Panel: criterion
context: fresh general-purpose subagent, started with only this task description and read access to the package folder; no access to the contributor's conversation

Role: check that the claim meets the bank's success criterion for `minimum-broadcast-graphs-23-25` exactly
and that the package overstates nothing. Review date 2026-12-15, about 08:31 to 08:45 UTC.

## What was done

- Read every file outside `panel/`: README.md, RUN_IT_YOURSELF.md, INDEX.csv, HOW_WE_FOUND_IT.md, `object/`,
  `verify-it-yourself/`, `how-we-built-it/` (all scripts, logs, tree catalogue) and `the-record-we-beat/`.
- Ran `sh verify-it-yourself/run_checks.sh` with bytecode writing switched off. The output matched RECEIPTS.md
  and RUN_IT_YOURSELF.md line for line and ended in `PASS`, in 0.13 s.
- Wrote `panel/criterion_check.py` (standard library only, no code shared with the package, never writes a
  file). Result: `problems: 0`, `CRITERION-CHECK PASS`, 7.6 s. It has four parts:
  - **Part A:** replays the object under the bank rule.
  - **Part B:** checks INDEX.csv, the README sections and key sentences, the HOW_WE_FOUND_IT marker, that
    there is one object, file sizes, copied pages, compiled artifacts, and leaked paths at the byte level.
  - **Part C:** twelve mutated copies of the object, all of which must be rejected. All were.
  - **Part D:** a composition probe, described under the composition clause below.
- Reproduced the negative controls in RECEIPTS.md, feeding the mutated objects through stdin.
  - Deleting edge 0, 10, 20 or 32 makes `check_exhaustive.py OBJECT 23 32 5` fail from 11, 7, 9 and 9 sources.
  - A call changed to a non-edge makes `check_schedules.py` fail.
- Ran `how-we-built-it/validate_b23.py` (read-only). It reports 72 timed trees and 66 rooted classes. Tree 7
  is exactly the source-0 schedule of the object, and vertex 2 has degree 3, as HOW_WE_FOUND_IT.md says.
- Checked the cited sources independently over the web:
  - Fetched the Fakharan thesis PDF on the claim day: 675409 bytes, sha256 `50049e5c…2033a0`, identical to
    `the-record-we-beat/record.md`.
  - Fetched OEIS A007192 as JSON: sha256 `1c8d4921…2f28d2`, identical to record.md and to the contributor's
    saved response next to the package, which was read only.
  - Checked MaRDI for the Lü-Zhang paper.
  - Searched for newer results and checked arXiv 2611.34167 (25 Nov 2026), 2601.23104 and 2607.14032.
- Re-hashed the package at the end of the review. The 24 files outside `panel/` were unchanged from the
  manifest at the bottom of this report.

## Criterion, clause by clause

| Clause | Met? | Evidence |
| --- | --- | --- |
| "Give a simple graph" | yes | `n` = 23. The 33 listed edges are distinct as unordered pairs, with no loops, integer labels in 0..22 and every label used. Booleans and floats would be rejected by Part A. |
| "explicit five-round broadcast schedules from every vertex" | yes | There are 23 schedules, each with exactly 5 rounds and exactly 22 calls. |
| "23 vertices and at most 33 edges" (or the 24/35 and 25/39 cases) | yes | 23 vertices and 33 edges, which is the first case. |
| "Every source must have its own valid schedule." | yes | Schedule *i* is replayed from {*i*} alone and starts with a call made by *i*. Swapping two schedules is rejected (control). |
| Verification method: exactly n labelled vertices, no loops or parallel edges, claimed edge count; per round every pair an edge, the pairs a matching, one endpoint informed at the start of the round and the other not; simultaneous updates; all informed after at most five rounds | yes | Part A implements this rule as written: the informed set is read at the start of the round and updated at its end. Every source informs all 23 vertices after round 5. Every call is written `[caller, callee]` with the caller informed, as the README says. The package's own two checkers also pass. |
| "strictly improve the best comparable published result at claim time" | yes | 33 < 34. **Thesis:** Fakharan 2025, printed p. 20, reads "B(23) = 33 or 34 [21, 83]". Printed p. 21 reads "From 2014 till now, the values of B(23), B(24) and B(25) are unknown." This was re-read today from the byte-identical PDF. **OEIS:** A007192 (claim day) has no a(23), and its EXTENSIONS line says "Upper bounds for the next three entries a(23), a(24), a(25) are 34, 36, 40". **Newer work:** arXiv 2611.34167 (Altay, Fakharan, Harutyunyan, 25 Nov 2026) proves B(n) <= ceil(n*floor(log2 n)/2), which is 46 at n = 23 and so weaker. No source giving B(23) <= 33 was found. |
| "including compatible compositions of published objects" | yes, as far as it can be checked | **Logical argument:** B(23) >= 33 is published, so any published object or composition with 33 edges would already have settled B(23), and the 2025 thesis says it is open. **Structural probe (Part D):** the object is not a published-size minimum broadcast graph with vertices added. None of the 10 one-vertex deletions that leave 31 = B(22) edges is a 22-vertex broadcast graph. Deleting any vertex of degree 3 or more leaves at most 30 edges. None of the 75 two-vertex deletions that leave 28 = B(21) edges is a 21-vertex broadcast graph. The search is complete, with a positive and a negative control. **Caveat:** every conceivable composition cannot be excluded, and the README does not discuss compositions explicitly. |
| "State whether the candidate is a composition and identify its components." | yes | README, "Not claimed": "The object is not a composition of published objects; it was found by a SAT solver." HOW_WE_FOUND_IT.md says the same. There are no components to identify. |
| "Values in unmerged pull requests do not set the bar." | yes (not applicable) | The bar comes from a published thesis and OEIS. No pull-request values are used. |

## Packaging rules

- **One object per package:** yes. `object/` holds only `bcast_n23_e33.json`.
- **README.md sections:** yes. The sections are What, Check it yourself, Compared to, Not claimed and Credits,
  in that order.
- **HOW_WE_FOUND_IT.md marker:** yes. It carries "*Contributor text, unverified.*"
- **Files at most 1 MB:** yes. The largest file is 29,580 bytes.
- **No third-party pages copied in:** yes. There is no PDF or HTML in the package. record.md quotes only two
  short sentences of the thesis and the OEIS data line, with attribution.
- **Leaked absolute paths:** none in the reviewed state, in text or binary files.
  - When the review started, the package also contained `how-we-built-it/__pycache__/` with
    `check_witness.cpython-313.pyc` and `tree_sat.cpython-313.pyc`.
  - These were created at 08:28:56-58 UTC, before the README was finalised. Both embedded the absolute path
    of the contributor's staging folder under the machine's temp directory, which also spells out the home
    directory and project name in mangled form.
  - Another process (not this panel member) deleted the folder at 08:32:44 UTC, during the review. The state
    reviewed here no longer has it.

## README statements

- **Title and "What":** accurate.
  - 23 vertices, 33 edges, and a five-round schedule from each vertex all verified.
  - "B(23) <= 33" is correct.
  - "strictly below the best published upper bound 34" is supported by the thesis and OEIS, as above.
- **Lower bound and B(23) = 33:** properly attributed.
  - "with the published lower bound B(23) >= 33 (Lü and Zhang 2000) this gives B(23) = 33" is attributed to the
    published source and is a conditional consequence of it.
  - "Not claimed" says explicitly that the lower bound "is not re-proved in this package".
  - MaRDI (DOI 10.1007/BF02679898) gives the paper's title as "The broadcast function value B(23) is 33 or 34",
    and the thesis cites it as [21] for the cell. The paper body is paywalled and was not read.
- **Object description:** accurate. It has `n`, `rounds` = 5, 33 `edges` on vertices 0..22, and one schedule
  of five rounds per source 0..22, written `[caller, callee]`. The degree sequence 2^10 3^7 4^5 5^1 is confirmed.
- **"Check it yourself":** accurate. The last line is `PASS`, the run takes under a second (0.13 s) and uses
  only the standard library. Both verify scripts parse under the Python 3.8 grammar, as RUN_IT_YOURSELF.md says.
- **"Compared to":** accurate.
  - Thesis row: the cell text, section, printed page, URL and fetch time match record.md.
  - Thesis bibliography: [21] is Lü-Zhang, Acta Math. Appl. Sinica (Engl. Ser.) 16 (2000) 329-331, and [83] is
    Mitchell-Hedetniemi, JCISS 5 (1980) 141-151, as record.md states. The thesis's entry for [21] adds two
    co-authors that MaRDI does not list; the README follows MaRDI.
  - OEIS row: "no term (data ends at n = 22)" is correct.
- **"Not claimed":** all four bullets accurate. Nothing about uniqueness, n = 24 or n = 25 is claimed.
- **Credits:** bibliographic details match MaRDI and the thesis. The previous upper bound 34 is credited to both
  [21] and [83] "as cited by Fakharan". The thesis cites both for the cell without saying which bound comes from
  which, so the hedge is acceptable.

## INDEX.csv

There is one row: `minimum-broadcast-graphs-23-25, B(23), 33, 34, 2026-12-03T03:28:07Z,
object/bcast_n23_e33.json, 92bbb73d…381088b`.

- The value 33 equals the object's edge count.
- The table value 34 is the published bound in the README and record.md.
- The fetch time is the thesis fetch time in the README and record.md.
- The file name exists, and its sha256 matches the object.

The row is consistent with the README and the object.

## Problems and fixes

**Required (blocking):** none outstanding.

**Resolved during the review:** the leaked absolute path in the two `__pycache__/*.pyc` files. Make sure the
published artifact is built without bytecode folders (for example with `PYTHONDONTWRITEBYTECODE=1`, or by
deleting them before publishing). Rerun a byte-level leak scan on the final artifact; Part B of
`panel/criterion_check.py` does this.

**Recommended (non-blocking; none affects the criterion):**

1. **Time limit mismatch.** HOW_WE_FOUND_IT.md says "With a 180-second limit, tree 7 was satisfiable", but
   COMMANDS.md gives the producing run as `--solve-seconds 120`. Make them agree.
2. **Python version.** COMMANDS.md says "Python 3.10 or later", but `solve_b23_case.py` uses
   `hashlib.file_digest`, which needs Python 3.11. Change the requirement or the code.
3. **Compared to.** Optionally cite the OEIS EXTENSIONS line (upper bound 34 for a(23)) as the OEIS cell. Also
   optionally add one sentence on compositions: since B(23) >= 33 is published, a composition giving 33 would
   already settle B(23), which the 2025 thesis reports as open.
4. **Claim-day fetch.** Optionally note in record.md that the thesis was fetched successfully on the claim day.
   This panel's fetch at about 08:35 UTC on 2026-12-15 returned the identical bytes, which supersedes the 403
   re-fetch recorded there.
5. **Credits.** Optionally credit Mahéo and Saclé (Discrete Appl. Math. 53 (1994) 275-285), whom OEIS credits
   for n = 20-23.
6. **Dangling references in `tree_sat.py`.** Comments refer to files that are not in the package
   (`bcast_sat.py`, `campaigns/canonical_root.md`, `campaigns/coverage.md`, "saved C++ runs"). The code paths
   involved (`canonical_root`, `no_low_to_three`) were off in the producing run according to
   `logs/result.json`, so this is harmless.

**Not checked by this panel member:** the rebuild path (PySAT 1.9.dev25 plus CaDiCaL 2.1.3, CNF sha256 MATCH)
was not run. It is not part of the criterion. RUN_IT_YOURSELF.md says that any other solver model "passes the
same checks". From reading the encoding in `tree_sat.py`, every model forces a valid schedule for origins 1..22,
the fixed tree for origin 0, and exactly 33 edges, so that sentence is plausible.

## Manifest of the reviewed state (sha256, files outside panel/)

```
f31f0663cb2722c7c78dcad060d71cd2165f569a7f2b24f2f2bfefb2b67633a2  HOW_WE_FOUND_IT.md
a8b3af053e4c3ebc6b35d5af0b81ebbe1e521355c483821133e7a64104dbdf81  INDEX.csv
b736d88708321409f55bd5178db72627d6fc8ffc4f940834d3e7a602d7c373f2  README.md
eaa6fe950cdaba009f4d861ec3a7a0fc198f5db4414a691dae89e476ec30214c  RUN_IT_YOURSELF.md
3e462c2f750aa6189308b66e5d8888be0a4f3fbd59aa1d26967f9db81122456a  how-we-built-it/COMMANDS.md
c057b9d32c5e4c978738118b8b58ebcc2ef5626b50afc03f9c85777235a76bcc  how-we-built-it/PREREG.md
04d3100c6a55d6ba73219b2c305834a555a0cc84e573a185c4411cf9f486ac59  how-we-built-it/build_schedules.py
b22d37d06cd1ba1afcd5a80d8a7d44e47ce94b897a520ba631554c2e284a316e  how-we-built-it/check_bcast.py
7c8bc61edd785d60c379e31957a4d8f1f3ded38cafb4b6d2257a07e1263be2af  how-we-built-it/check_witness.py
a900e42ebdd771bdb3362713737aa75d4adc31f34f50c4e502505e984e01f5ec  how-we-built-it/logs/result.json
77883a441cea59e68df83d011d6126f2423d26f0dc98dcd658f32baa23d45dfd  how-we-built-it/rebuild_cnf.py
7a98cd9d00f78cae99dc2d3a8b98757f70e337184826d77dadf2086ca618c138  how-we-built-it/requirements.txt
7bbbc1d0e72d3faee8ecb07688d10f3785eade15ed142d371047f4f28b103347  how-we-built-it/solve_b23_case.py
39a43473aec535dc314326c2c79e889933ce1149394f717c8b380b6476ee5ddd  how-we-built-it/tree_reps_23.json
1603583989c2b55ac2ba499819d34aa1f7e9d385b21a48867abaf36fdc38c88c  how-we-built-it/tree_sat.py
98a42ce129caefe4bdcb25b993b81816877b67aae4c2fe9da9f0bf6da6e6c9be  how-we-built-it/trees.py
8dfdb50526bbebb6f002cccb35f133a0b474e173e2c5be4d183040a4dc1e67b9  how-we-built-it/trees_23.json
731dce6595d0bbc716135ef9b505fbfb5938441a6de3cb5b0817191efdfb1b1c  how-we-built-it/validate_b23.py
92bbb73dfdba575fe273b575f51164a35c5b926642b7d151881ed09e7381088b  object/bcast_n23_e33.json
168d3636cdc79b260051cc9d4246be8c072f6b18c6ae850047c1984dc19b4e87  the-record-we-beat/record.md
9a9d231c2045ace53b90a6dd325e7d359b41bb4c8acc421256f1a826345ce483  verify-it-yourself/RECEIPTS.md
887e8a9c90a9477c0c56f4383dc97e140c0c2aef762658e6b7cb254cfa9dfdb1  verify-it-yourself/check_exhaustive.py
f79c3de408bc3f60c3fde026ef21bc537ae8be593793ec5eb91da7a80c1810ae  verify-it-yourself/check_schedules.py
83a86bf92d6672b51501e884ee2e1cbcfda2e075a7924843239b5d597197be0c  verify-it-yourself/run_checks.sh
```

The verdict below covers the criterion and the README's accuracy for this reviewed state. If any file above
changes, the verdict needs re-checking.

pass: true
