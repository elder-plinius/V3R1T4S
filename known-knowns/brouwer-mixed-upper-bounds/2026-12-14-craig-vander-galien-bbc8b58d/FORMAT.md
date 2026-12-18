The JSON object gives the cell, method and proof (excluded size M, weighted rows and normalized contradiction margin). XZ compression is used for mixed triple files.

## Ordered pairs

Use \(b\) binary and \(n\) alphabet-\(q\) coordinates. The second alphabet is ternary for mixed codes. For pure nonbinary codes \(b=0\). For the binary control use \(n=0\) and an empty ternary factor. Write \(A_k\) for the count of ordered pairs in the code at component distances \(k=(i,j)\). The index list \(D\) starts with \((0,0)\), then runs in lexicographic order over \(0\le i\le b,0\le j\le n,i+j\ge d\). Thus \(A_0=M\) and the other counts sum to \(M(M-1)\).

For \(s=Tr+e,\ 0\le e<T\), write \(B(s,T)=(T-e)r^2+e(r+1)^2\). This minimizes the sum of squares of \(T\) nonnegative integer counts with sum \(s\). Moving a unit from a largest to a smallest count reduces the sum whenever their difference exceeds one.

Each pair row asserts \(\sum_k g(k)A_k\ge h\).

* **P(a,t)** projects to \(a\) binary and \(t\) other positions. Count agreeing pairs by projection class and sum over coordinate choices. Then \(g(i,j)=\binom{b-i}{a}\binom{n-j}{t}\) and \(h=\binom ba\binom nt B(M,2^aq^t)\).
* **K(a,t)** sums squared character sums over all characters of these two support weights. Give each coordinate the cyclic group of prime order or, for four symbols, the group \(C_2^2\). Character orthogonality gives \(g(i,j)=K_a^{2,b}(i)K_t^{q,n}(j)\) with \(K_r^{Q,L}(x)=[z^r]\,(1+(Q-1)z)^{L-x}(1-z)^x\). Put \(D_{at}=g(0,0)\). For \(t=0\) or \(q=4\), each character takes values in \(\{1,-1\}\), hence \(h=D_{at}(M\bmod 2)\). For \(a=0,t>0\) and prime \(q\), group the characters by nonzero multiples of the same linear form. Orthogonality on its values gives \(h=D_{at}(q B(M,q)-M^2)/(q-1)\). Otherwise take zero.


Each term is [weight, rule].

## Mixed certificates on pairs

In a file with method “shell”, S denotes a split of coordinates and an integer function on shells. In a triple file S always denotes the earlier square kernel. For \(b\) binary and \(n\) ternary coordinates, use ordered component distances \(D=((0,0),\ldots)\) followed by pairs \((i,j)\) with \(i+j\ge d\) in lexicographic order. Let \(A_k\) count ordered pairs, so \(A_0=M\) and the other counts sum to \(M(M-1)\). A row with vector \(c\) asserts \(\sum c_k A_k/M\ge0\).

K and P are the character and projection inequalities of [round three](../round3/PROOF.md). For \(\sum g_k A_k\ge h\) use \(c_k=M g_k-h\,1_{k=0}\).

For S with arguments \(x,y,r,V\), choose \(x\) binary and \(y\) ternary positions. For each center \(a\) and word \(u\), look up V by the four distances between \(a,u\) in the chosen binary, remaining binary, chosen ternary and remaining ternary positions, in that order. The last index varies fastest. Write the result as \(v_a(u)\). Each integer \(F_a=\sum_{u\in C}v_a(u)\) satisfies
\[
(F_a-r)(F_a-r-1)\ge0 .
\]
Sum over centers and choices. Put \(P=2^b3^n\), \(B=\binom bx\binom ny\), and \(J=\sum_a v_a(u)\) for one split and word. Let \(H_k=\sum_{\text{splits},a}v_a(u)v_a(w)\) for a fixed pair of type \(k\). This depends only on \(k\). Use
\[
c_k=M H_k+1_{k=0}B(Pr(r+1)-(2r+1)MJ).
\]
Divide this S vector by its positive greatest common divisor.


Margin = -c0 - (M-1) max_{k != 0} c_k for the combined coefficients.
