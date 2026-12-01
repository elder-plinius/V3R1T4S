# RULES_AND_SOURCES — CRIM: definitions and conjectures, verbatim from the paper

Primary source: arXiv:2606.16828v1, "CRIM: A Natural Game on Integer Partitions",
Ina Bašić, Eric Gottlieb, Matjaž Krnc (math.CO, submitted 15 Jun 2026).
Provenance: abs page https://arxiv.org/abs/2606.16828 fetched 2026-11-30T20:25Z, HTTP 200,
sha256 5248d3a1… (see the-record-we-beat/abs_snapshot.md); HTML full text
https://arxiv.org/html/2606.16828v1 fetched 2026-11-30T20:25Z, HTTP 200, sha256 e3098d23…
(data/paper_2606.16828v1.html in the run folder; quotes below are copied from its text dump,
where inline math appears duplicated as unicode + LaTeX — duplicates elided here with […] where
the LaTeX form is kept).

## The game (paper §2, "CRIM is played on partitions")

> "If λ = [λ₁, ⋯, λ_r] then a row move consists of removing the i-th part of λ for some i,
> 1 ≤ i ≤ r, yielding the partition [λ₁, …, λ_{i−1}, λ_{i+1}, …, λ_r]. A column move consists of
> taking the conjugate of the partition that results from making a row move on λ′."

> "We can think of CRIM as being played on Young diagrams, where a row (resp. column) move
> consists of removing a row (resp. column) of the Young diagram"

(Note: a column move decrements **every** part ≥ j and drops zeros — it removes the j-th column
of the Young diagram; it is NOT the game of Chomp. The conj→row→conj identity is the paper's own
definition.)

## Normal play and Grundy (paper §2.3)

> "In normal play, a player who reaches a terminal position loses."

> "For normal-play impartial games, Sprague… and Grundy… independently found a way to generalize
> winning and losing positions…" — 𝒢_G(λ) denotes the Sprague-Grundy value, mex the minimum
> excluded value of a finite set of nonnegative integers.

Terminal: the empty partition [] has no moves, so G([]) = 0 and [] ∈ P.

> "The only partition of 0 is the empty sum, denoted by [ ]."

## Rank and conjugate (paper §2)

> "…rank of λ is |r − λ₁|."

> "The conjugate λ′ of λ is a partition λ′ = [λ′₁, …, λ′_{λ₁}] where λ′_k is the largest integer
> such that λ_{λ′_k} ≥ k."

## Meld (paper §2, operation ⋄)

> "Let μ = [μ₁, …, μ_k] and λ = [λ₁, …, λ_m] be partitions. Define the meld of μ and λ to be the
> partition μ⋄λ = [μ₁+λ₁, …, μ₁+λ_m, μ₁, μ₂, …, μ_k]."

(i.e. μ has k parts and λ has m parts: the meld adds μ₁ to EVERY part of λ, then appends all k
parts of μ. The index roles are load-bearing — with m and k swapped the operation would be a
different, wrong meld.)

> "Observe that ⋄ is associative and that []⋄λ = λ⋄[] = λ for every partition λ."

## Thick hooks (paper §2.2)

> "…denoted Γ_{r,c}^{a,b}, is a partition of the form [c^a, b^{r−a}], where r > a ≥ 2 and
> c > b ≥ 2."

(A plain hook Γ_{r,c} = [c, 1^{r−1}] = [c^1, 1^{r−1}].)

## Stack (paper §5.1)

> "…stack as λ⊲μ = [λ₁, …, λ_d, λ_{d+1}+μ₁, …, λ_{d+k}+μ_k, λ_{d+k+1}, …, λ_r]."

> "Furthermore, the stack operation is associative and can be extended to multiple partitions.
> Thus, the stack of several partitions is defined for at most one ordering of the partitions."

(Definedness: with d the Durfee length of λ, λ⊲μ requires λ_{d+i} = d for 1 ≤ i ≤ k and
λ_d ≥ d + μ₁; for a hook Γ_{r,c} = [c, 1^{r−1}] with c ≥ 2 this reduces to
Γ⊲μ = [c, 1+μ₁, …, 1+μ_k, 1^{r−1−k}] with k ≤ r−1 and μ₁ ≤ c−1.)

## OAE / EAO / PSC (paper §3.4 / §5.1)

> "We say that λ is an OAE-partition if λ_i and λ′_i are even whenever i is odd. Similarly λ is
> an EAO-partition if λ_i and λ′_i are odd whenever i is even"

> "…parity self-conjugate if λ_k ≡ λ′_k mod 2 for every k…"

(missing entries of λ or λ′ count as 0; the PSC condition runs to k = max(r, λ₁).)

## The four conjectures (paper §1, §5.1 — verbatim)

> "Conjecture 1. Every 𝒫-position is of even rank."

> "Conjecture 7. A meld of losing thick hooks is losing."

> "Conjecture 8. Let λ and Γ_{r,c} be losing and suppose λ* = Γ_{r,c}⊲λ is defined. Then
> λ* ∈ 𝒫."

> "Conjecture 9. A parity self-conjugate partition is in 𝒩 if and only if it is the stack of odd
> self-conjugate hooks and [1]."

> "We verified Conjecture 9 for partitions of n ≤ 50." (paper's own computation limit)

## Printed values used as calibration anchors (paper, with Conjectures 2–5 and §3–4)

> "Conjecture 2. … 𝒢(R^k_{r,r}) = {0 if r even or k < r−1; 1 if r ∈ {3,5}, r odd, and k = r−1;
> 2 otherwise.}"

> "Conjecture 3. For r ≥ 7 … 𝒢(R^k_{r,r−1}) = {3 if k = r−2 and r odd; 1 otherwise.} Also,
> 𝒢(R¹_{3,2}) = 𝒢(R³_{5,4}) = 3 and 𝒢(R²_{4,3}) = 2"

> "Conjecture 4. SG(S_n) = 0 if n is even. Also, SG(S_n) = 1 if n = 1, 3, 5 and 𝒮_n = 2 if n is
> odd and 7 or larger."

> "Conjecture 5. SG(PS_n) = 2 if n = 1, 3 and SG(PS_n) = 1 if n ≥ 6 is even and SG(PS₅) = 5 and
> SG(PS_n) = 3 otherwise."

(Anchors used: G([2,2,1]) = G(R¹_{3,2}) = 3; G([4,4,3,2,1]) = G(R³_{5,4}) = 3;
G([3,3,2,1]) = G(R²_{4,3}) = 2; G([5,5,4,3,2,1]) = G(R⁴_{6,5}) = 5; G(PS₆) = 1; G(PS₇) = 3.
Note these are conjectured formulas in the paper, used per the bank criterion as printed-value
anchors.)

## Proposition 10 and Theorem 11 (paper §4 — verbatim)

> "Proposition 10. A partition λ = [λ₁, λ₂] ∈ 𝒫 if and only if λ₁ is even and λ₂ > 0."

> "Theorem 11. Let λ = [λ₁, λ₂, λ₃] be a partition on three parts. Then λ ∈ 𝒫 if and only if λ₁
> and λ₂ are odd and either λ is a hook or λ₃ > 1."

(Implementation note: as literally stated, Theorem 11 fails at [1,1,1] = Γ_{3,1}, which has
G = 1 ∈ 𝒩 per Proposition 7; the intended statement needs λ₁ ≥ 3. Both solvers check the
theorem with the λ₁ ≥ 3 guard, and for a 3-part partition "λ is a hook" reads λ₂ = 1
(shape [c, 1, 1]); this reading reproduces Proposition 10 and all printed Grundy values, while
the alternative reading λ₃ = 1 fails them.)

## Prior art this claim builds on (details in target_record.md)

- Bank target `crim-partition-game-even-rank-conjectures` (status_checked 2026-11-06; stale).
- Draft PR #1095 (branch `bank/node-kayles-and-crim-corrections-2026-11-15`): Conjecture 1 proved
  on paper by Zeng (2026-08-29) and Schreib (2026-09-05); Mehat Lean formalization for width ≤ 6;
  Question 1 settled in Lean 4 by the-omega-institute/trureturing (commit f88c5c7); negative run
  of 2026-11-16 verified n ≤ 65 with two C++20 solvers (14,320,697 partitions, 4,035,765
  P-positions incl. [], 15,586 PSC excl. [], 136 PSC in 𝒩, 7,709 melds, 2,074,930 stacks).
- This package's claimed p1 is the one PR #1095 proposes (verbatim in CLAIM.md).
