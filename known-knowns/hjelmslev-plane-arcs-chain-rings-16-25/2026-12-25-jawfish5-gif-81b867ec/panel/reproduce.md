---
role: reproduce
date: 2026-12-25
package: 2026-12-25-jawfish5-gif-81b867ec
cell: m_23(S5)
claimed_value: 567
baseline_value: 565
context: subagent
pass: true
---

# Skeptic (REPRODUCE): hjelmslev-plane-arcs-chain-rings-16-25, m_23(S5) >= 567

context: subagent, a fresh independent skeptic context started separately from the session that built the package and from the other panel skeptics; it worked on a copy of the package in a fresh temporary folder and checked the object with its own checker written from the definition.
verdict_utc: 2026-12-25T16:10:00Z

Claim audited: object/S5_n23_k567_coords.txt lists 567 distinct points of the projective Hjelmslev plane PHG(2,S5), S5 = F5[X]/(X^2), in canonical right-module coordinates, with at most 23 of them on any line, so m_23(S5) >= 567, strictly above the lower bound 565 in Table 6 of Honold, Kiermaier and Landjev, arXiv:2409.02099v1.

Definition used (quoted from the target file known-unknowns/record-tables/hjelmslev-plane-arcs-chain-rings-16-25.md): "Each point is a vector of R^3 with at least one unit coordinate, taken up to right multiplication by units, and each is given in a canonical form. Every line must contain at most n of the points. Lines are the sets {x : a.x = 0} for row vectors a with a unit coordinate, taken up to left multiplication by units. The check runs over all q^2(q^2+q+1) lines." The canonical form used by the package, and checked here, is: the leftmost unit coordinate equals 1. A win needs k strictly greater than the live lower bound and not above the published upper bound.

## 1. Package check script on a clean copy

The package was copied with cp -a to a fresh temporary folder, and from that copy:

    bash verify-it-yourself/run_checks.sh

Result: exit code 0, last line PASS. The copy's file list and hashes were identical before and after the run. The output is identical, line for line, to the fenced block in verify-it-yourself/RECEIPTS.md (compared with diff). sha256sum -c SHA256SUMS reports every listed file OK. When that run was made, panel/ was still empty and every file other than SHA256SUMS itself was listed; panel files added later are not in SHA256SUMS, which this review did not change.

## 2. Independent checker written from scratch

I wrote my own Python checker (standard library only, none of the package code) and ran it on the copied object. It builds S5 from its definition with element code a + 5*b for a + b*X, a, b in 0..4 and checks, exhaustively over all elements:

- addition is an abelian group, multiplication is associative, both distributive laws hold, and 1 is a two-sided identity;
- 20 units, each with a unique two-sided inverse, equal to q^2 - q = 20; the 5 non-units form an ideal whose square is zero; the two-sided principal ideals have sizes 1, 5, 25 only, so the ideal lattice is a chain; the ring is commutative.

It then enumerates all triples, keeps those with a unit coordinate, canonicalises points by right multiplication and lines by left multiplication so that the leftmost unit coordinate is 1, and finds 775 canonical points and 775 canonical lines, equal to q^2(q^2+q+1) = 775. Every right orbit of a unimodular triple has exactly q^2 - q members and meets exactly one canonical point (likewise left orbits for lines). Every line contains exactly 30 = q(q+1) canonical points, and every point lies on 30 lines.

On the object file:

- header "# ring=S5 n=23 k=567 live_LB=565 live_UB=585";
- 567 data lines, each three integers in range, no malformed line;
- every listed triple has a unit coordinate and its leftmost unit coordinate is 1, so all are canonical;
- 567 distinct triples, and 567 distinct points after canonicalisation by right scaling;
- incidence counted over all 775 lines by a.x = 0: max_on_line = 23 <= 23; line spectrum {3: 5, 12: 4, 13: 4, 14: 2, 15: 5, 16: 1, 17: 22, 18: 36, 19: 4, 20: 21, 21: 32, 22: 111, 23: 528};
- double-counting check: the sum of the line counts equals 567 times the number of lines through a point;
- SHA-256 of the object: 81b867ec2ea5e7002a9ae843ce6104c351f593214f0ac2f40a4f33235efc15cd, whose first 8 hex digits are the folder suffix 81b867ec, and which is the hash recorded for the object in SHA256SUMS and in INDEX.csv.

So the object is a (567,23)-arc of PHG(2,S5), and 567 > 565 with 567 <= 585.

## 3. Negative controls

I read verify-it-yourself/run_checks.sh. It copies the object and both verifier sources into a temporary folder and checks each copy with cmp before the mutations and again after them. I rebuilt every mutation myself from the object and ran both package verifiers (the C verifier compiled fresh with gcc -O2 -Wall -Wextra, no warnings) on my own mutated files:

- (a) duplicate: file line 2 appended. Both exit 1: "REJECT: duplicate point at line 569: (0 1 0) already appears at line 2".
- (b) non-canonical: file line 2 (0 1 0) replaced by (0 2 0). I checked that (0 2 0) is (0 1 0) multiplied on the right by the unit 2 and that its leftmost unit coordinate is 2, not 1. Both exit 1: "REJECT: point at line 2 is not canonical: (0 2 0), leftmost unit coordinate is 2, not 1".
- (b2) non-free: file line 2 replaced by 0 0 0. Both exit 1: "REJECT: point at line 2 is not a free point: (0 0 0) has no unit coordinate".
- (c) added point (0 0 1), which is canonical and not in the arc. Both exit 1: "REJECT: max_on_line 24 exceeds n=23 (line (0 1 0) contains 24 arc points)". My own checker, run on this mutated file, also finds max_on_line = 24.
- (d) truncated to the first 565 points. Both exit 1: "REJECT: arc size k=565 is not strictly greater than the live lower bound 565". This control tests the strict-improvement requirement, not the arc property; the truncated set is still an arc, and the rejection line says exactly that.
- (e1) one coordinate of file line 3 replaced by 25. Both exit 1: "REJECT: ring element out of range at line 3: 25 is not in 0..24".
- (e2) third coordinate removed from file line 3. Both exit 1: "REJECT: malformed line 3: expected three non-negative integers".

Every rejection exits with status exactly 1 and prints the exact rejection line that the script expects and that RECEIPTS.md records. The unmutated object is accepted by both verifiers with exit 0. The controls are genuine.

## 4. Provenance text

README.md, INDEX.csv, how-we-built-it/BUILD.md, HOW_WE_FOUND_IT.md and the-record-we-beat/TABLE_SNAPSHOT.md were read. The claimed scope, object hash, header, counts, canonical form and comparison values agree with what I verified. The paper source of arXiv:2409.02099 saved with the search gives 565-585 for m_23(S5) in Table 6, matching the stated bar. Kiermaier's online table is recorded as listing 565 for this cell. BUILD.md quotes the saved solver log how-we-built-it/logs/S5_n23.log (sha256 7b2fab94...), which reads FOUND k=566, FOUND k=567, DONE best_k=567 (tried k=568), and says the command line, seed and time limit were not recorded. The quoted lines match the file. The index list how-we-built-it/logs/solver_output_indices_S5_n23_best.txt has header "567 23" and 567 distinct indices; mapped through the canonical point order stored in the search's plane file, it gives exactly the 567 triples of the object, in the same order. README.md says the status is PROMISING, single-context, unpanelled, which was accurate when written and claims nothing confirmed. No false claim was found. The search itself is heuristic and is not claimed to be reproducible; the claim rests on the object, which is checked directly.

## Verdict

The object reproduces. The check script passes on a clean copy (exit 0, PASS) with output matching RECEIPTS.md. My own checker, written from the definition, confirms the ring axioms, 775 points and 775 lines, 567 distinct canonical points, and max_on_line = 23 over all 775 lines. The object's SHA-256 matches the folder suffix and SHA256SUMS. The negative controls are genuine, and the provenance text is honest. 567 > 565, so m_23(S5) >= 567 is reproduced. Label: NUMERICAL.

pass: true
