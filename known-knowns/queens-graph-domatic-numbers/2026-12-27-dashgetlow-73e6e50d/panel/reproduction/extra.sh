set -euo pipefail
ulimit -t 180
ulimit -f 340000
ulimit -c 0
./definition 8 > mine.again
cmp mine.again mine.txt
./definition 19 ../../claim/candidates/half19.txt
"$PY" -B controls.py
"$PY" -u -B independent.py
"$PY" -u -B models.py
echo COMPLETE
