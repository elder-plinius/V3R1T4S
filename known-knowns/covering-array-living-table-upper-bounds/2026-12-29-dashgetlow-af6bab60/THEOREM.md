# A strength-three covering array from a projective line and one extra point

**Theorem.** For every odd prime power \(q\ge 9\),
\[
 \operatorname{CAN}(3,q^2+2q+3,q)\ \le\ 3q^3-2q-1 .
\]
Here \(\operatorname{CAN}(3,k,q)\) is the least number of rows in an array with \(k\) columns over \(q\) symbols such that every three distinct columns display all \(q^3\) ordered triples. We construct such an array. We make no optimality or priority claim.

## Points and pairs

Let \(F=\mathbb F_q\), \(K=\mathbb F_{q^3}\). Fix an \(F\)-basis of \(K\). Use one representative \(u\in K^\times\) for each one-dimensional subspace over \(F\), calling its projective point an **origin**. There are \((q^3-1)/(q-1)=q^2+q+1\) origins. Collinearity means containment in a two-dimensional subspace. We use the usual coordinate dot product over \(F\). Inversion acts bijectively on projective points since changing a representative by a scalar changes its inverse by the reciprocal scalar.

**Separation lemma.** For three distinct origins, their representatives or their inverses are linearly independent over \(F\).

Indeed, if \(u,v,w\) are dependent, write \(w=au+bv\) with \(a,b\ne0\) in \(F\), since no two are proportional. Then \(r=v/u\notin F\) has degree three over \(F\) by the tower law. A relation with coefficients \(c,d,e\in F\) on the inverses would give
\[
 c+d/r+e/(a+br)=0,\qquad
 cb r^2+(ca+db+e)r+da=0 .
\]
All coefficients vanish, forcing \(c=d=e=0\).

Choose a projective line \(L\) and a point \(z\) outside it. The doubled origins are \(D=L\cup\{z\}\). Give each origin a column numbered locally by \(\epsilon=0\), and each doubled origin a second column with \(\epsilon=1\). The remaining origins are called singletons. There are \(q+1\) points on \(L\), so \(|D|=q+2\) and the width is \(q^2+2q+3\).

The inverse image of the line under pointwise inversion is an arc, meaning that no three of its points are collinear, by the lemma. Thus a dependent inverse triple from \(D\) must use \(z\) and two points from \(L\). Such pairs on \(L\) are disjoint. Two different pairs sharing a point would put three arc points on the unique line through its inverse and \(z^{-1}\). Complete these pairs arbitrarily to a perfect matching on \(L\), possible since \(q+1=2m\) is even. Order and orient the resulting pairs as \((u_i,v_i)\), \(0\le i<m\).

## All the rows

**Two linear blocks.** For the first block take every \(r\in F^3\setminus\{0\}\), and for the second every \(r\in F^3\). The entries of column \((u,\epsilon)\) in these blocks are respectively
\[
 r\cdot u,\qquad r\cdot u^{-1}+\epsilon .
\]

**Planes.** Label the \(q-2=2m-3\) planes
\[
 A_0,\ldots,A_{m-1},\qquad B_0,\ldots,B_{m-4}.
\]
Assign them bijectively the shifts \(d\in F\setminus\{0,1\}\). In either plane of index \(i\), call \(u_i,v_i\) the collision pair. The other \(q\) doubled origins are active. Give them distinct slopes \(s_u\in F\) in this plane. For each active origin choose a bit \(b_u\) by the rule below. Use a permutation \(\pi_u\) of \(F\) with
\[
 \pi_u(b_u)=0,\qquad \pi_u(1-b_u)=-d .
\]
The two inputs and two outputs are distinct, so complete the permutation arbitrarily. Slopes, permutations and bits are local to a plane.

Take all rows \((X,Y)\in F^2\). Singletons have value \(X\). At a doubled origin use values \(f_u,f_u+d\) in that order, where
\[
 f_u=X\ \text{on the collision pair},\qquad
 f_u=\pi_u(Y+s_uX)\ \text{otherwise}.
\]

**Two grids.** Make one grid for the A family and one for the B family. Each has rows \((X,t)\in F\times F^\times\). Singletons have value \(X\). For every plane in this family, with index \(i\) and shift \(d\), put
\[
 (X+t,\ X+t+d)\ \text{at }u_i,\qquad
 (X+2t,\ X+2t+d)\ \text{at }v_i .
\]
Set both entries of every unassigned doubled origin to zero. The assignments within a grid are disjoint. Repeating a pair across families causes no conflict because the grids have separate rows.

The number of rows is
\[
 (q^3-1)+q^3+(q-2)q^2+2q(q-1)=3q^3-2q-1.
\]

## Why these rows cover all triples

**Two origins.** One origin \(u\) must occur in both its columns, and the third column has some other origin \(w\). Prescribe the two values at \(u\) as \(a,a+d\), and prescribe any third value. This determines \(d\) uniquely, regardless of the order in which the columns were selected.

For \(d=0,1\) use the first or second linear block respectively. After accounting for the third column's shift, there are two independent linear equations in three variables because the two origins are distinct, also after inversion. There are \(q\) solutions before any deletion, so at least one remains.

Otherwise take the plane of shift \(d\). Subtract the third column's fixed shift, if any. For each active origin invert its permutation on the demanded base value. It now suffices to realize the two prescribed arguments for the two origins. Different forms among \(X\) and the \(Y+sX\) are pairwise independent. Thus the only obstruction is when both forms are \(X\). In that case \(u\) belongs to the collision pair and \(w\) is either the other endpoint or a singleton. The plane covers equal base values. For unequal values \(a,c\) use the grid of that family. The two base values there have forms \(X+\alpha t,X+\beta t\) with distinct coefficients in \(\{0,1,2\}\), and the required column shifts are preserved. Set
\[
 t=(c-a)/(\beta-\alpha),\qquad X=a-\alpha t.
\]
This gives \(t\ne0\) since the characteristic is odd, including in nonprime fields. No demand here involves an unassigned doubled origin. If the third origin belongs to another collision pair in the grid, it was active in the selected plane and the plane already sufficed.

**Three origins.** If the inverses are independent, the full second block covers everything by an invertible linear map followed by translation. Otherwise the first block has independent forms by the lemma. The only lost tuple is then \((0,0,0)\) in that block, since its deleted input is the unique preimage of zero and both column types there are unshifted.

Set \(X=0\) on a plane where all the doubled origins in the triple are active. Singletons already give zero. At each selected doubled origin the column giving zero has index
\[
 \epsilon=b_u\mathbin{\mathrm{XOR}}Y\qquad (Y\in\{0,1\}).
\]
Indeed the base output must be \(0\) for the first column and \(-d\) for the second. XOR here means binary complementation when \(Y=1\), independent of field arithmetic. Hence each common active plane realizes its bit vector and the complement of that vector.

It suffices to meet the following conditions on common active planes.

1. Every doubled origin is active somewhere.
2. Any two doubled origins have equal bits somewhere and unequal bits somewhere.
3. With \(z\) always assigned bit zero, the two endpoints of every matched pair exhibit \(00,01,10,11\).

With no doubled origins any plane works. With one or two, the first two conditions and complementation supply every choice of column types. With three, inverse dependence forces \(z,u_i,v_i\). Choose \(Y\) equal to the requested type at \(z\), then use condition 3 to supply the endpoint bits after undoing that complement. This gives all eight orientations. These cases exhaust the triples since no origin has three columns.

## Constructing the bits

Always use zero at \(z\). Each endpoint is inactive on at most two planes, so condition 1 holds.

**For \(m\ge6\)** use zero on all active B positions. On A planes, with indices modulo \(m\), use the following supports for bit one:
\[
 S(u_i)=\{i+1,i+2\},\qquad S(v_i)=\{i+1,i+3\}.
\]
Neither contains its own inactive index. The pair at \(i\) gives \(11,10,01,00\) on \(A_{i+1},A_{i+2},A_{i+3},A_{i+4}\), respectively. This also supplies both parities for that pair and both bit values for either endpoint against \(z\).

For endpoints of distinct pairs \(i,j\), at least \(2m-3-4=2m-7\ge5\) planes are active for both. At most four contain a one at either endpoint, giving a common zero. For an unequal position it suffices to show their supports remain different after restricting to common active planes.

Before restriction the supports are distinct. The two kinds of edges have circular distances one and two, respectively. Within each kind the forward starting point is unique, since reversing an edge of step one or two would require \(m\) to divide two or four. Restriction removes at most the index \(j\) from the first support and \(i\) from the second. If neither loses an index, or just one does, the restricted supports are distinct. If both lose one, the positive residues of \(j-i\) and \(i-j\) belong to \(\{1,2,3\}\) and sum to \(m\). Thus \(m=6\) and both residues are three. The surviving indices \(i+1,j+1\) differ. This proves condition 2 including wraparound.

**For \(m=5\)** the following seven columns are planes. A dash denotes inactivity.

~~~text
row  origin   A0 A1 A2 A3 A4 B0 B1
 0     u0      -  0  1  1  0  -  0
 1     v0      -  0  1  0  1  -  0
 2     u1      0  -  1  1  1  0  -
 3     v1      0  -  1  0  0  1  -
 4     u2      0  1  -  1  0  0  0
 5     v2      0  1  -  0  1  0  0
 6     u3      0  1  0  -  0  1  0
 7     v3      0  0  0  -  1  1  0
 8     u4      0  1  1  1  -  1  0
 9     v4      0  0  1  0  -  0  1
10     z       0  0  0  0  0  0  0
~~~

Here is an explicit check using plane numbers 0 through 6 from left to right. For condition 3 the witness planes in order \(00,01,10,11\) are respectively
\(1432,\ 0532,\ 0431,\ 0415,\ 0612\) for pairs 0 through 4. For condition 2, line \(r\) below lists witnesses for rows \(s=r+1,\ldots,10\) in order. Each two-digit entry gives an equal plane followed by an unequal plane, both active. These entries can be checked directly against the seven columns above.

~~~text
0   13 24 23 31 61 41 12 21 13 12
1   23 24 61 31 61 12 21 16 12
2   03 04 03 02 02 05 03 02
3   03 04 02 02 03 05 02
4   03 05 01 05 01 01
5   04 01 03 01 01
6   01 02 01 01
7   01 02 04
8   01 01
9   02
~~~

Thus the finite schedule works for any matching, including the arbitrarily completed pairs. This covers \(q=9\) and completes the proof. \(\square\)

## Attribution and scope

The projective blocks build on [Raaphorst, Moura and Stevens (RMS)](https://rdrr.io/cran/CAs/man/RMScopies.html), and the shifted copies on [Mickael Bergeron’s extension](https://github.com/MichelBacon/covering-arrays-rms-extension). The previous [nine-symbol case](https://github.com/elder-plinius/V3R1T4S/pull/1628) used paired grids. The seven-plane certificate here applies to every completed matching and the argument is independent of earlier array files.
