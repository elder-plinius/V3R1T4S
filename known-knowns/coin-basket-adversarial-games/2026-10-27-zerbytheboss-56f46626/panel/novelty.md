# Novelty Skeptic Report — `coin-basket-adversarial-games`

context: fresh novelty-skeptic session auditing live OEIS A392305 and A391538 status
target_id: coin-basket-adversarial-games
review_utc: 2026-12-01T23:55:00Z

## Novelty & Prior Art Audit

1. **Status Source Verification**:
   - Primary target source URL: `https://oeis.org/A392305`
   - Secondary target source URL: `https://oeis.org/A391538`
   - Live fetch timestamp: 2026-10-28T00:31:14Z (both HTTP 200)
     - `data/A392305.html`: SHA256 `ca6b94758a63e1b792855461b24cbc261a930f23b039cdcc1a1b8c3eb5d781ee`
     - `data/A391538.html`: SHA256 `9d84f8723dd470e74956d48af05dbfec0a8d25470bb3eb6a919da8cedb94a7cf`
   - The official OEIS A392305 entry (Revision #13, 20 Jan 2026) lists terms only for $n = 1..16$, concluding with $a(15) = 6, a(16) = 6$. All terms beyond $n=16$ were open in the literature.
   - The official OEIS A391538 entry (Revision #18, 30 Dec 2025) lists terms only for $n = 1..14$, concluding with $a(14) = 44$. The conjectured formula $a(n) = \lfloor n(n-1)/6 \rfloor + n$ for $n > 4$ was unproved and unverified for $n \ge 15$.
   - Neither sequence entry, nor their b-files or edit history, contains the new terms reported here.

2. **Literature & Workspace Audit**:
   - `repo/TROPHY_CASE.md` contains zero prior claims for `coin-basket-adversarial-games`.
   - Open pull requests, branches, and prior runs in the workspace contain zero competing claims for this target.
   - The previous computational barrier at $n=16$ in A392305 was caused by combinatorial state explosion when using general-purpose game solvers without symmetric quotienting and decision-bracket pruning.

3. **Strict Novelty Assessment**:
   - Partial win `p2` establishes and certifies the new A392305 terms with archived two-sided strategy tables (`doi:10.5281/zenodo.24733935`):
     - $A392305(17) = 7$
     - $A392305(18) = 7$
   - Additional compiled-solver outputs (without shipped or archived strategy tables) report $A392305(19) = 8$, $A392305(20) = 8$, and $A391538(15..21) = [50, 56, 62, 69, 76, 83, 91]$.
   - This submission strictly extends the published OEIS A392305 sequence beyond $n = 16$.

pass: true
