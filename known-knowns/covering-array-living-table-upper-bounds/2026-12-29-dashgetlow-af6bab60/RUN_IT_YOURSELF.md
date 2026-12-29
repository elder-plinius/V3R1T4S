# Offline replay

Use Python 3.9+ with assertions enabled, its standard library, a POSIX shell and a C11 compiler. From this directory run

~~~sh
sh verify-it-yourself/run_checks.sh
~~~

Expected output

~~~text
Original decimal array SHA-256 19829733fe4ee893224a7f42e9c52e7d5d2cda5190cd536c259d840c75e15881
shape=3970x146 triples=508080 rowsChecked=2017077600 demands=676254480 min=1 max=137 missing=0 exactlyOnce=88506753
Byte-identical reconstruction
THEOREM.md verified directly: 11 rows, 7 columns, all inactive positions, 55 equal and 55 unequal witnesses, 20 matched-pair witnesses.
PASS
~~~

The compact object uses ASCII 0 through 9 and A for ten, one character per entry and LF after each row. SHA-256 is `af6bab6041725c17e04948b9164b5d3e6c96e90155d818066f3d498f9b213957`. The checker decodes it to the exact decimal file reviewed by the panel (one space between symbols, LF after every row), SHA-256 `19829733fe4ee893224a7f42e9c52e7d5d2cda5190cd536c259d840c75e15881`. It checks all ordered triples by counting at each of 508,080 column choices and verifies a fresh construction byte for byte.

To rebuild the decimal array in a fresh directory and regenerate the small schedule, use

~~~sh
work=$(mktemp -d)
python3 -B how-we-built-it/build.py "$work/array.txt"
cc -std=c11 -O3 verify-it-yourself/independent.c -o "$work/verify"
"$work/verify" claim "$work/array.txt"
python3 -B how-we-built-it/five.py
python3 -B verify-it-yourself/check_text.py
~~~

The schedule search gives 12, 20, 28, 36, 10, 18, 34, 48, 46, 68. The replay compares it to the printed schedule and checks the printed witnesses. The general theorem is a mathematical proof reviewed by the panel. No finite test certifies all q. The original review scripts in panel/ refer to the local inputs listed in the review manifests. The verifier above is self-contained.
