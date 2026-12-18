context: Claude Code subagent, fresh context

[Edited 2026-12-11 at the maintainer's request on the pull request: the numbered answers to open questions were replaced by plain sentences, and the reliance on a closure program that is not part of the package was replaced by a plain statement of what the shipped check does. The checks, numbers and verdict are unchanged.]

role: criterion
cell: [[37,26]] qubit stabilizer code, target codetables-binary-linear, win p1

Read only this cell's package folder (hashes in the contributor's hash list verified OK). One live fetch per cell was made: codetables.de QECC page, form parameter q=4 (the form's code for qubit codes), n=37, k=26; HTTP 200, page sha256 10faaccd7d1a1fa20826fc62759f4b5a28fc5c18709700e68028de90fe507653. Quoted live text: "Bounds on [[37,26]] 2 lower bound: 3 upper bound: 4", construction listed as "[[37, 26, 3]] quantum code". This matches the-record-we-beat/README.md.

p1, verbatim: "A quantum-code record: an explicit stabilizer code [[n,k,d]] (symplectic self-orthogonality checked exactly, minimum distance computed exactly) whose d is strictly greater than the lower bound in the live codetables.de quantum-code table for that (n,k)."

Clause check (my own program, written without opening the author's verifier or receipts and not shipped in this package; its output line is quoted below):
- explicit stabilizer code: met. The entry n=37, k=26 has 11 generators as binary HX/HZ rows and as Pauli strings; the strings match the rows exactly.
- symplectic self-orthogonality checked exactly: met. All pairs of the 11 generators commute.
- independence and k = n - 11: met. GF(2) rank is 11 = n - k.
- minimum distance computed exactly: met. Exhaustive over every Pauli of weight 1, 2 and 3 (all positions, all X/Y/Z choices): none has zero syndrome, so no logical of weight 3 or less (pure to 4). A weight-4 Pauli with zero syndrome and outside the stabilizer group (rank goes from 11 to 12) was found by meet-in-the-middle, so d = 4 exactly. Minimum stabilizer weight is 21, consistent with purity. My output line: 37 26 declared 26 commute True rank 11 n-k 11 strings_match True zero-syndrome wt<=3: 0 wt4 logical found True min wt S 21 dec_dist 4
- d strictly greater than the live lower bound for that (n,k): met. 4 > 3 on the page fetched now.
- d at most the upper bound: met. 4 = 4, so the cell closes.
- Not implied by propagation: met as far as I could test. I fetched the live neighbouring cells (n,k+1) and (n-1,k): both show lower bound 3. Nearby live d=4 cells with n-k = 11 are [[36,25]], [[40,29]], [[50,39]], [[64,53]]; the standard rules (add a qubit, lower k) give from them only cells with larger n and smaller k, which is not this cell. I did not run a full-table closure, and no closure program is part of this package. The check shipped here (verify-it-yourself/run_checks.sh) tests the code itself (commuting generators, rank 11, no Pauli of weight 1 to 3 commuting with all of them, a weight-4 logical outside the stabilizer) and compares the result with the saved cell excerpt (lower bound below 4, and 4 at most the upper bound). It does not test propagation from other cells; for that, this report has the neighbouring-cell checks above, and the novelty report has its own check of the standard rules.
- Bank criterion items (1) to (4) belong to the main win (linear codes over GF(q)) and are not claimed; p1 is the named enumerated partial win. Whether arXiv already has such codes (the newer-claim wording of item 4) is the novelty role's question and cannot be decided from the folder.

Further points:
- p1 asks only for an explicit, exactly checked stabilizer code whose d exceeds the live lower bound for its (n,k). It does not require the cell to stay open; meeting the upper bound is allowed and closes the cell.
- p1 is stated per (n,k) cell. This cell has its own live row and its own code, and it does not follow from a live neighbour by the standard rules, so I judge a cell-level record. The code shares its method and author with the other entries of the object file, so a reader who counts methods rather than cells may count one family; this report judges the cell only.
- Whether earlier work exists is a question for the novelty report and is not decided here.
- My program is an independent implementation (own syndrome enumeration for weights 1 to 3, own meet-in-the-middle weight-4 search, own GF(2) rank), separate from the checker shipped in this package; the two agree. Weight 1 to 3 exhaustive plus a weight-4 element of the normalizer outside the stabilizer is a complete proof that d = 4.
- I refetched the live cell (above); it is unchanged (lower 3, upper 4).

Hidden-quantifier hunt: the claim says pure distance 4; the object field certified_pure_distance agrees with my result. No range, exclusion or format clause of p1 is missed. The record-we-beat URL uses form parameter q=4; the page it returns is the qubit [[37,26]] cell. The q=2 form parameter returns "currently not available", so q=4 is the correct route.

confirmed_scope: The object file's entry n=37, k=26 is a qubit stabilizer code [[37,26,4]] (11 independent commuting generators, no logical of weight 3 or less, a weight-4 logical), exactly checked here, and 4 is strictly above the live codetables.de QECC lower bound 3 for [[37,26]] (fetched 2026-10-19) and equals its upper bound; this covers only this cell under p1 and says nothing about novelty against the literature or about the other five cells.
pass: true
