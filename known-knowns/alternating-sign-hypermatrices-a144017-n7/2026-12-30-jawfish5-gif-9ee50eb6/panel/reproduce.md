context: subagent
date: 2026-12-30
role: REPRODUCE skeptic
target_id: alternating-sign-hypermatrices-a144017-n7

# REPRODUCE Skeptic Report

## 1. Quoted Definition and Proof Re-Derivation

From `spec.md`:
> "An alternating sign hypermatrix (ASHM) of order n is an n x n x n array over {0,1,-1} whose nonzero entries alternate in sign, starting and ending with +1, along every line in all three directions (Brualdi and Dahl, Adv. Appl. Math. 2018)."

Re-derived steps:
1. **1D prefix-sum equivalence**: A vector $a \in \{-1, 0, +1\}^n$ has nonzero entries alternating $+1, -1, +1, \dots, +1$ iff its prefix sums $s_k = \sum_{j=0}^{k-1} a_j$ satisfy $s_k \in \{0, 1\}$ for all $k$ and $s_n = 1$ (since $s_0 = 0$ forces the first nonzero entry to be $+1$, each $+1$ moves $0 \to 1$ forcing the next nonzero to be $-1$, each $-1$ moves $1 \to 0$ forcing the next nonzero to be $+1$, and $s_n = 1$ forces the last nonzero to be $+1$).
2. **Slice-by-slice partial-sum DP**: Fixing horizontal slices $M_z[r][c] = A[z][r][c]$, the row/column line conditions say each $M_z$ is an $n \times n$ ASM, and the vertical line condition says the partial sums $S_k = \sum_{z=0}^{k-1} M_z$ stay in $\{0, 1\}^{n \times n}$ with $S_0 = 0$ and $S_n = J$. Because each ASM has all row and column sums equal to $1$, every state $S_k \in \mathcal{L}_k$ has all row and column sums equal to $k$.
3. **Meet-in-the-middle**: Reversing the vertical axis on a suffix $(M_k, \dots, M_{n-1})$ via $\tilde{M}_j = M_{n-1-j}$ preserves ASMs and maps suffix partial sums to $\tilde{S}_j = J - S_{n-j} \in \{0, 1\}^{n \times n}$. Thus $k$-slice prefixes reaching $S$ pair with $(n-k)$-slice prefixes reaching $J - S$:
   - Even $n = 2k$: $a(2k) = \sum_{S \in \mathcal{L}_k} f_k(S)\, f_k(J - S)$.
   - Odd $n = 2k + 1$: $a(2k+1) = \sum_{T \in \mathcal{L}_k} f_k(T) \sum_{M \in \text{ASM}(T)} f_k(J - (T + M))$.
4. **$D_4$ orbit reduction**: Every $g \in D_4$ preserves ASMs, $0$, and $J$, so $f_k(g(S)) = f_k(S)$. Letting $W_k(R) = |\text{Orb}(R)|\, f_k(R)$ for canonical orbit representatives $R \in \mathcal{O}_k$, pushing weight $W_k(R)$ along each transition $R \to \text{canon}(R + M)$ sums over all $U \in \text{Orb}(R)$ to yield $W_{k+1}(R') = |\text{Orb}(R')|\, f_{k+1}(R')$, which must be divisible by $|\text{Orb}(R')|$.

## 2. Independent Verification (Written Before Reading `code/`)

### 2.1 Brute-Force Enumeration for $n \le 5$ (No DP, No Symmetry Reduction)
Built an independent C++ brute-force checker directly from the definition:
- Exhaustive scan of all $3^{n^3}$ arrays over $\{-1, 0, +1\}$ for $n = 1$ ($3$ arrays) and $n = 2$ ($6,561$ arrays): $a(1) = 1$, $a(2) = 2$.
- Backtracking enumeration of all $n \times n$ ASMs and all $n$-slice ASHMs for $n = 0..5$ with zero DP and zero symmetry reduction, literally checking all $3n^2$ lines of every single generated $n \times n \times n$ array against the definition:
  - $n = 0$: $1$ (empty array convention)
  - $n = 1$: $1$ (1 ASM; all 1 ASHMs literally verified)
  - $n = 2$: $2$ (2 ASMs; all 2 ASHMs literally verified)
  - $n = 3$: $14$ (7 ASMs; all 14 ASHMs literally verified)
  - $n = 4$: $924$ (42 ASMs; all 924 ASHMs literally verified)
  - $n = 5$: $852960$ (429 ASMs; all 852,960 ASHMs literally verified)

### 2.2 Independent Full Recomputation of $a(7)$ Modulo a Fresh Prime
Before reading `code/ashm_m1.cpp` or `code/ashm_m2.cpp`, wrote an independent C++20 meet-in-the-middle DP over $D_4$ orbits using a lock-free atomic hash table for L2 -> L3, a packed read-only lookup table for L3 -> L4, and arithmetic modulo the fresh 60-bit prime $P = 999999999999999989$ (verified prime via deterministic 64-bit Miller-Rabin, distinct from the author's primes).

Run on 3 threads (`nice -n 10`, timeout 1200 s):
- `a(0..6) mod P`: `1, 1, 2, 14, 924, 852960, 27729279360` (`n=6` in 110.8 ms)
- `n=7` layer invariants:
  - `L1`: 694 orbits, 5,040 states, `max_f = 1` (0.33 ms)
  - `L2`: 390,816 orbits, 3,110,940 states, `max_f = 57` (238.2 ms)
  - `L3`: 8,627,003 orbits, 68,938,800 states (`A001501(7)`), `max_f = 13027` (100.9 s)
  - `MITM L3->L4`: 593.5 s
- **`a(7) mod 999999999999999989 = 57106401448859236`** (total 695.0 s).
Because $57106401448859236 < P$, this independently confirms all 17 digits of the claimed value in `object/witness.json`.

## 3. Code Audit and Author Reruns

### 3.1 File Integrity
Verified SHA-256 checksums against `object/witness.json`:
- `code/ashm_m1.cpp`: `ae07021ed73f469b7a3e4bf5e0b4e281d25f06c5f5923b7ec1a0bdcd74781617` (exact match)
- `code/ashm_m2.cpp`: `57d11b9eef61c0977aa259e0519a3c9e89063af4fd07622d6bdc192cc221d91c` (exact match)

### 3.2 Audit Findings (`code/ashm_m1.cpp` and `code/ashm_m2.cpp`)
- **Independence**: Genuine algorithmic and representation independence — `code/ashm_m1.cpp` uses forward row-major addition, min-rep $D_4$, read-only L3 -> L4 MITM, and exact `unsigned __int128`; `code/ashm_m2.cpp` uses backward column-major subtraction, max-rep $D_4$, explicit L4 -> L3 materialization into a pre-keyed atomic table, and 2-prime CRT ($p_1 = 2^{61} - 1$, $p_2 = 10^{18} + 3$).
- **ASM transition tables**: Both row-by-row addition (`rt[is_last][rs][cs]` in `code/ashm_m1.cpp`) and column-by-column subtraction (`ct[is_last_col][cs][rs]` in `code/ashm_m2.cpp`) enforce alternating signs in both in-slice directions and $\{0, 1\}$ vertical partial sums, including the last-row/last-column termination condition.
- **$D_4$ symmetry**: All 8 distinct square symmetries are correctly mapped in both row-major and column-major encodings; orbit divisibility (`sl.v % os == 0`) is asserted before dividing.
- **Overflow**: Max $W_3 = 8 \times 13027 = 104,216 \ll 2^{64}$; max $W_4 = 8 \times 16,061,648 = 128,493,184 \ll 2^{64}$; final accumulation uses `unsigned __int128` (`ashm_m1.cpp`) or two 60/61-bit primes with `p1 * p2 ≈ 2.3e36 < 2^128` (`ashm_m2.cpp`). No overflow possible.
- **Hash tables and concurrency**: Capacities keep load factor $\le 51.4\%$ (`1 << 24` slots for 8,627,003 orbits), sentinel `~0ULL` cannot collide with 49-bit states, L2 -> L3 uses thread-local maps merged after `join()`, and L4 -> L3 uses a read-only `key_map` with `atomic<uint64_t>::fetch_add`. No data races.
- **Minor note (non-blocking)**: In `code/ashm_m2.cpp` lines 341–342, `key_map.find_slot(...)` is used directly without checking `sl != ~0ULL`. For $n \le 7$ this is safe because all 68,938,800 $L_3$ states are reachable and pre-populated; a guard would be good defensive practice for larger $n$.

### 3.3 Author Program Reruns
Compiled both programs per `REPRODUCE.md` (`g++ -O3 -march=native -std=c++20 -pthread`):
- **`code/ashm_m1.cpp` at `n=6` (3 threads)**: reproduced `a(0..6) = 1, 1, 2, 14, 924, 852960, 27729279360` in 95 ms (`L3` = 37,738 orbits, 297,200 states, `max_F = 1882`).
- **`code/ashm_m2.cpp` at `n=6` (3 threads)**: reproduced `a(0..6) = 1, 1, 2, 14, 924, 852960, 27729279360` in 90 ms.
- **`code/ashm_m2.cpp` at `n=7` (3 threads, `nice -n 10`, timeout 1200 s)**: completed in 613.4 s with:
  - `L6`: 694 orbits; `L5`: 390,816 orbits; `L4`: 8,627,003 orbits
  - `max_F_back4 = 16061648` (exact match to `object/witness.json`)
  - `mod p1 = 57106401448859236`, `mod p2 = 57106401448859236`
  - **`A144017(7) = 57106401448859236`** (exact match to `object/witness.json` and our independent solver).

## 4. Verdict

All claimed values (`a(0)..a(7)`), layer invariants, checksums, and proof steps are independently verified and reproduced with zero discrepancies.

pass: true
