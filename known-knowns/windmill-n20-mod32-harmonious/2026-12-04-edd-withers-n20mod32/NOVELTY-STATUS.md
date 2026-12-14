# Novelty & Literature Status (Scoped Draft PR)

- **Mathematical claim:** For every positive integer $n \equiv 20 \pmod{32}$, the two-bladed windmill graph $W(n,2) = K_n^{(2)}$ has no harmonious labelling.
- **Verification:** Reproducible in `verify.py` (`VERIFY_NOTE: PASS`), plus two independent mathematical review passes (`deepseek/deepseek-v4-pro`) and independent check up to $n = 340$.
- **Cleared primary/secondary sources:**
  - **E. Levine (1983)**, *Discrete Mathematics* 46(1), 99–101 — full 3-page PDF inspected; proves parity/sum-of-two-squares (mod-2) obstruction only, does not cover $n \equiv 20 \pmod{32}$.
  - **English literature (1980–2024):** Graham & Sloane (1980), Hsu (1982), Shee (1991), Liu & Zhang (1993), Lu (2006, 2009), Liang & Bai (2009), Byers (2022), Agrahari et al. (2024), and Gallian's *Dynamic Survey of Graph Labeling* — none excludes $n \equiv 20 \pmod{32}$ for $K_n^{(2)}$.
- **Explicit open check (why this is a Draft PR):**
  - **Bo Lian Liu (1994)**, "Sums of squares and labels of graphs", *Mathematics in Practice and Theory* 1994(2):25–29 (CNKI `SSJS199402004`). Gallian's verbatim survey summary and citing paper Ling Jie (1995) indicate Liu (1994) used parity/sum-of-two-squares only for $K_n^{(2)}$, but the 5-page Chinese PDF remains unread due to paywall. Maintainer/community verification of Liu (1994) is welcomed before un-drafting or merging.
