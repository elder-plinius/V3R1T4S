context: fresh native Codex subagent, internal reproduction review

# A quaternary code of 1,080,048,961 four-spaces

The saved object gives exactly **1,080,048,961** distinct four-dimensional subspaces of $\mathbb F_4^9$ with minimum subspace distance **four**. This proves the stated lower bound. The size attains the upper bound for codes containing this full lifted rank-metric family. The comparison here covers the supplied table snapshot. Priority and the current literature record remain separate questions.

**Claim and definition.** The claim reads “A_4(9,4;4) >= 1080048961. Minimum subspace distance four.” Its pair condition is “for every pair compute dim(U cap W) = 2k - rank([U;W]) <= k - d/2.” With $k=d=4$, the stacked rank must be at least six. I wrote and ran a checker from the definition and packing rules before reading the submitted checker. The proof below partitions all unordered pairs by exact rank conditions.

**Object.** The SHA-256 of `cover4.xz` is `4dc6c5ad95d2a7b103841bedae42c3773938aaa000b9490a35973e2f9cc5885c`. The decompressed text has SHA-256 `8bfcbfb4cdd75e693a1559490ea85f31f2988eb9b496d67267cf5388e65a4617`.

## Decoding and rank

Use $F=\mathbb F_2[\alpha]/(\alpha^2+\alpha+1)$ with digits $0,1,\alpha,1+\alpha$. Addition is bitwise XOR. The multiplication rows in this digit order are `0000`, `0123`, `0231`, `0312`. A packed integer has coordinate zero in the least significant base-four digit. The saved reductions 6 and 22 give

$$
h^5=h+\alpha,\qquad t^3=t^2+t+\alpha.
$$

Polynomial division found no divisor of the quintic among all four monic linear and sixteen monic quadratic polynomials over $F$, and none of the cubic among the four monic linear polynomials. Any factorization would have a factor of at most half the degree, so both quotients are fields. Write $K=F(h)$ and $T=F(t)$.

Split the ambient space as $L\oplus R$, of dimensions four and five. In the graph family identify $R$ with $K$ and $L$ with $\langle 1,h,h^2,h^3\rangle_F$. For each $e=1,4,16$ in order and $m=0,\ldots,4$, I multiplied in $K$ and matched each stored row $i=0,\ldots,3$ to the five coefficients of $h^m(h^i)^e$. All 60 matched. Thus the 15 matrices with arbitrary $F$ coefficients give exactly the maps
$$
f(X)=A X+B X^4+C X^{16},\quad A,B,C\in K.
$$
These maps are $F$-linear since fourth powers preserve addition and fix $F$. Each generator $[I_4\mid f]$ is already in reduced row echelon form. For distinct coefficient triples the difference is a nonzero polynomial of degree at most 16. It has at most 16 roots, so its kernel on $L$ has dimension at most two. That kernel parametrizes the graph intersection. This proves distinctness, the distance bound within the family and the count $G=4^{15}=1,073,741,824$.

Call a two-dimensional vector space a line. I checked every packed coordinate range and the following properties by elimination over $F$.

* The 21 blocks each contain 17 ordered pairs $(a,b)$ of rank two. Enumerating their nonzero linear combinations gave 17 disjoint sets of 15 vectors covering all 255 nonzero vectors of $L$ in each block. Across blocks the 357 reduced line bases are distinct.
* All 21 right bases $(u,v,W_0,W_1,W_2)$ have rank five. For block $j$ let $[y]$ be the combination of the last three vectors with the digits of $y\in T$. Its image $W$ complements $\langle u,v\rangle$.
* For each remaining record $r=(j,z,w,s)$ I reduced $Y_r=\langle u+[z],v+[w]\rangle$. All 5,797 records gave distinct rank-two reduced bases, with no trailing records. In dimension $n$ the number of lines is $(4^n-1)(4^n-4)/(15\cdot12)$ by counting ordered bases. This gives 357 and 5,797 for the two sides.

For each record, each left line $P=\langle a,b\rangle$ in its block and each $x\in T$, the four rows are
$$
(a,[x]),\quad (b,[tx+s]),\quad (0,u+[z]),\quad (0,v+[w]).
$$
They span a space $U(P,r,x)$ whose left projection is $P$ and whose kernel under this projection is $Y_r$. The reduced form for every $x$ follows by applying the left reduction to the first two full rows, reducing the last two rows on the right, then using those last two rows to clear their pivot columns above. This gives two left pivots and two right pivots for every parameter. The last space $H$ has the first four coordinate vectors of $R$ as basis, already reduced.

## Exhaustive pair proof

For any two spaces the projection of their intersection lies in the intersection of their left projections. Its kernel is the intersection of their right kernels. The sum of those two dimension bounds therefore bounds the intersection.

* A graph has zero right kernel, so it meets any $U$ in dimension at most two and $H$ in dimension zero. Each $U$ meets $H$ inside $Y_r$.
* Different blocks give distinct left lines and distinct right lines, contributing at most one dimension each. Different left lines in the same block intersect trivially, so at most the two right dimensions survive.
* With the same left line and record but $x\ne x'$, the right differences on $a,b$ correspond to $d=x-x'$ and $td$. They span two dimensions over $F$ because $d\ne0$ and $t\notin F$. I also checked rank two for all 63 nonzero $d$. Since $W\cap Y_r=0$, no nonzero left vector lifts into both spaces. Their intersection is exactly $Y_r$, proving that distance four occurs.

It remains to check the same left line with different records. A left line determines its block and ordered basis uniquely. In that block put $D=\langle z-z',w-w'\rangle_F\subset T$. Subtracting the corresponding generators of the two right lines gives
$$
Y_r+Y_{r'}=Y_r\oplus [D],\qquad
\dim(Y_r\cap Y_{r'})=2-\dim D.
$$
Here $D\ne0$ by distinctness. If $\dim D=2$, the right kernel contributes zero and the left image contributes at most two.

If $\dim D=1$, the kernel contributes one. For the intersection to project onto all of $P$, both $a$ and $b$ must have common lifts. This happens precisely when their two lift differences belong to $Y_r+Y_{r'}$, since either lift can be adjusted by its own right line. The differences lie in $W$, so the two conditions are $d=x-x'\in D$ and $td+s-s'\in D$. Such a $d$ exists exactly when $s-s'\in D+tD$. Excluding this entire plane simultaneously checks all $64^2$ ordered choices of $x,x'$.

I compared every pair of records in each block. For $\ell$ the first nonzero difference among $z-z',w-w'$, the test first enumerated the four multiples of $\ell$ to decide whether both differences lie on its span. In that case it excluded $s-s'$ from all 16 combinations $a\ell+b(t\ell)$ with $a,b\in F$. Among **797,459** pairs, **742,518** gave dimension two and **54,941** gave dimension one. There were **zero** forbidden shifts.

The following counts use $N=5,797$, $E=17\cdot64N=6,307,136$, $B=797,459$ and $C(n)=n(n-1)/2$. Each distinct record pair is taken once, with one choice of $x$ for each record.

| Pair class | Count formula | Unordered pairs |
|---|---:|---:|
| Two graphs | $C(G)$ | 576,460,751,766,552,576 |
| Graph and $U$ | $GE$ | 6,772,235,712,856,064 |
| Graph and $H$ | $G$ | 1,073,741,824 |
| $U$ and $H$ | $E$ | 6,307,136 |
| Same record and left line | $17N C(64)$ | 198,674,784 |
| Same record, different left lines | $N C(17)64^2$ | 3,229,253,632 |
| Different records, same left line, $\dim D=1$ | $54,941\cdot17\cdot64^2$ | 3,825,651,712 |
| Different records, same left line, $\dim D=2$ | $742,518\cdot17\cdot64^2$ | 51,703,013,376 |
| Different records and left lines in one block | $B\cdot17\cdot16\cdot64^2$ | 888,458,641,408 |
| Different blocks | $(C(N)-B)17^2\cdot64^2$ | 18,942,563,872,768 |
| **Total** | $C(G+E+1)$ | **583,252,878,538,565,280** |

Each class has intersection dimension at most two, hence stacked rank at least six. There are no duplicates. The count is $G+E+1=1,080,048,961$.

## Comparison and restricted upper bound

The saved Bayreuth page for $A_4(9,4;4)$ has SHA-256 `ea88307363f9e9d1108f3178ca974ae70d9baec37a05310a461b54d55fc48890`. Its largest listed lower bound is 1,078,557,605 and its smallest general upper bound is 1,164,549,201. The construction is 1,491,356 above the former and 84,500,240 below the latter.

The page also lists 1,080,048,961 for codes containing the full lifted maximum rank distance family. A direct count explains that restriction. On any three-space of $L$ the graph maps restrict injectively by the kernel bound, and $4^{15}$ is the number of all linear maps from that three-space to $R$. Thus every three-space disjoint from $R$ lies in a graph. An additional codeword must meet $R$ in dimension at least two, since otherwise it would contain such a three-space and violate the distance condition.

Count three-spaces meeting $R$ in a line $Y$. For each $Y$ there are $(4^7-4^3)/3=5,440$ choices, counting one-dimensional subspaces of the quotient by $Y$ outside $R/Y$. No three-space can appear in two codewords. An additional codeword meeting $R$ in dimension two uses five of these three-spaces, one for each point of its two-dimensional quotient by $Y$. One meeting $R$ in dimension three uses $21\cdot4=84$, since it contains 21 choices of $Y$ and exactly one of the five quotient points for each choice lies in $R/Y$. At most one codeword lies wholly in $R$, since two four-spaces in five dimensions share at least three dimensions. Hence at most $5,440N/5+1=6,307,137$ codewords can be added to these graphs. The object reaches that limit.

## Checker runs and negative control

The definition-based checker passed. The submitted checker exited successfully and printed `four-spaces 1080048961 meeting pairs 54941 minimum distance 4` followed by `PASS`.

For a negative control I changed only the shift of zero-based assignment 47 from `0 33 4 49` to `0 33 4 24`. Assignment 43 is `0 33 54 24`. Now $D$ has dimension one and the shifts agree. Taking the same left line and the same $x$ gives two common lifts plus one common right dimension, an intersection of dimension three. Both checkers exited with status 1. The definition-based checker rejected the forbidden offset. The submitted checker reported `Shift collision in spread 0: rank=2!` before its digest check.

pass: true
