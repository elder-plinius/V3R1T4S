# Check the proof

Run from this directory. The two checkers use the Python standard library with assertions enabled. No optimizer or network is needed.

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output

```text
representation N(8,6,3) <= 8316 rows 56 margin 13125847596603384228359987761893977620010237952
obstruction N(8,6,3) <= 8316 rows 56 margin 13125847596603384228359987761893977620010237952
PASS
```

See [the rule definitions](FORMAT.md). The integer weights produce a nonnegative sum whose upper bound is strictly negative for 8317 words. The margin printed above is the magnitude of that contradiction after division by the code size.

## Repeat the search if desired

In a fresh Python 3.11 environment, starting from the same directory, run

```sh
cd how-we-built-it
python3 -m pip install -r requirements.txt
python3 -B deeper.py 'N(8,6,3)' 8331 1 trial.json
python3 -B pack.py trial.json rebuilt-N-8-6-3.json
```

The search is numerical and can use substantial memory. Floating-point variation can change the weights or prevent a successful search. The conversion to the saved format was tested byte for byte on the original solver output. To check a different candidate for the same exclusion size without the file identity check, run from `how-we-built-it`

```sh
PYTHONPATH=../verify-it-yourself python3 -B - <<'PY'
import json, lzma
from pathlib import Path
import representation, obstruction
raw = Path('rebuilt-N-8-6-3.json').read_bytes()
obj = json.loads(raw)
representation.check(obj)
obstruction.check(obj)
print('PASS')
PY
```
