The JSON object gives the cell, method and proof (excluded size M, weighted rows and normalized contradiction margin). XZ compression is used for mixed triple files.

## Ordered pairs

Use \(b\) binary and \(n\) alphabet-\(q\) coordinates. The second alphabet is ternary for mixed codes. For pure nonbinary codes \(b=0\). For the binary control use \(n=0\) and an empty ternary factor. Write \(A_k\) for the count of ordered pairs in the code at component distances \(k=(i,j)\). The index list \(D\) starts with \((0,0)\), then runs in lexicographic order over \(0\le i\le b,0\le j\le n,i+j\ge d\). Thus \(A_0=M\) and the other counts sum to \(M(M-1)\).

For \(s=Tr+e,\ 0\le e<T\), write \(B(s,T)=(T-e)r^2+e(r+1)^2\). This minimizes the sum of squares of \(T\) nonnegative integer counts with sum \(s\). Moving a unit from a largest to a smallest count reduces the sum whenever their difference exceeds one.

Each pair row asserts \(\sum_k g(k)A_k\ge h\).

* **P(a,t)** projects to \(a\) binary and \(t\) other positions. Count agreeing pairs by projection class and sum over coordinate choices. Then \(g(i,j)=\binom{b-i}{a}\binom{n-j}{t}\) and \(h=\binom ba\binom nt B(M,2^aq^t)\).
* **K(a,t)** sums squared character sums over all characters of these two support weights. Give each coordinate the cyclic group of prime order or, for four symbols, the group \(C_2^2\). Character orthogonality gives \(g(i,j)=K_a^{2,b}(i)K_t^{q,n}(j)\) with \(K_r^{Q,L}(x)=[z^r]\,(1+(Q-1)z)^{L-x}(1-z)^x\). Put \(D_{at}=g(0,0)\). For \(t=0\) or \(q=4\), each character takes values in \(\{1,-1\}\), hence \(h=D_{at}(M\bmod 2)\). For \(a=0,t>0\) and prime \(q\), group the characters by nonzero multiples of the same linear form. Orthogonality on its values gives \(h=D_{at}(q B(M,q)-M^2)/(q-1)\). Otherwise take zero.

## Orbit variables and the common margin

The certificate stores `[weight,rule]` terms. A row is a nonnegative linear form in counts. All weights are positive integers except that equality weights may have either sign. Terms with the same rule add.

For an ordered triple \((x,y,z)\) in one alphabet group of length \(L\), let \(p,u,v\) count the coordinates where only \(x,y,z\), respectively, differ. Let \(f\) count three distinct symbols, and \(e=L-p-u-v-f\). Binary coordinates have \(f=0\). The distances in order \(xy,xz,yz\) are \(p+u+f,p+v+f,u+v+f\). Combine the binary and other components into edge labels \(i,j,k\in D\).

Permuting the three words is a bijection on the set of ordered triples. Sort the three **paired** singleton vectors \((p_2,p_q),(u_2,u_q),(v_2,v_q)\) together, retaining \(f_q\). The resulting variable \(X_\tau\) counts one ordered type in this orbit. Never sort the two alphabets separately. When summing over triples, add a coefficient once per distinct orientation. A repeated-word variable is \(A_k\), and \(X_0=M\).

* **E(k)** sums the counts for all ordered types whose last edge is \(k\), then subtracts \(M A_k\). This is zero by the free choice of \(x\).
* **P and K** now contribute \(M\sum_k g(k)A_k-h X_0\).

Let \(c_\tau\) be the weighted coefficients after collecting terms and let \(R=\max(0,\max_{\tau\ne0}c_\tau)\). The nonzero representatives count disjoint subsets of the \(M^3-M\) triples outside the full diagonal. The linear combination is therefore at most \(M[c_0+(M^2-1)R]\). The stored margin is exactly
\[
-c_0-(M^2-1)R>0.
\]

**F(a,t,r,side)** uses the same projections as P. The residual lengths are \(b-a,n-t\). Delete the largest \(d-1\) alphabets among those positions. The remaining alphabet product \(U\) bounds every class size \(z\) because deletion preserves distinctness. Sum \(z(z-r)(z-r-1)\) for side zero or \((U-z)(z-r)(z-r-1)\) for side one over all classes including empty ones. Both are nonnegative by integrality. Multiply by \(M\). Before multiplying, the four moments are
\[
\binom ba\binom nt 2^a q^t,\quad
\binom ba\binom nt M,\quad
\sum_{i,j}\binom{b-i}a\binom{n-j}t A_{i,j},\quad
\sum_{\rm ordered\ types}\binom{e_2}a\binom{e_q}t X_\tau .
\]
Represent constants after multiplication using \(X_0=M\).

## Bounds within a triple type

**B and R** fix \(y,z\) at the specified last edge and count possible \(x\) for one specified orientation. A bound \(U\) gives \(U A_k-X_\tau\ge0\). The two components of \(k\), the three sorted singleton vectors, rainbow count and \(U\) follow the rule letter. The last edge determines the singleton vector of \(x\) by subtraction. Interchanging the other two words does not affect the cap.

For each alphabet of size \(Q\), normalize the labels separately at each position to put the two fixed symbols first. The agreement group of length \(e+p\) requires frequencies \((e,p)\) with category sizes \((1,Q-1)\). The disagreement group of length \(u+v+f\) requires frequencies \((u,v,f)\) with category sizes \((1,1,Q-2)\). Omit empty categories. These choices describe a product of constrained sets. The same construction with \(y=z\) gives a single shell.

In a group of length \(L\) with category sizes \(r_j\) and frequencies \(a_j\), the ambient count is \(L!\prod_j (r_j^{a_j}/a_j!)\). Multiply across groups. For \(w\) words, the occurrences in category \(j\) are distributed among \(Lr_j\) coordinate-symbol slots. Their contribution to ordered agreements including the diagonal is at least \(B(wa_j,Lr_j)\). If the sum over all groups and categories exceeds
\[
(b+n)w^2-dw(w-1),
\]
then \(w\) words are impossible, and so is any larger number. Fixed coordinates can be removed from both sides. B uses the ambient count and this distance test, as in the fiber cuts of [Hashimoto](https://doi.org/10.5281/zenodo.24912279).

R also iterates the following shortening argument. At least \(\lceil wa_j/(Lr_j)\rceil\) words share one particular slot. Delete its coordinate in that subcode. Its distance is unchanged and its frequency in that category is reduced by one. A bound \(U'\) on this smaller problem gives \(\lfloor Lr_j U'/a_j\rfloor\) on the original one. The first checker computes bounds from the smaller groups up. The second starts at \(w=U+1\) and independently verifies a contradiction, including the option to take a subset.

## Square kernels

**S(l,s,h,V)** uses \(l\) binary coordinate pairs, \(s\) color contrasts and \(h\) pairs in the other alphabet. For each \(x\in C\) let \(D_j(y)=1[y_j\ne x_j]\). Choose the contrast positions as a set, then disjoint unordered coordinate pairs in an ordered list within each alphabet, disjoint also from the contrast positions. For a pair \(a<c\) use \(D_a(y)-D_c(y)\). For a contrast position choose \(r\ne x_j\) and use \(D_j(y)((q-1)1[y_j=r]-1)\).

Multiply all these factors by \(V_{d(x,y)}\) in component-distance order, sum over \(y\in C\), square, sum over \(x\) and all choices, and divide by \((q-1)^s\). Expanding gives \(V_i V_j\) times the product of one factor from each alphabet group. For a group with \(a\) contrasts and \(r\) pairs this factor is
\[
[z^a]\,(1+(Q-2)z)^p(1-z)^f\ \cdot H_r(p+f-a,e,u,v),
\]
taken as zero if \(a>p+f\). For binary positions take \(a=0,r=l\). For the other positions take \(a=s,r=h\). The normalized sum over a single contrast label gives \(Q-2\) for equal changes and \(-1\) for two different changes. Among the remaining support indicators, matching 11 with 00 contributes positively and matching 10 with 01 contributes negatively. Choosing the first pair gives
\[
H_0=1,\qquad H_r(t,e,u,v)=teH_{r-1}(t-1,e-1,u,v)-uvH_{r-1}(t,e,u-1,v-1),
\]
omitting terms with zero prefactors. This proves the kernel formula without any assumption about a solver's matrix decomposition.
## W rows
For a center \(a\), let \(T(a)=\sum_{y\in C}V_{d(a,y)}\), where V is an integer vector indexed from zero. Each W row is a sum of \(T(a)^2\) over specified centers. A radius-two ball around each codeword is disjoint from every other such ball. The same is true after deleting any single coordinate, since that leaves distance at least five and keeps all words distinct.

* W with tag 1 or 2 sums over all centers at that exact distance from a word of C.
* Tag 3 sums over centers outside all radius-two balls.
* Tag 100 sums over all choices of one deleted coordinate and then over the uncovered centers in the shorter space. Compute both distances in the shorter space.

To reconstruct the uncovered sum, first include every center. At length \(L\) a pair at distance \(k\) contributes
\[
\sum_{i,j} V_i V_j [s^i t^j]\, (1+2st)^{L-k}(s+t+st)^k.
\]
This multiplies the ordered-pair count. For deletion, a pair at original distance \(k\) remains at \(k\) for \(13-k\) choices and drops to \(k-1\) for the other \(k\). Omit zero multiplicities.

Next subtract the covered part. In each ordered triple \((x,y,z)\), put \(x=0\) by relabeling and enumerate \(a\) within two changes of \(x\). Add \(V_{d(a,y)}V_{d(a,z)}\) once per such center. For tag 100 first remove the chosen coordinate of all three words. For tags 1 and 2 use only the corresponding exact number of changes, without any subtraction from the all-center count. Every orientation contributes once, including coincident words. Disjointness gives the precise subtraction without overlap.
