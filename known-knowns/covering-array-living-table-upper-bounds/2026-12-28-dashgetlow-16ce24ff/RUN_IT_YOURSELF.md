# Reproduce the certificate

Use a POSIX shell, C11 compiler and standard Python 3.8 or newer, from the package root. Run

~~~sh
sh verify-it-yourself/run_checks.sh
~~~

Expected output

~~~text
343 x 38, 5 symbols. Missing 0. Controls: copy column 1 over 38: 3600. Delete row 1: 119.
PASS
~~~

The checker counts all 125 symbol triples for each of 8,436 increasing column triples. It also tests two damaged copies in memory. The shell script checks the digest and a byte-for-byte reconstruction. To generate the array separately use

~~~sh
(cd how-we-built-it && python3 -B rebuild.py) | cmp object/array.txt -
~~~

The panel reports refer to the original local review folders. To run the reproduction reviewer's independent checker on the packaged witness, use

~~~sh
tmpdir=$(mktemp -d)
cc -std=c11 -O2 verify-it-yourself/independent.c -o "$tmpdir/check"
"$tmpdir/check" < object/array.txt
~~~

Expect zero missing requirements. The fixed schedule makes this reconstruction independent of the search compiler. To replay the search up to its first success, use a fresh temporary directory and a C++17 compiler with unsigned __int128. The one loop-bound edit omits later depths. The original sources are unchanged. Floating-point decisions and random draw order can differ by toolchain. The coverage test requires no search replay.

~~~sh
here=$PWD
work=$(mktemp -d)
(
  set -eu
  cd "$work"
  mkdir -p attempts/orbit/code
  cp "$here"/how-we-built-it/*.py attempts/orbit/code/
  cp attempts/orbit/code/check.py .
  python3 -B attempts/orbit/code/seven.py > attempts/orbit/seven.out
  cmp attempts/orbit/seven.out "$here/how-we-built-it/seven.out"
  python3 -B attempts/orbit/code/sec38.py
  cmp attempts/orbit/coeff.in "$here/how-we-built-it/coeff.in"
  sed 's/for(int n=2;n<5;n++)/for(int n=2;n<3;n++)/' "$here/how-we-built-it/sec38.cpp" > first.cpp
  c++ -O3 -std=c++17 first.cpp -o first
  ./first > attempts/orbit/sec38.out
  tail -1 attempts/orbit/sec38.out | cmp - "$here/how-we-built-it/schedule.txt"
  python3 -B attempts/orbit/code/lift38.py sec38
  cmp attempts/orbit/sec38.txt "$here/object/array.txt"
)
~~~

Each successful cmp is silent. The final lift reports 343 rows and zero missing interactions. Intermediate files stay in the temporary directory.
