# Novelty Skeptic Report — `levine-hat-two-player-value`

context: independent verifier session 2 (novelty and literature audit, fresh invocation)
target_id: levine-hat-two-player-value
review_utc: 2026-10-29T16:15:00Z

## Novelty & Literature Audit

1. **Live Status & Literature Baseline**:
   - Status Source: Clément Bouquet, Salah Chikhi, Timothé Charles, Yanghao Zhou, and Eric Wang, "An analytical framework for the Levine hats problem: new strategies, bounds and generalizations", arXiv:2508.01737v2 [math.PR], 19 Apr 2026.
   - Status: Open.
   - Published State of Knowledge:
     - The general value $V_2 = \lim_{h \to \infty} V_{2,h}$ satisfies $7/20 \le V_2 \le 81/224 \approx 0.3616071429$: the infinite $7/20$ lower bound comes from the infinite strategies of Carter and Reyes and of Tiefenbruck (OEIS A345255 / A345257) alongside the $S_5$ and $R_t$ families in arXiv:2508.01737v2, and the upper bound $81/224$ is from Buhler et al. (2021).
     - For finite stacks $h$, exact optima were previously established only for $h \le 3$ by brute force as reported in arXiv:2508.01737v2: $V_{2,1} = 1/4$, $V_{2,2} = 5/16$, and $V_{2,3} = 22/64 = 11/32$.
     - For $h=4$, Buhler et al. (2021) checked symmetric strategies only (not all asymmetric pairs).
     - Bouquet et al. (arXiv:2508.01737v2, Table 1 & Section 3) reported a numerical lower bound $V_{2,4} \ge 89/256 = 0.34765625$ using local hill climbing and called their $h=4$ to $6$ bounds likely sharp without proof (not stating a formal conjecture for $V_{2,4}$).
     - No published all-pairs search covering asymmetric 4-hat strategies existed in the literature.

2. **Repository & Trophy Case Audit**:
   - Inspected `TROPHY_CASE.md`: no prior trophy or claim exists for `levine-hat-two-player-value`.
   - Inspected open pull requests on `elder-plinius/V3R1T4S`: zero prior pull requests existed for this target at submission time.
   - Inspected `known-knowns/`: no prior package existed in the repository.

3. **Novelty of Contribution**:
   - This submission realizes Partial Win **p1** (exact $V_{2,4}$ via a re-runnable search over all pairs of 4-hat strategies, not only symmetric ones, giving the maximum success probability as an exact rational with an optimal pair).
   - The compiled Rust search engine in `how-we-built-it/canonical_search.rs` (built via `how-we-built-it/Cargo.toml`) uses canonical restricted growth string representation paired with an admissible remaining-ones branch-and-bound upper bound over the bucket-weight matrix $c_{k, j}$.
   - All $4^{16} = 4,294,967,296$ Player 1 strategies (paired with exact optimal Player 2 best response) are covered by $178,973,355$ canonical RGS partition states.
   - The search unconditionally certifies that the maximum win count is strictly 89 wins out of 256 (with no strategy attaining $\ge 90$ wins), certifying the exact rational equality:
     $$\boxed{V_{2,4} = \frac{89}{256} = 0.3476562500}$$
   - This certifies the exact value for $h=4$, confirming the lower bound that arXiv:2508.01737v2 calls likely sharp without proof.

pass: true
