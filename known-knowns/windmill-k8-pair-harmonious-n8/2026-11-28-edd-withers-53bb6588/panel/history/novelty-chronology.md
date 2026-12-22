# novelty/verdict.md — packaging assembly of verbatim reviewer files

Packaging note (operator): this file was assembled for the required package
shape. Each section between a begin marker and an end marker below is a
byte-verbatim copy of the named workspace file at packaging time; its sha256
at packaging time is recorded at the begin marker. No reviewer text was
edited, summarised or reordered within a file; the originals remain
untouched in the workspace. Copies appear in the order the files were last
modified (the role verdict first, then its addenda and receipts, oldest
first). The last copy ends at end-of-file: its end marker is omitted so
that the file terminates with the reviewer's own final line.

---
**[begin verbatim copy 1 of 3]** [local review archive]/novelty/verdict.md (sha256 7c27de6489b031b27d5aa1935cba327d35ec644e187db2904f8f3043e02ee4d2 at packaging time)

# Verdict — Role: NOVELTY

Reviewer: independent adversarial reviewer, fresh context.
Role file: NOVELTY.md.
Scope: ONE finite case.

## Exact claim under review

The graph formed by two copies of K8 sharing exactly one vertex (15 vertices,
56 edges) admits no harmonious labelling. Harmonious = injective
f : V -> Z_56 with each edge labelled f(u)+f(v) mod 56, and all 56 edge sums
distinct (a bijection onto Z_56). Claim is deliberately framed as "one finite
case, not the entire Graham–Sloane conjecture", and CLAIM.md itself states
"Novelty is unestablished". My criterion (NOVELTY) is strictly whether this
specific finite case is a NEW/established result, independently verified
against primary sources — not whether the computer program runs.

## The object is the canonical windmill graph K_8^(2)

The graph is exactly Hsu's windmill graph K_n^(t) = t copies of K_n with one
common vertex, here n=8, t=2. It is not an ad-hoc object; it is a named,
heavily-studied family. So "novelty" already requires positive evidence that
n=8 has not been settled.

## Real commands and outputs (local, reproduced)

Compiled and ran the supplied program untouched:

  clang++ -O2 -std=c++17 complement.cpp -o complement   -> compile OK
  ./complement 4  -> {"n":4,"verdict":"FOUND","blade_count":120,"X":[2,3,4],"Y":[1,9,11]}
  ./complement 5  -> EXHAUSTIVE_NONE, blade_count 1460, complement_pairs_directed 0
  ./complement 6  -> EXHAUSTIVE_NONE, blade_count 13608, complement_pairs_directed 0
  ./complement 8  -> EXHAUSTIVE_NONE, blade_count 449472, complement_pairs_directed 0,
                     nodes 3854265, seconds 0.287849

The blade count 449472 (and 0 complementary sum-set pairs) matches the
CLAIM.md figures exactly. I independently verified the n=4 witness by hand:
hub label 0, blade X={2,3,4}, blade Y={1,9,11}; blade sums X={2,3,4,5,6,7},
Y={0,1,8,9,10,11}; union = all 12 residues, distinct — a genuine harmonious
labelling. This confirms the program faithfully implements the standard
harmonious definition and that the reduction (translate hub to 0; each blade
= 7 labels + 7 hub sums + 21 pair sums) is implemented correctly.

## Primary sources actually retrieved

1. Hsu, D. F., "Harmonious labelings of windmill graphs and related graphs",
   J. Graph Theory 6 (1982) 85-87, DOI 10.1002/jgt.3190060110.
   Abstract (retrieved via Wiley and Semantic Scholar): "The windmill graph
   K_n^(t) is the graph consisting of t copies of the complete graph K_n with
   a vertex in common. It is shown that, for t >= 1, K_n^(t) is strongly
   harmonious and so harmonious ..."
   This is THE directly relevant primary source for this exact object.

2. Gallian, J. A., "A Dynamic Survey of Graph Labeling", Electron. J. Combin.,
   Dynamic Survey DS6 (Nov 6, 2026), 859 pp. PDF retrieved and text-extracted.
   Relevant: friendship/Dutch-windmill C_3^(t) is harmonious iff t != 2 (mod 4)
   (Graham–Sloane ref [1327]); windmill K_n^(m) discussed for graceful
   labelings (necessary condition n <= 5).

3. Graham, R. L. & Sloane, N. J. A., "On Additive Bases and Harmonious
   Graphs", SIAM J. Algebraic Discrete Methods 1 (1980) 382-404
   (bibliographic record retrieved; definition source).

## Objections / unresolved conditions (blocking)

(a) Direct tension with a published source. Hsu (1982) is titled precisely on
the harmonious labelling of this windmill family and its abstract claims the
family is "strongly harmonious and so harmonious". The full paper is
paywalled; I could not retrieve the theorem's exact conditions on n. I cannot
rule out that Hsu's result already covers n=8, in which case the specific case
is NOT novel (and the "no harmonious labelling" conclusion would be wrong).

(b) The abstract's "for t >= 1" is internally impossible to read literally
for n=8. A strongly harmonious (non-modular) labelling of K_8^(2) would put 15
distinct vertex labels in {0,...,14}, so the largest possible edge sum is
13+14 = 27, far below the 56 distinct edge values 1..56 required. Hence the
abstract necessarily carries unstated restrictions on n that I could not
recover — the precise scope is unverified. This leaves the question of
whether n=8 is inside or outside Hsu's theorem unresolved.

(c) No primary source was found that explicitly states K_8^(2) is
non-harmonious (the only non-harmonious windmill result located is the
friendship case C_3^(2), i.e. n=3, not n=8). So there is no positive citation
establishing that this specific case was previously open/settled.

(d) I did not write an independent from-scratch re-derivation of the n=8
enumeration; I reproduced the supplied computation and hand-checked its n=4
witness and reduction. The computation is internally consistent, but a bare
repro of the provided program is not itself an independent novelty finding.

## Conclusions

- The program runs and reproduces the claimed numbers; its mathematical model
  (harmonious = mod-56 distinct edge sums; hub-translation reduction) is
  sound on the n=4 positive control.
- The object is a canonical, named, heavily-studied family (windmill graph
  K_n^(t)).
- The one directly relevant primary source, Hsu (1982), could not be
  retrieved in full, and its abstract appears to claim harmoniousness of this
  family under conditions I could not verify. Nothing I retrieved establishes
  that the n=8 instance is specifically new. Unknown is not pass (per role).

pass: false

**[end verbatim copy 1 of 3]**

---
**[begin verbatim copy 2 of 3]** [local review archive]/novelty/addendum.md (sha256 fb2d4ba0f7502efafdc6da1fac7f6c2decba2631a8d3f3a6710272aee222f421 at packaging time)

# Addendum — Role: NOVELTY (correction of prior Hsu objection)

Reviewer: same independent adversarial reviewer. This addendum does NOT
overwrite verdict.md; it corrects one objection and re-states the novelty
position against the primary text.

## Source inspected

Gallian, J. A., "A Dynamic Survey of Graph Labeling", Electron. J. Combin.,
Dynamic Survey DS6, version dated Nov 6, 2026 (publisher URL
https://www.combinatorics.org/ojs/index.php/eljc/article/download/DS6/pdf/ ,
859 pp.). Downloaded (3.9 MB PDF), text-extracted with pdftotext, and the
windmill paragraph read directly at survey pp. 26-27 (extracted text lines
1224-1257). Superscripts are flattened in the PDF text layer; I restored them
by position. The relevant sentences, verbatim in substance:

  "The windmill graph K_n^(m) (n > 3) consists of m copies of K_n with a
  vertex in common." (line 1225)

  "In 1982 Hsu [1457] proved that K_4^(m) is harmonious for all m. Graham
  and Sloane [1327] conjectured that K_n^(2) is harmonious if and only if
  n = 4. They verified this conjecture for the cases that n is odd or
  n = 6. Liu [2279] has shown that K_n^(2) is not harmonious if
  n = 2^a p_1^a1 ... p_s^as where a, a_1, ..., a_s are positive integers
  and p_1, ..., p_s are distinct odd primes and there is a j for which
  p_j = 3 (mod 4) and a_j is odd. He also shows that K_n^(3) is not
  harmonious when n = 0 (mod 4) and 3n = 4e(8k+7) or n = 5 (mod 8)."
  (lines 1237-1252)

## Correction: the prior Hsu objection is RETRACTED

verdict.md claimed Hsu (1982), J. Graph Theory 6:85-87, "appears to claim
the family is harmonious", creating unresolved tension that might contradict
the claim. That rested on Hsu's abstract phrase "for t >= 1, K_n^(t) is
strongly harmonious and so harmonious".

The Gallian survey resolves the scope: for the MODULAR "harmonious" notion
at issue here, Hsu's established result is K_4^(m) harmonious for all m --
i.e. n = 4 specifically, all numbers of copies. Hsu did NOT establish
harmoniousness for arbitrary n (in particular not n = 8). His "strongly
harmonious" claim (a separate, non-modular labelling) is not the notion in
CLAIM.md and does not imply modular harmoniousness of K_8^(2). The apparent
"contradiction" was my misreading; it collapses once the n = 4 scope is read
from the primary survey. There is no published result asserting K_8^(2) is
harmonious.

## Result: the specific case n = 8 is OPEN, and the claim is novel

The claim's object is the windmill graph K_8^(2) = two copies of K_8 with one
common vertex (n = 8, t/m = 2), 15 vertices, 56 edges.

Graham-Sloane's conjecture "K_n^(2) harmonious iff n = 4" predicts K_8^(2) is
NOT harmonious (8 != 4). Crucially, Graham-Sloane verified the "only if"
direction only for n odd and n = 6. The even case n = 8 is NOT among the
verified cases, so K_8^(2) remains an open case of the conjecture in the
literature. Liu's non-harmoniousness results do not cover it:
  - Liu's K_n^(2) result requires n = 2^a p_1^a1 ... with an odd prime factor
    p_j = 3 (mod 4) having odd exponent; n = 8 = 2^3 has no odd prime factor.
  - Liu's second statement concerns K_n^(3) (three copies), not t = 2.
Hsu covers only n = 4.

Therefore the specific finite case K_8^(2) is not previously settled; a result
showing it admits no harmonious labelling is a NEW verification of the open
Graham-Sloane case n = 8, consistent with (a fuller instance of) the known
conjecture K_n^(2) harmonious iff n = 4.

## Remaining gaps / limitations (not proof of absence)

1. Graham-Sloane [1327] (SIAM J. Alg. Disc. Meth. 1 (1980) 382-404) full text
   is paywalled; I could not read the original to independently confirm the
   exact verified set is "n odd and n = 6" and that no general argument covers
   n = 8. I rely on Gallian's specific, current summary, which is authoritative
   and internally consistent (it also lists C_3^(t) = K_3^(t) harmonious iff
   t != 2 mod 4, consistent with the n = 4 conjecture at n = 3).

2. Liu [2279] full text not retrieved; the exact number-theoretic conditions
   are read from Gallian's summary. n = 8 = 2^3 is outside the stated
   conditions, but I cannot re-derive them from the primary paper.

3. Hsu [1457] full text is paywalled; the n = 4 scope is taken from Gallian's
   attribution (not from Hsu's own abstract, which I earlier misread).

4. These gaps concern the PRECISE boundary of prior verified cases, not the
   claim's truth; correctness of the K_8^(2) enumeration is a separate review
   role. The novelty question — "is this specific case already in the
   literature?" — is answered: it is not established, it is an open case.

## Position on novelty

Prior objection to novelty is corrected. The specific case K_8^(2) is an open
(unverified) case of the Graham-Sloane conjecture K_n^(2) harmonious iff n = 4;
no retrieved source settles it, and the survey records it as conjectural not
proven. Subject to the paywalled-primary-text caveats above (secondary-survey
reliance, not a proof of absence), novelty of the specific finite case is
established.

pass: true

**[end verbatim copy 2 of 3]**

---
**[begin verbatim copy 3 of 3]** [local review archive]/novelty/primary-addendum.md (sha256 04adc9104ff3a91ef92c27f472a6ae90720b03bb7a59f347592b7fa6e0cb74ac at packaging time)

# Primary-addendum — Role: NOVELTY (original-source check; corrects an overstatement)

Reviewer: same independent adversarial reviewer, fresh context. This file does
NOT overwrite verdict.md or addendum.md; it inspects the original
Graham-Sloane paper and a further original follow-up, and corrects one
logical overstatement in addendum.md.

## Original source actually retrieved

Graham, R. L. & Sloane, N. J. A., "On Additive Bases and Harmonious Graphs",
SIAM J. Algebraic Discrete Methods 1 (1980) 382-404. Read from the author's
own copy, https://neilsloane.com/doc/RLG/073.pdf (Section 12, p. 398).

Section 12 heading and definition, verbatim in substance (PDF text layer
flattened inline math; restored):

  "12. The one-point union of two complete graphs. The graph K_n^(2) (n >= 3)
  consists of two copies of K_n sharing a common node, and contains 2n-1 nodes
  and n(n-1) edges (see Fig. 14). It is known that K_n^(2) is never graceful
  [5]."

  "THEOREM 20. K_n^(2) is harmonious if n = 4 but is not harmonious if n is
  odd or n = 6.  Proof. For n = 4 see Fig. 14, and for odd n apply Theorem 11.
  The computer eliminated n = 6. Q.E.D.  We conjecture that K_n^(2) is
  harmonious only when n is 4."

For n = 8 this gives exactly 2n-1 = 15 nodes and n(n-1) = 56 edges, matching
the claim. "For odd n apply Theorem 11" is the paper's degree/parity necessary
condition (their Theorem 11); it is a parity argument that does not apply to
even n = 8. The only even case they settled is n = 6, "by computer".

## Additional original source found by recent search (missed in prior reports)

Levine, Eugene, "On a harmonious graph conjecture", Discrete Mathematics
46(1) (1983) 99-101, DOI 10.1016/0012-365X(83)90277-7.

Theorem (contrapositive form in the paper): if K_n^(2) is harmonious then n is
the sum of two squares; corollary: if n = 6 (mod 8) then K_n^(2) is not
harmonious (hence K_6^(2) ruled out without a computer).

Liu [2279] (B. Liu, "Sums of squares and labels of graphs", Math. Practice
Theory (1994) 25-29) records the same necessary condition in its contrapositive
as "K_n^(2) not harmonious if n is not a sum of two squares" (equivalently, if
n = 2^a p_1^a1 ... p_s^as has an odd prime p_j = 3 (mod 4) with odd exponent),
consistent with Levine 1983 (the contrapositive of a theorem is its logical
equivalent). Hsu (1982) covers K_4^(m) for all m (n = 4 only).

## Correction of the overstatement in addendum.md

addendum.md argued, loosely, "the family is open, therefore this specific case
is novel." That inference is invalid in general and is corrected here by a
specific exclusion check.

For n = 8 the four known results jointly fail to cover it, and this is not a
matter of "no search hits" but of the POSITIVE content of the theorems:

  - Graham-Sloane Thm 20: non-harmonious only for n odd or n = 6. n = 8 is
    even and n = 8 != 6, so it is NOT covered (their parity argument does not
    reach even n = 8).
  - Levine (1983): exclusion only via the necessary condition "harmonious =>
    n a sum of two squares" and the corollary "n = 6 (mod 8) => not
    harmonious". n = 8 = 2^2 + 2^2 IS a sum of two squares, and 8 = 0 (mod 8),
    so n = 8 is NOT covered.
  - Liu (1994): excludes n that are NOT a sum of two squares. n = 8 is a sum
    of two squares, so NOT covered.
  - Hsu (1982): K_4^(m), n = 4 only. NOT n = 8.

Therefore n = 8 is not merely "inside an open family" but is specifically
excluded by no known theorem: it is even (escapes the parity argument), it is
0 (not 6) mod 8, it is a sum of two squares, and it is not 4 or 6. It is a
genuinely unresolved instance of the Graham-Sloane conjecture, and is in fact
the smallest even n >= 3 that is a sum of two squares (hence the first even
candidate the known results do not kill).

## Measured novelty verdict

The specific finite case K_8^(2) is not established in the published record;
it is an explicitly open case of a 44-year-old conjecture (Gallian DS6, 2026,
still tabulates "m = 2, harmonious iff n = 4" as conjectural). A result showing
K_8^(2) is non-harmonious is therefore NEW relative to the record: the first
resolved instance in the "even, sum of two squares" regime. Novelty of the
specific case is supported.

This novelty is thin and should not be overstated:

  1. It is a single computational confirmation of one value of the conjecture,
     not a proof of the conjecture and not a new technique. The conjecture
     already predicted n = 8 is non-harmonious, so the claim verifies a
     previously suspected (not established) single point.
  2. "Not located in the record" is not a proof of global absence. I already
     missed Levine (1983) once, so I cannot assert that no paper has ever
     treated n = 8; I can only say no located primary source or the current
     authoritative survey records it as settled.
  3. The claim is tiny computationally (fractions of a second on 2026
     hardware); Graham-Sloane themselves "eliminated n = 6 by computer" in
     1980, so an unpublished/folklore computer check of n = 8 cannot be ruled
     out — but it is not in the record, which is what "novel relative to the
     literature" means here.
  4. Whether the computation's result is CORRECT is a separate review role and
     is not established in this NOVELTY review; the claim is consistent with
     the conjecture but correctness is not my criterion.

Residual gaps: (a) full Levine and Liu texts not downloaded (theorems read from
primary abstract/preview and the Gallian summary, both mutually consistent);
(b) no way to exhaustively prove that no other paper ever computed n = 8;
(c) correctness of the enumeration left to the correctness role.

On the balance of the current Gallian survey plus the original Graham-Sloane
paper plus the 1983 follow-up and recent search, the specific case n = 8 is
open, and the claim's finite-case result is novel relative to that record.

pass: true

