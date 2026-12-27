To repeat from the parent of claim on macOS, use a fresh copy of the panel in the same relative layout. Use Apple Clang with libc++, assertions enabled, and set PY to a Python 3.12 interpreter.

```sh
(cd claim && shasum -a 256 -c audit/certified-inputs.sha256)
cd panel/reproduction
export PY=python3.12
cp -R ../../claim replay
c++ -std=c++17 -O3 definition.cpp -o definition
taskpolicy -c background ./definition 8 > mine.txt
taskpolicy -c background bash rerun.sh > rerun.log 2>&1
taskpolicy -c utility bash extra.sh > extra.log 2>&1
```

The replay script uses the exact supplied solver and proof checker from its local copy. It uses the complete D4 expansion test in place of a second exponential run over all 840 B vertices. The extra script uses the original files directly and compares its output to the earlier catalogue. Both scripts stop on errors.
