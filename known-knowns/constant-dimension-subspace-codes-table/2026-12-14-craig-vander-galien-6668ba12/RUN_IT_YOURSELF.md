# Verify the code

Use Python 3.10 or later and C++17 (GCC or Clang). Run from this directory.

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output

```text
nonzero rank-one errors by (width, active rows) {(11, 4): 30705, (10, 4): 15345, (9, 4): 7665}
layers [42992622632960, 1892830674944, 30367118848, 2524205] inner planes 37863075 words 44915822950957
same block, different blocks in layer, cross-layer, inner pairs 185338056476528159704320 925789327436511278942388224 82740910187844342995860992 3185804178910
pairs with stacked rank at least 6 1008715575680835335902132446
PASS
```

## Generator matrices in object/code.json

All arithmetic is binary. Bit 0 is the first column. Write m = n − 8. Enumerate the following blocks in file order, then the inner words. Within each block take **every** assignment of the free bits, with the first bit least significant. Each word is a four-row matrix [front | tail].

* Each seed matrix A starts a block with an empty tail template E.
* For each plane A in group i (numbering from zero), E is the one-row matrix [i+1] if m = 4, and [2^i] otherwise.
* For each [x,y,a,b] in lines take A with rows a,b and E with rows x,y.

Start with the r rows of A padded on the right with zeros, then the s = 4 − r rows of E padded on the left with eight zeros. Use the least set bit of each E row as its pivot. Let H list the w = m − s nonpivot tail columns from left to right. All changes are in H.

1. Give rows 1 through r − 1 arbitrary entries on H (rows start at zero). When m > 4 also give rows r through 3 arbitrary entries on H strictly to the right of that row's pivot. Read the free bits row by row from left to right.
2. Read each changed row on H as a polynomial u_j with the first H column its constant term. Put the sum of t^j u_j for j from 1 through r − 1 (through 3 when m > 4) on H in row zero. Reduce modulo the degree-w polynomial specified in ascending coefficient order by the bits of the integer below.

| w | 2 | 3 | 4 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|
| modulus | 7 | 11 | 19 | 131 | 285 | 529 | 1033 | 2053 |

Finally, base64-decode inner, decompress XZ, and take the running XOR of successive 8-byte records, starting from zero. Each cumulative record gives a four-row matrix of m-bit rows stored as four little-endian unsigned 16-bit integers. Prepend eight zero columns to each row.

For example, read the first and last words using zero-based indices.

```sh
python3 -B verify-it-yourself/word.py object/code.json 0 44915822950956
```

## Why the check covers every pair

The front projection of a word has basis A. Its kernel has precisely the last s rows as basis. The front and tail pivot columns stay fixed under every choice of free bits, so each matrix is reduced and has rank four.

**Same block.** The pivot columns of two words identify the coefficients of any vector they share. Their intersection dimension equals four minus the rank of their difference on H. Distinct assignments differ in a free bit. For a difference of rank one, each active row would be zero or the same nonzero w-bit vector z. Row zero makes the sum of the row differences weighted by successive powers of t vanish. The checker tries every z and every nonempty subset of the active rows and finds no zero sum.

**Different blocks.** The intersection projects into the intersection of the two fronts. Its kernel lies in the intersection of the two tails. For variable tails every nonzero common vector leads at a shared pivot, so the number of common pivots bounds the kernel dimension. For fixed tails we use the actual common points. Here a point, line and plane have vector dimensions one, two and three.

* No seed four-spaces share a plane, and no listed plane lies within a seed word. A front line has dimension two. A seed word has zero tail kernel.
* All front planes are distinct. Two in one group share at most a point. In different groups the tails share no point.
* Within a given line-layer tail template, distinct front lines share no point. Across templates that might share a point we exclude repeated front lines. If a plane block and a line block could share a tail point, the front line cannot lie in that plane.

These tests bound image plus kernel by two in each case. Each inner word lies entirely in the tail, so it meets every outside word in dimension at most two. For the inner words the checker enumerates all kernels of nonzero binary forms on four coefficients. It marks every resulting reduced three-space by its pivot positions and free bits. A repeated mark would mean a pair meeting in at least dimension three.

## Single-class comparison

Through any binary point in dimension eight, planes in a distance-four class yield pairwise disjoint lines modulo that point. At most 41 such lines fit in dimension seven. If there were 42, the 126 nonzero vectors covered would leave just one point. Their XOR is zero since each line sums to zero, and all 127 nonzero vectors also sum to zero. The remaining point cannot be zero. Counting point-plane incidences thus gives at most floor(255 × 41 / 7) = 1,493 planes. For one plane in the first family of Li and Fu, Theorem 2, the rank-distance-two matrix count is 2 raised to max(4,m−1) × (min(4,m−1)−1).

## Rebuild from the public inputs

Use GNU C++17 with OpenMP for the search. The verification above works offline without running the search. Extract `codes/a2_8_4_4_5005.txt` from the [VerifyHash v1.0.0](https://doi.org/10.5281/zenodo.25150216) ZIP into this directory as `a2_8_4_4_5005.txt`. Retain the MIT notice. Also place `q2_n11_d4_k4.txt.xz` from [Craig Vander Galien’s v1.3 archive](https://doi.org/10.5281/zenodo.25167942) here. The conversion checks the archived file digest before packing its reduced rows as successive XOR differences.

```sh
grep -v '^#' a2_8_4_4_5005.txt | grep -v '^$' > seed.txt
g++ -std=c++17 -O3 -fopenmp how-we-built-it/pack.cpp -o pack
./pack seed.txt planes.txt 0 8000000 15
g++ -std=c++17 -O3 -fopenmp how-we-built-it/lines.cpp -o lines
./lines planes.txt lines.txt 52 160000
python3 -B how-we-built-it/inner_input.py 11
python3 -B how-we-built-it/encode.py 19 seed.txt planes.txt lines.txt inside > rebuilt.json
cmp rebuilt.json object/code.json
```

With zero trials the program replays the recorded winning starts. The original plane search used 52 in place of zero. The line search uses 52 starts. The encoder retains only the blocks used in this dimension. A successful comparison prints nothing. Different XZ encoder versions may encode identical bytes differently. In that case compare the decompressed inner streams and all other JSON fields separately.
