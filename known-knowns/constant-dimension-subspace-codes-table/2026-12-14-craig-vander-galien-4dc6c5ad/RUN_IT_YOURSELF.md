# Reproduction

Use Python 3.10 or later, assertions enabled. Run from this directory.

~~~sh
sh verify-it-yourself/run_checks.sh
~~~

Expected output

~~~text
four-spaces 1080048961 meeting pairs 54941 minimum distance 4
PASS
~~~

The [proof](panel/reproduce.md) covers all pairs by rank classes, without sampling. Only the table extract is distributed here.

Packed vectors have coordinate zero least significant in base q. Prime fields use residues. Orders 4, 8 and 9 use polynomial coefficients in increasing degree modulo z²+z+1, z³+z+1 and z²+1. An extension reduction f means u^m equals the packed polynomial f(u). All indices start at zero.
The XZ text starts with the degree-five reduction, followed by 15 matrices of four rows of five digits. Prefix the identity to each linear combination of those matrices, in base-4 coefficient order. These give the maps a x+b x^4+c x^16 on the first four polynomial basis elements, with coefficients in the degree-five field.
Next come 21 blocks of 17 packed ordered left basis pairs, the cubic reduction and 21 ordered bases (u,v,W0,W1,W2) of the right space. For each remaining row (j,z,w,s), take every ordered left pair (a,b) of block j, and each cubic field element x in packed order. Write [y] for the image of the three digits of y on the last three vectors of basis j. Use the four rows
(a,[x]), (b,[t x+s]), (0,u+[z]), (0,v+[w]), where t is the cubic generator. Append the span of the first four right coordinate vectors.

The checker also compares the complete plain-text assignment in `object/cover4.txt` with the decoded XZ file. Read generator matrices by zero-based index with Python 3.10 or later.

~~~sh
python3 -B how-we-built-it/read4.py object/cover4.xz 0 1073741824 1080048960
~~~

To rebuild the uncompressed object, use Debian 12, GNU C++17 with libstdc++ 12, Python 3.11 and XZ Utils. The seeded ordering uses that standard library.

~~~sh
set -eu
cd how-we-built-it
g++ -std=c++17 -O3 cover.cpp -o cover
python3 -B graph.py 4 9 4 4 > g
python3 -B spreads.py 4 > p
{ head -1 g; tail -1 p; } | ./cover 4 > c
cat g p c > rebuilt
xz -dc ../object/cover4.xz > saved
cmp rebuilt saved
~~~
