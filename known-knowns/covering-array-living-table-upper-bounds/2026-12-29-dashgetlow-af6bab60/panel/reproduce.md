# Independent reproduction of CA(3970;3,146,11)

context: fresh subagent

Before consulting any implementation I used the definition in `claim/criterion.json` as my specification.

> A covering array CA(N;t,k,v) is an N x k array over v symbols in which every choice of t columns shows all v^t tuples in some row; CAN(t,k,v) is the least such N.

## Scope and direct test

My vote concerns the supplied witness, proof, reproducibility and comparison against saved evidence. I used only `claim/` as input. Live re-fetch and literature clearance are outside this vote and belong to the separate novelty review. All paths here are relative to the adjudication directory.

I wrote `panel/reproduce.c` from the definition and ran it before opening the author's programs. I also independently reconstructed the array and checked the certificate in `panel/reproduce.py` before opening those programs. The C reader fixes dimensions by test case and admits exactly one digit or 10 per entry, one ASCII space within rows, one LF per row and immediate EOF. It transposes the data. With the middle column j outermost, all i < j and all k > j give each 3-set once. The prefix 11(11a+b) plus c indexes an injective base-11 code in 0 through 1330 for every row. Increasing column order suffices because permuting columns permutes the required tuples. Frequencies fit 16 bits, totals use 64 bits. No early success exit or sampling occurs.

| Input | Column triples | Row projections | Required tuples | Missing | Min–max multiplicity | Exactly once |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| array.txt, 3970 × 146 | 508,080 | 2,017,077,600 | 676,254,480 | 0 | 1–137 | 88,506,753 |
| yuan.txt, 3971 × 192 | 1,161,280 | 4,611,442,880 | 1,545,663,680 | 0 | 1–121 | 36,981,560 |

SHA-256 for `claim/array.txt` (1,211,786 bytes) is `19829733fe4ee893224a7f42e9c52e7d5d2cda5190cd536c259d840c75e15881`. For `claim/yuan.txt` it is `5f6be4408ddc75b7bfa210e471773761a0947f9c89e9e316092aeba3882798c6`, exactly the digest recorded in the table.

Negative controls rejected a placeholder, 11, extra space, lost final newline and trailing byte. Overwriting column 145 with column 144 throughout (zero based) made the checker report the first missing tuple 001 on 0,144,145 and exactly 144 × 11 × 11 × 10 = 174,240 missing demands, as required by equality of the last two symbols. During checker development I corrected a signed comparison warning, the paragraph selected by my text extractor and the expected parser error code for extra space. All controls then gave their specified results.

## Independent proof audit

1. For every stated q there is a degree-three extension K of F of size q³. Quotienting its nonzero vectors by q−1 scalar choices gives q²+q+1 points. Distinct points yield independent pairs. Inversion respects these classes and is involutive. For a dependent triple write w=au+bv with both coefficients nonzero. The degree of r=v/u divides 3 and exceeds 1, hence equals 3. Multiply a relation on the inverses by u r(a+br), which is nonzero. Its coefficients in descending powers of r are cb, ca+db+e, da. The degree constraint makes each zero, forcing c=d=e=0. Thus the two triples of forms cannot both have rank below three. Coordinate dot product is nondegenerate in any chosen basis.
2. A line contains (q²−1)/(q−1)=q+1=2m points. Their inverses contain no collinear triple by step 1. Adding the inverse of z can create dependent triples only on secants through it. Two such secants sharing an endpoint would coincide by uniqueness of a line through two points, violating the arc property. Hence all forced pairs are disjoint and the unused even number of endpoints can be paired. Doubling these 2m origins and z increases width by q+2 to q²+2q+3.
3. There are m A and m−3 B planes, exactly q−2 nonzero, nonunit shifts. Each has q active doubles after removing two. Slopes can biject onto F and every required partial permutation extends because 0 and −d are distinct. Every endpoint is used at most once per grid, so no grid assignment conflicts. The two linear blocks, planes and two grids total 2q³−1+(q−2)q²+2q(q−1)=3q³−2q−1 rows.
4. A triple with a repeated origin necessarily selects both copies there. Put its prescribed symbols in local order a,a+d. For d=0 or 1, undo the third column's possible translation in the corresponding linear block. Rank two leaves q solutions, still nonempty after at most one deletion. For other d, in that plane remove the third column's shift if present and invert active permutations. Two different forms among X and Y+sX are independent by their coefficients. Only X against X can fail. Equal bases work directly. For unequal bases a,c the grid assigns the relevant endpoints or singleton distinct coefficients α,β among 1,2,0, preserving the necessary shifts. Then t=(c−a)/(β−α) is nonzero and X=a−αt works. Odd characteristic ensures distinct coefficients even in extension fields. Any doubled third origin outside the selected pair was already active in the plane, so grid zeros elsewhere cannot interfere.
5. For three distinct origins, rank three of the inverse triple covers everything in the second block, including translations. Otherwise rank three of the original triple leaves exactly the zero output to repair. In a common active plane with X=0, singletons vanish and the zero copy at each active double has type b XOR Y for Y in {0,1}. This follows by evaluating the permutation at b and 1−b. No field XOR is assumed. With zero doubles any plane works, with one either type is possible, and with two both bit parities plus complementation give all four choices. With three, inverse dependence forces z and a matched pair. Since z has bit zero, fixing Y to its requested type leaves four possible endpoint bit patterns, each provided. A third copy of a single origin never occurs.
6. For m≥6 every endpoint has at most two inactive planes. At offsets 1,2,3,4 on A the paired bits are 11,10,01,00, also giving both parities against z. For different pairs at least 2m−7≥5 common active planes remain, and at most four carry a one, leaving common zero. A-support edges have cyclic lengths 1 or 2, which distinguish types. Within a type their forward starts distinguish indices since a reversed description requires m dividing 2 or 4. Restriction to common active positions can delete only j from i's support and i from j's. With neither lost the sets remain distinct, with just one lost their sizes differ. Two losses force opposite positive displacements each at most three summing to m, possible only at m=6 with both three. The surviving starts then differ by three. A differing bit is therefore present in every case.
7. For m=5 I parsed the printed tables in `claim/THEOREM.md`, checked the labels, all 77 entries and their inactivity pattern, z, activity, both parities and all orientations by direct enumeration. All 55 printed equal and 55 unequal indices are active and correct. The 20 printed pattern witnesses 1432, 0532, 0431, 0415, 0612 each give 00,01,10,11 in order for their pair. Checks use abstract endpoint indices and thus apply to any matching. I also checked all six ordered distinct grid coefficient pairs against every unequal demand in the additive model of F9. This is the only m below 6 in scope.

## Specialization and replay

For q=11, m=6. From the two linear blocks I inferred the basis 1,h,h² with h⁻¹=7+4h², hence h³=h+3. The cubic has no root among all eleven residues, so is irreducible. I used convolution and polynomial reduction, searching every field element for each unique inverse. The representatives (1,s,0), (0,1,0), (x,y,1) normalize to 133 different classes, as do the inverses. With z at index 12, enumeration of all 383,306 origin triples found 29,260 dependent triples in each system and zero common ones. The forced pairs (0,4), (1,3), (5,10), (6,9), (7,8) leave (2,11). The A schedule uses this order, B repeats the first three, and shifts run 2 through 10. Assigning slopes in increasing active index order and completing each permutation in ascending unused output order gives 1,330 + 1,331 + 1,089 + 220 rows, matching every byte of the supplied file.

I then read the supplied programs and replayed `claim/REPRODUCE.md` in two separate temporary copies using Python 3.9.6 and Apple clang 21.0.0, with Python hash seeds 13 and 107. Both builds matched via cmp, all five commands succeeded each time and stdout matched between runs. Every nonempty histogram bin agreed with my independent run.

Reproduction commands from the adjudication directory follow. The saved outputs are `panel/reproduce-counts.txt`, `panel/reproduce-log.txt` and `panel/reproduce-replay.txt`.

```sh
cc -O3 -std=c11 -Wall -Wextra -Werror panel/reproduce.c -o panel/reproduce-check
panel/reproduce-check claim claim/array.txt
panel/reproduce-check yuan claim/yuan.txt
python3 -B panel/reproduce.py
python3 -B panel/reproduce-replay.py
```

The saved table SHA-256 is `6266b3a5446f606341887535d5435247ae3ed011cd2f3c9428a97c52a9e7693f`. Its Git blob ID matches the scout's. Across all 51 CITED or VERIFIED strength-three, eleven-symbol rows of width at least 146, the minimum is 3971 (181 CITED and 192 VERIFIED). The 41 qualifying imported November 2024 rows give the same minimum. No qualifying Bergeron or Numaro entries occur, and the two qualifying derived rows have minimum 10461. Thus 3970 beats the supplied baselines by at least one and exceeds 11³. This comparison uses the imported frozen series and saved snapshot only. No conclusion on priority, optimality or live status is implied.

pass: true
