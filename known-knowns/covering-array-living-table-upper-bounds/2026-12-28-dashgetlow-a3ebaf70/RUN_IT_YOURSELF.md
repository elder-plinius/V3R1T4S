# Offline replay

Use a POSIX shell, a C11 compiler and Python 3.9 or later with its standard library. From the package root, run

~~~sh
sh verify-it-yourself/run_checks.sh
~~~

Expected output

~~~text
shape 2168 x 102 triples 171700 codes 125169300 row projections 372245600 missing 0
dependent counts 10920 10920 both 0 inverse checked 728
special [(0, 1, 10), (3, 7, 10), (4, 6, 10), (5, 8, 10)] collision order [(0, 1), (3, 7), (4, 6), (5, 8), (2, 9), (0, 1), (3, 7)]
trials 242 orientations 252 words [12, 20, 8, 28, 10, 34, 18, 36, 48, 46, 0]
Independent expansion matches, rows 2168 distinct rows 2168
PASS
~~~

The independent C program checks the dimensions, symbols and all 729 ordered triples on each of the 171,700 column sets. It rejects malformed input and missing combinations. The script then compares a fresh expansion from the saved words, an independent reconstruction and the file digest. Original SHA-256 is `a3ebaf7073c4adf36a8a4bc18b2c4f24fda1a4590edb403d1bca0fc589ffe7f7`.

To reproduce the first feasible schedule, run the following in a fresh shell from the same folder. The working files stay in a new temporary directory.

~~~sh
set -eu
here=$PWD
work=$(mktemp -d)
cd "$work"
mkdir -p attempts/geometry/code attempts/ports/code
cp "$here/how-we-built-it/design.py" attempts/geometry/code/
cp "$here/how-we-built-it/solve.py" attempts/ports/code/
python3 -B attempts/ports/code/solve.py
cmp attempts/ports/result/words.txt "$here/how-we-built-it/words.txt"
cmp attempts/ports/result/array.txt "$here/object/array.txt"
cc -std=c11 -O3 "$here/verify-it-yourself/count.c" -o count
./count attempts/ports/result/array.txt 2168 102
~~~

The search reports 242 trials and 252 orientation checks. Both comparisons succeed silently. The final counter prints missing=0 followed by its histogram. The signed-off reviews refer to the original local review directory. The separate historical table and third-party comparison matrices are not needed to check coverage. Only the relevant archived table excerpt is included here.
