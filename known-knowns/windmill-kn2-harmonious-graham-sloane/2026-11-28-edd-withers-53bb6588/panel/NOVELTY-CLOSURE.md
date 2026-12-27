# NOVELTY-CLOSURE.md — Resolution of the remaining novelty criterion

context: Same continuing reviewer session as the earlier files (verdict.md,
addendum.md, primary-addendum.md, CONSOLIDATED-FINAL.md); this closes the
remaining novelty question and corrects one statement. No files overwritten.

## 1. Material gap vs ordinary impossibility, now separated

ORDINARY impossibility (not material): no reviewer can prove that no one ever
privately or informally computed the tiny n = 8 case. That is inherent to any
"not in the recorded literature" claim and does not block novelty.

MATERIAL (theorem-scope) gap — previously open, now RESOLVED by primary text:

(a) Hsu (1982) scope. My early objection feared Hsu's abstract ("K_n^(t)
strongly harmonious for all t >= 1") might cover all n and contradict the
claim. It does not. Three independent confirmations that Hsu's result is n = 4
only (the "French windmill"):
  - the publisher page text of Hsu 1982 shows the actual construction
    "d = 0, a_i = x_i, b_i = y_i - x_i, c_i = 6t + 1 - y_i", where 6 = C(4,2)
    is the per-copy edge count of K_4, i.e. the construction is for K_4^(t);
  - the Gallian survey's own annotation lists "French windmills K_4^(t) [Hs]"
    among the strongly-harmonious graphs (French windmill = K_4^(t), as
    opposed to the Dutch windmill C_3^(t));
  - Gallian's harmonious table records "H if n = 4 [559]" for windmill K_n^(m).
So Hsu establishes n = 4 (all m), not n = 8.

(b) Levine (1983) scope, exact statement (publisher preview/abstract):
"Theorem. If K_n^(2) is harmonious, then n is the sum of two squares";
"corollary: if n = 6 (mod 8) then K_n^(2) is not harmonious". n = 8 = 2^2+2^2
IS a sum of two squares and 8 = 0 (mod 8), so n = 8 is not excluded.

(c) Liu (1994) scope, exact statement (recorded identically in every Gallian
edition, p. 27 of DS6): "K_n^(2) is not harmonious if n = 2^a p_1^a1 ... p_s^as
... and there is a j for which p_j = 3 (mod 4) and a_j is odd." By Fermat's
two-square theorem this is exactly "n is not a sum of two squares", the
contrapositive of Levine. n = 8 = 2^3 has no odd prime factor, so it is not
excluded. The Liu primary full text (Shuxuede Shijian Yu Renshi / Mathematics
in Practice and Theory, 1994, pp. 25-29, ISSN 1000-0984) is not online-indexed
(ZBMath lists the journal with lapsed indexing); its theorem statement is
taken from the authoritative Gallian record, consistent across editions.

No MATERIAL theorem-scope gap remains: every known result targeting K_n^(2)
(parity/odd, n = 6, n = 6 mod 8, "not a sum of two squares") positively fails
to reach n = 8, and Hsu's positive result is n = 4 only.

## 2. Precise description, without "first"

The claim can be stated exactly as: "the computational exclusion that
K_8^(2) (two copies of K_8 sharing one vertex; 15 vertices, 56 edges) admits
no harmonious labelling is not recorded in the inspected current sources
(Graham-Sloane 1980 Thm 20; Levine 1983; Hsu 1982; Liu 1994; Gallian DS6,
6 Nov 2026; recent windmill papers found by search)." This asserts absence
from the inspected record, not temporal or logical priority ("first ever"),
and is therefore supported by what I actually inspected.

## 3. Correction of the smallest-even statement

Prior files said "n = 8 is the smallest even n >= 3 that is a sum of two
squares." That is WRONG: n = 4 is even, >= 3, and 4 = 2^2 + 0^2 is a sum of
two squares, and n = 4 is the harmonious exception. Correct: n = 8 is the
smallest even n >= 3 OTHER than the harmonious exception n = 4 that is a sum
of two squares; equivalently, the first even case after the exceptional n = 4
that no known necessary condition eliminates.

## 4. Novality gate: does it pass for that exact phrasing?

Yes. The assigned criterion (is this specific finite case already established
in the literature?) is answered with positive, specific evidence that it is
not: n = 8 is excluded by no located theorem and is recorded by Gallian as an
open case ("m = 2, harmonious iff n = 4" remains conjectural), and no recent
work settles it. The claim is therefore a computational exclusion not recorded
in the inspected current sources. This is an allowably scoped novelty claim.

The gate does NOT pass (and is not asserted) for any stronger reading: it does
not establish "first ever", does not rule out unpublished/folklore computation,
does not prove the full conjecture (it is one finite instance), and its
mathematical correctness is a separate review role.

## 5. Exact remaining actions (bounded, not open-ended search)

None required to close the novelty criterion. If it were desired:
  - obtain Levin Liu 1994 primary text from the journal's own site
    (http://sxsjrs.iss.ac.cn/) or CNKI — currently not online-indexed;
  - retrieve the full Levine 1983 and Hsu 1982 PDFs behind their paywalls for
    the complete proofs (statements are already established).
These are completeness of ciatation, not novelty-blocking.

## 6. Final verdict

Novelty criterion (finite case K_8^(2) not previously established, phrased as
"computational exclusion not recorded in inspected current sources") is
established, with the explicit condition that the claim is not characterized
as first-ever and that correctness/reproduction are separate roles.

pass: true
