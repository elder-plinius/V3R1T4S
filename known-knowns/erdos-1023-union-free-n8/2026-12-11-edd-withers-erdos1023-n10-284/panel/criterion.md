context: independent-skeptic-2-gemini-4-carbon-2026-12-11

# Skeptic 2 Verdict — Mathematical Definition, Edge-Case & Win-Criterion Audit

Claim: `erdos-1023-union-free-n8-p1-n10-284` (`a(10) >= 284` for OEIS A347025 / Erdős #1023, partial win `p1`)

## 1. Definition & Edge-Case Audit (OEIS A347025 vs Erdős #1023)
- **Exact OEIS A347025 definition:** Maximum size of a family $\mathcal{F}$ of nonempty subsets of $\{1,\dots,n\}$ such that no member is a union of other members (`a(0..7) = 0, 1, 2, 4, 7, 13, 24, 44`). Both A347025 (including Branicky's reference OEIS program over bitmasks `1..2^n-1`) and target `erdos-1023-union-free-n8` explicitly exclude $\emptyset$ (which equals the empty union $\bigcup \emptyset$). Every member of `object/union_free_n10_284.txt` has cardinality in $\{3,4,5\}$, so $\emptyset \notin \mathcal{F}$ holds unconditionally.
- **Equivalence of union quantifiers:** Let $\mathcal{F}$ be a duplicate-free family of nonempty subsets of $\{1,\dots,n\}$ and fix $S \in \mathcal{F}$.
  - If $S = \bigcup_{T \in \mathcal{G}} T$ for some $\mathcal{G} \subseteq \mathcal{F} \setminus \{S\}$, then $|\mathcal{G}| \neq 0$ (since $S \neq \emptyset = \bigcup \emptyset$) and $|\mathcal{G}| \neq 1$ (since $T \in \mathcal{F} \setminus \{S\} \implies T \neq S$ by distinctness). Hence any covering subcollection $\mathcal{G}$ necessarily satisfies $|\mathcal{G}| \ge 2$ and $T \subsetneq S$ for every $T \in \mathcal{G}$.
  - Therefore $\mathcal{G} \subseteq \mathcal{P}_{\mathcal{F}}(S) := \{T \in \mathcal{F} : T \subsetneq S\}$, and by monotonicity $S = \bigcup_{T \in \mathcal{G}} T \subseteq \bigcup_{T \in \mathcal{P}_{\mathcal{F}}(S)} T \subseteq S$, forcing $\bigcup_{T \in \mathcal{P}_{\mathcal{F}}(S)} T = S$. Conversely, if $\bigcup_{T \in \mathcal{P}_{\mathcal{F}}(S)} T = S$, setting $\mathcal{G} = \mathcal{P}_{\mathcal{F}}(S) \subseteq \mathcal{F} \setminus \{S\}$ yields a valid cover of size $\ge 2$.
  - Consequently, forbidding $S$ from equalling the union of (i) $\ge 2$ other members, (ii) $\ge 1$ other members, (iii) an arbitrary subcollection of $\mathcal{F} \setminus \{S\}$, or (iv) all proper subsets of $S$ in $\mathcal{F}$ (equivalently, requiring every $S \in \mathcal{F}$ to contain at least one private element $e \in S$ absent from all $T \in \mathcal{F}$ with $T \subsetneq S$) are **mathematically identical (iff)** — neither strictly stronger nor weaker.
  - Unlike Erdős #447 (pairwise unions $A \cup B = C$ only), this enforces union-freeness across unions of arbitrary arity $k \ge 2$. Zero definition mismatch.

## 2. Win-Criterion Audit (`erdos-1023-union-free-n8`)
- **Full win vs partial win `p1`:** Full win requires $\ge 80$ subsets of `{1..8}`; `CLAIM.md` accurately claims **partial win `p1`**, not a full win.
- **Literal `p1` check:** Verbatim `p1` reads: *"An explicit union-free family (same check) of at least 145 subsets of {1..9} or at least 271 subsets of {1..10}, beating Schoenfield's construction values 144 and 270."* The connective `"or"` is disjunctive. An explicit verified union-free family of `284 >= 271` nonempty subsets of `{1..10}` satisfies the `{1..10}` branch of `p1` cleanly (`+13` above the `271` threshold, `+14` above Schoenfield's published `270`, and consistent with Andy Loo's recursive upper bound $a(10) \le a(3) + 2^3 a(7) = 4 + 8 \cdot 44 = 356$). Claiming the single cell `n=10` also adheres to the one-object-per-claim rule.
- **Confirmed scope:** `object/union_free_n10_284.txt` (sha256 `07100a5e98aff8335453cf6e7bdbd6b82cbc4fbeb2f2b9f548f03082451d44bf`) lists 284 distinct nonempty subsets of `{1..10}` in which no member equals the union of other members, establishing OEIS A347025 `a(10) >= 284` and satisfying partial win `p1` of `erdos-1023-union-free-n8`.

## 3. Independent Python 3.11 Verification & Middle-Layer Lift Lemma Audit
- **Independent witness verification (`python3.11`):**
  - SHA256 verified: `07100a5e98aff8335453cf6e7bdbd6b82cbc4fbeb2f2b9f548f03082451d44bf`.
  - Parsed `n=10`, exactly `284` sets, all nonempty subsets of `{1..10}`, canonical integer elements without intra-set duplicates, all `284` sets pairwise distinct.
  - Layer profile verified: `{3: 2, 4: 40, 5: 242}` (`2 + 40 + 242 = 284`).
  - Union-free condition verified by three independent checks: (a) frozenset proper-subset union $\bigcup_{T \subsetneq S} T \neq S$, (b) explicit private-element enumeration (every set has $\ge 1$ private element; private-element count histogram `{1: 204, 2: 8, 3: 2, 4: 34, 5: 36}`), and (c) bitmask OR check, plus standalone `claim/verify.py` self-test (`a(1..3) = 1, 2, 4` and 4 negative controls).
  - Non-lifted check: every coordinate $i \in \{1,\dots,10\}$ appears in `137` or `138` sets ($> \binom{9}{4} = 126$) with `72` or `103` strict subset pairs containing $i$, confirming the family is genuinely non-lifted.
- **Middle-layer lift lemma audit ($a(n) \ge a(n-1) + \binom{n-1}{\lfloor (n-1)/2 \rfloor}$):**
  - **Airtightness (for all $n \ge 1$, including edge cases $n=1,2$ where $k = \lfloor (n-1)/2 \rfloor = 0$):** Let $\mathcal{F}_{n-1} \subseteq 2^{[n-1]} \setminus \{\emptyset\}$ be union-free of size $a(n-1)$, and let $\mathcal{A} = \{B \cup \{n\} : B \subseteq [n-1], |B| = k\}$ with $k = \lfloor (n-1)/2 \rfloor$.
    1. Every $S \in \mathcal{A}$ contains $n$, so $S \neq \emptyset$, $S \subseteq [n]$, and $\mathcal{F}_{n-1} \cap \mathcal{A} = \emptyset$ (since $n \notin T$ for all $T \in \mathcal{F}_{n-1}$), giving $|\mathcal{F}_{n-1} \cup \mathcal{A}| = a(n-1) + \binom{n-1}{k}$.
    2. For $S \in \mathcal{F}_{n-1}$, $n \notin S$ implies no member of $\mathcal{A}$ is a subset of $S$; thus its proper subsets in $\mathcal{F}_{n-1} \cup \mathcal{A}$ are unchanged from $\mathcal{F}_{n-1}$, preserving $\bigcup_{T \subsetneq S} T \neq S$.
    3. For $S \in \mathcal{A}$, uniformity ($|T| = k+1$ for all $T \in \mathcal{A}$) makes $\mathcal{A}$ an antichain, so no $T \in \mathcal{A}$ satisfies $T \subsetneq S$. Every proper subset $T \subsetneq S$ in $\mathcal{F}_{n-1} \cup \mathcal{A}$ therefore lies in $\mathcal{F}_{n-1} \subseteq 2^{[n-1]}$ and omits $n$, so $n \in S \setminus \bigcup_{T \subsetneq S} T$.
  - By Sperner's theorem, $\binom{n-1}{\lfloor (n-1)/2 \rfloor}$ is the maximum possible single-coordinate private-extension lift. Note also that `a(10) >= 284` is verified directly from the explicit object without relying on this lemma, and beats the iterated middle-layer lift from exact `a(6)=24` (`275`) by `+9` and from `a(8) >= 80` (`276`) by `+8`.

PASS

pass: true
