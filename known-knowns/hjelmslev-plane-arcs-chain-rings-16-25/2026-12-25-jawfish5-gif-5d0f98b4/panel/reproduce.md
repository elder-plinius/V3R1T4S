---
role: reproduce
date: 2026-12-25
package: 2026-12-25-jawfish5-gif-5d0f98b4
cell: m_14(T4)
claimed_value: 222
baseline_value: 219
context: subagent
pass: true
---

# Skeptic (REPRODUCE): hjelmslev-plane-arcs-chain-rings-16-25, m_14(T4) >= 222

context: subagent, a fresh independent skeptic context started separately from the session that built the package and from the other panel skeptics; it worked on a copy of the package in a fresh temporary folder and checked the object with its own checker written from the definition.
verdict_utc: 2026-12-25T16:10:00Z

Claim audited: object/T4_n14_k222_coords.txt lists 222 distinct points of the projective Hjelmslev plane PHG(2,T4), T4 = F4[X; a->a^2]/(X^2), the skew ring, in canonical right-module coordinates, with at most 14 of them on any line, so m_14(T4) >= 222, strictly above the lower bound 219 in Table 5 of Honold, Kiermaier and Landjev, arXiv:2409.02099v1.

Definition used (quoted from the target file known-unknowns/record-tables/hjelmslev-plane-arcs-chain-rings-16-25.md): "Each point is a vector of R^3 with at least one unit coordinate, taken up to right multiplication by units, and each is given in a canonical form. Every line must contain at most n of the points. Lines are the sets {x : a.x = 0} for row vectors a with a unit coordinate, taken up to left multiplication by units. The check runs over all q^2(q^2+q+1) lines." The canonical form used by the package, and checked here, is: the leftmost unit coordinate equals 1. A win needs k strictly greater than the live lower bound and not above the published upper bound.

## 1. Package check script on a clean copy

The package was copied with cp -a to a fresh temporary folder, and from that copy:

    bash verify-it-yourself/run_checks.sh

Result: exit code 0, last line PASS. The copy's file list and hashes were identical before and after the run. The output is identical, line for line, to the fenced block in verify-it-yourself/RECEIPTS.md (compared with diff). sha256sum -c SHA256SUMS reports every listed file OK. When that run was made, panel/ was still empty and every file other than SHA256SUMS itself was listed; panel files added later are not in SHA256SUMS, which this review did not change.

## 2. Independent checker written from scratch

I wrote my own Python checker (standard library only, none of the package code) and ran it on the copied object. It builds T4 from its definition with F4 = {0, 1, w, w+1} coded 0, 1, 2, 3, addition by xor, and element code a + 4*b for a + b*X and checks, exhaustively over all elements:

- addition is an abelian group, multiplication is associative, both distributive laws hold, and 1 is a two-sided identity;
- 12 units, each with a unique two-sided inverse, equal to q^2 - q = 12; the 4 non-units form an ideal whose square is zero; the two-sided principal ideals have sizes 1, 4, 16 only, so the ideal lattice is a chain; the ring is not commutative.

It then enumerates all triples, keeps those with a unit coordinate, canonicalises points by right multiplication and lines by left multiplication so that the leftmost unit coordinate is 1, and finds 336 canonical points and 336 canonical lines, equal to q^2(q^2+q+1) = 336. Every right orbit of a unimodular triple has exactly q^2 - q members and meets exactly one canonical point (likewise left orbits for lines). Every line contains exactly 20 = q(q+1) canonical points, and every point lies on 20 lines.

Skew-ring checks specific to T4: my multiplication satisfies X*c = c^2*X for every c in F4, and X*w = 12 while w*X = 8 in the package encoding, so the ring is genuinely non-commutative and the twist has the stated direction. Points were canonicalised by scaling on the right and lines by scaling on the left, with incidence a.x = sum a_i x_i = 0 (coefficients on the left), as the target criterion requires. As a sensitivity check, the same 222 triples read with the commutative S4 multiplication have max_on_line = 16, and the S4 package's object read with the T4 multiplication has max_on_line = 18, so the skew multiplication is material and the acceptance is not an artifact of using the wrong product. (The predicate "leftmost unit coordinate equals 1" is the same for left and right scaling, so canonicality of the listed triples does not by itself distinguish the sides; the orbit and incidence conventions above do.)

On the object file:

- header "# ring=T4 n=14 k=222 live_LB=219 live_UB=228";
- 222 data lines, each three integers in range, no malformed line;
- every listed triple has a unit coordinate and its leftmost unit coordinate is 1, so all are canonical;
- 222 distinct triples, and 222 distinct points after canonicalisation by right scaling;
- incidence counted over all 336 lines by a.x = 0: max_on_line = 14 <= 14; line spectrum {2: 7, 8: 2, 10: 33, 12: 18, 14: 276};
- double-counting check: the sum of the line counts equals 222 times the number of lines through a point;
- SHA-256 of the object: 5d0f98b4a0ad3aeac777e00fd743f04467a48ca2ad0e37da6381ecfcac477639, whose first 8 hex digits are the folder suffix 5d0f98b4, and which is the hash recorded for the object in SHA256SUMS and in INDEX.csv.

So the object is a (222,14)-arc of PHG(2,T4), and 222 > 219 with 222 <= 228.

## 3. Negative controls

I read verify-it-yourself/run_checks.sh. It copies the object and both verifier sources into a temporary folder and checks each copy with cmp before the mutations and again after them. I rebuilt every mutation myself from the object and ran both package verifiers (the C verifier compiled fresh with gcc -O2 -Wall -Wextra, no warnings) on my own mutated files:

- (a) duplicate: file line 2 appended. Both exit 1: "REJECT: duplicate point at line 224: (0 1 1) already appears at line 2".
- (b) non-canonical: file line 2 (0 1 1) replaced by (0 2 2). I checked that (0 2 2) is (0 1 1) multiplied on the right by the unit 2 and that its leftmost unit coordinate is 2, not 1. Both exit 1: "REJECT: point at line 2 is not canonical: (0 2 2), leftmost unit coordinate is 2, not 1".
- (b2) non-free: file line 2 replaced by 0 0 0. Both exit 1: "REJECT: point at line 2 is not a free point: (0 0 0) has no unit coordinate".
- (c) added point (0 0 1), which is canonical and not in the arc. Both exit 1: "REJECT: max_on_line 15 exceeds n=14 (line (0 1 0) contains 15 arc points)". My own checker, run on this mutated file, also finds max_on_line = 15.
- (d) truncated to the first 219 points. Both exit 1: "REJECT: arc size k=219 is not strictly greater than the live lower bound 219". This control tests the strict-improvement requirement, not the arc property; the truncated set is still an arc, and the rejection line says exactly that.
- (e1) one coordinate of file line 3 replaced by 16. Both exit 1: "REJECT: ring element out of range at line 3: 16 is not in 0..15".
- (e2) third coordinate removed from file line 3. Both exit 1: "REJECT: malformed line 3: expected three non-negative integers".

Every rejection exits with status exactly 1 and prints the exact rejection line that the script expects and that RECEIPTS.md records. The unmutated object is accepted by both verifiers with exit 0. The controls are genuine.

## 4. Provenance text

README.md, INDEX.csv, how-we-built-it/BUILD.md, HOW_WE_FOUND_IT.md and the-record-we-beat/TABLE_SNAPSHOT.md were read. The claimed scope, object hash, header, counts, canonical form and comparison values agree with what I verified. The paper source of arXiv:2409.02099 saved with the search gives 219-228 for m_14(T4) in Table 5, matching the stated bar. Kiermaier's online table is recorded as listing 219 for this cell. BUILD.md says no stdout log, seed or time limit of the producing run was saved, and gives the index list how-we-built-it/logs/solver_output_indices_T4_n14.txt (sha256 44a85310...). The list has header "222 14" and 222 distinct indices; mapped through the canonical point order stored in the search's plane file (nested enumeration over the three coordinates, leftmost unit scaled to 1), it gives exactly the 222 triples of the object, in the same order. The missing log is disclosed, not hidden. README.md says the status is PROMISING, single-context, unpanelled, which was accurate when written and claims nothing confirmed. No false claim was found. The search itself is heuristic and is not claimed to be reproducible; the claim rests on the object, which is checked directly.

## Verdict

The object reproduces. The check script passes on a clean copy (exit 0, PASS) with output matching RECEIPTS.md. My own checker, written from the definition, confirms the ring axioms, 336 points and 336 lines, 222 distinct canonical points, and max_on_line = 14 over all 336 lines. The object's SHA-256 matches the folder suffix and SHA256SUMS. The negative controls are genuine, and the provenance text is honest. 222 > 219, so m_14(T4) >= 222 is reproduced. Label: NUMERICAL.

pass: true
