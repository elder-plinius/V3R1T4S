# Exclusion of harmonious labellings for two-blade windmills W(n, 2) with n ≡ 20 (mod 32)

**Status:** Working note — **priority not claimed**.  
**Author:** Edd Withers, with AI assistance from Theon (VeritasX, a maths-focused fork of [V3R1T4S](https://github.com/elder-plinius/V3R1T4S)).  
**Date:** 29 November 2026.

> **Scope and honest limits:** The mathematical proof below was checked in two separate AI review passes (`deepseek/deepseek-v4-pro`). AI review is not human peer review. Eugene Levine (1983) has been read in full and cleared (mod-2 parity only); full-text inspection of Bo Lian Liu (1994) remains pending, so this note does **not** claim priority or novelty over Liu (1994).

---

## 1. Statement

Let $W(n, 2)$ (often denoted $K_n^{(2)}$) be the two-blade windmill graph formed by two copies of the complete graph $K_n$ sharing a single hub vertex, with $2n - 1$ vertices and $q = n(n - 1)$ edges. A labelling $f : V \to \mathbb{Z}_q$ is **harmonious** if $f$ is injective and the induced edge sums $f(u) + f(v) \pmod q$ are all distinct (hence cover $\mathbb{Z}_q$ bijectively).

**Proposition.** *For every integer $n \ge 3$ with $n \equiv 20 \pmod{32}$, $W(n, 2)$ admits no harmonious labelling.*

*(Known context: Graham and Sloane (1980) proved $W(n,2)$ is harmonious for $n=4$ and not harmonious for odd $n$ or $n=6$, and conjectured $n=4$ is the only harmonious case. Levine (1983) proved that if $W(n,2)$ is harmonious then $n$ is a sum of two squares. The class $n \equiv 20 \pmod{32}$ includes sums of two squares such as $n = 20 = 2^2 + 4^2$, $52 = 4^2 + 6^2$, $116 = 4^2 + 10^2$, $148 = 2^2 + 12^2$, and $180 = 6^2 + 12^2$.)*

---

## 2. Proof

Suppose $n \equiv 20 \pmod{32}$ and $f : V \to \mathbb{Z}_q$ is a harmonious labelling of $W(n, 2)$, where $q = n(n - 1)$. Since $n \equiv 4 \pmod 8$ and $n - 1$ is odd, we have $4 \mid q$ and $8 \nmid q$. In particular, the additive characters $\chi_4(r) = i^r$ and $\chi_2(r) = (-1)^r$ are well-defined on $\mathbb{Z}_q$.

For each blade $B \in \{X, Y\}$ (including the shared hub vertex), let $N_r$ be the number of vertices $v \in B$ with $f(v) \equiv r \pmod 4$, for $r \in \{0, 1, 2, 3\}$. Define:
$$x = N_0 - N_2, \qquad y = N_1 - N_3, \qquad Z = x + iy = \sum_{v \in B} i^{f(v)}, \qquad T = N_0 + N_2 - N_1 - N_3 = \sum_{v \in B} (-1)^{f(v)}.$$

1. **Blade character sums.** Over unordered pairs $\{u, v\} \subset B$ ($u \ne v$):
   $$\sum_{\{u, v\} \subset B} i^{f(u) + f(v)} = \frac{1}{2}\left(\left(\sum_{v \in B} i^{f(v)}\right)^2 - \sum_{v \in B} i^{2f(v)}\right) = \frac{Z^2 - T}{2},$$
   $$\sum_{\{u, v\} \subset B} (-1)^{f(u) + f(v)} = \frac{1}{2}\left(\left(\sum_{v \in B} (-1)^{f(v)}\right)^2 - \sum_{v \in B} 1\right) = \frac{T^2 - n}{2}.$$

2. **Full-graph coupling.** Although $X$ and $Y$ share the hub, their edge sets partition $E(W(n, 2))$. Because the $q$ edge sums cover $\mathbb{Z}_q$ bijectively and $4 \mid q$, both $\sum_{e \in E} i^{f(e)} = 0$ and $\sum_{e \in E} (-1)^{f(e)} = 0$. Summing over $B \in \{X, Y\}$ yields:
   $$(C1) \quad Z_X^2 + Z_Y^2 = T_X + T_Y,$$
   $$(C2) \quad T_X^2 + T_Y^2 = 2n.$$

3. **Parity from (C2) and integrality.** Since $n$ is even, $T_X$ and $T_Y$ have the same parity; by $(C2)$, $T_X^2 + T_Y^2 \equiv 0 \pmod 4$, so both are even. Write $T_X = 2u$ and $T_Y = 2v$. Then:
   $$u^2 + v^2 = \frac{n}{2} \equiv 10 \pmod{16}.$$
   Since squares modulo $16$ lie in $\{0, 1, 4, 9\}$, the only way two squares sum to $10 \pmod{16}$ is $1 + 9 \equiv 10 \pmod{16}$, so **both $u$ and $v$ are odd**.

   For each blade, $N_0 + N_2 = (n + T)/2$ and $N_1 + N_3 = (n - T)/2$. Since $N_0 = \frac{1}{2}((n + T)/2 + x)$ and $N_1 = \frac{1}{2}((n - T)/2 + y)$ are integers, we have:
   $$x \equiv \frac{n}{2} + u \pmod 2, \qquad y \equiv \frac{n}{2} - u \pmod 2$$
   on blade $X$, and identically with $v$ on blade $Y$. Because $n \equiv 20 \pmod{32}$, $n/2$ is even while $u$ and $v$ are odd, so **all four coordinates $x_X, y_X, x_Y, y_Y$ are odd**.

4. **Refinement modulo 8.** Taking the real part of $(C1)$ gives:
   $$(x_X^2 - y_X^2) + (x_Y^2 - y_Y^2) = 2(u + v).$$
   Every odd square is $\equiv 1 \pmod 8$, so the left-hand side is $\equiv 0 \pmod 8$, forcing $u + v \equiv 0 \pmod 4$. If $u + v \equiv 0 \pmod 8$, then $v \equiv -u \pmod 8$, whence $u^2 + v^2 \equiv 2u^2 \equiv 2 \pmod{16}$ (as $u$ is odd), contradicting $u^2 + v^2 \equiv 10 \pmod{16}$. Thus $u + v \equiv 4 \pmod 8$, so:
   $$(x_X^2 - y_X^2) + (x_Y^2 - y_Y^2) = 2(u + v) \equiv 8 \pmod{16}.$$

5. **Contradiction from the imaginary part.** Taking the imaginary part of $(C1)$ gives $x_X y_X + x_Y y_Y = 0$.

   **Lemma.** *If $a, b, c, d$ are odd integers with $ab + cd = 0$, then $(a^2 - b^2) + (c^2 - d^2) \equiv 0 \pmod{16}$.*

   *Proof of Lemma.* For any odd $a, b$, checking the four odd residue classes modulo $8$ shows:
   - $a^2 - b^2 \equiv 0 \pmod{16}$ if and only if $ab \equiv 1 \text{ or } 7 \pmod 8$;
   - $a^2 - b^2 \equiv 8 \pmod{16}$ if and only if $ab \equiv 3 \text{ or } 5 \pmod 8$.

   Negating modulo $8$ preserves both subsets $\{1, 7\}$ and $\{3, 5\}$. Since $cd = -ab$, $cd$ lies in the same subset as $ab$, so $a^2 - b^2$ and $c^2 - d^2$ are either both $\equiv 0 \pmod{16}$ or both $\equiv 8 \pmod{16}$. Their sum is therefore $\equiv 0 \pmod{16}$. $\square$

   Applying the Lemma to $(a, b, c, d) = (x_X, y_X, x_Y, y_Y)$ gives $(x_X^2 - y_X^2) + (x_Y^2 - y_Y^2) \equiv 0 \pmod{16}$, contradicting step 4 ($\equiv 8 \pmod{16}$). Hence no harmonious labelling exists. $\blacksquare$

---

## 3. Executable verification

Run `python3 verify.py` (Python 3 stdlib only, <1 s) to check:
1. Known positive calibration at $n = 4$: hub $0$ with blades $X = \{0, 2, 3, 4\}$ and $Y = \{0, 1, 9, 11\} \pmod{12}$ covers all $12$ edge sums and satisfies $(C1)$ and $(C2)$.
2. Exhaustive verification of the Lemma over all $8^4 = 4096$ odd residue combinations modulo $16$ (which covers all lifts modulo $8$, with zero counterexamples).
3. Exhaustive verification of step 4 ($u^2 + v^2 \equiv 10 \pmod{16} \implies u + v \not\equiv 0 \pmod 8$).
4. Exact coupled-system infeasibility for $n \in \{20, 52, 84\}$ and non-emptiness for $n \in \{4, 36, 68\}$.

---

## 4. Known literature and unresolved novelty gap

- R. L. Graham and N. J. A. Sloane, "On additive bases and harmonious graphs", *SIAM J. Algebraic Discrete Methods* 1(4), 1980, 382–404.
- E. Levine, "On a harmonious graph conjecture", *Discrete Mathematics* 46(1), 1983, 99–101, DOI `10.1016/0012-365X(83)90277-7`. (Full 3-page PDF inspected 29 Nov 2026: parity/mod-2 only, no mod-4 or `n ≡ 20 (mod 32)` exclusion.)
- B. Liu (Bo Lian Liu), "Sums of squares and labels of graphs", *Mathematics in Practice and Theory*, 1994, No. 2, 25–29. (Catalogued in Gallian's Dynamic Survey of Graph Labeling; full Chinese paper unread.)
