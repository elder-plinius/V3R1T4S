# Reproduction

Use Python 3.10 or later with assertions enabled. Run from the package directory.

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output

```text
planes 43115393 rank 5 12872111042703 rank 6 916596424171825
all pairs 929468535214528 minimum distance 4
PASS
```

The standard-library checker tests all possible common two-dimensional subspaces by their projection rank. It then counts plane incidences at every point. Each pair sharing a point contributes once because no pair shares a line. The other pairs have stacked rank six. No pair is sampled. The proof details and digest are in [the reproduction report](panel/reproduce.md).

Regenerate the choices with the supplied search and compare the resulting bytes. The search uses the seeded Python random generator. The original replay used CPython 3.15.2. The verification above needs only the saved object.

```sh
mkdir -p how-we-built-it/codes
python3 -B how-we-built-it/work/hk.py 9
cmp how-we-built-it/codes/hk9.json object/hk9.json
```

To stream the row space generators after that comparison, run the following command. The complete list can be large. Each line represents three length-seven rows.

```sh
cd how-we-built-it/work
python3 -B - <<'PYTHON'
from expand import code7, digits
for rows in code7(9):
    print(*(''.join(map(str,digits(v,9,7))) for v in rows))
PYTHON
```

The fields of orders 4, 8 and 9 use polynomial coefficients in increasing degree modulo z²+z+1, z³+z+1 and z²+1 respectively. Prime fields use residues. The JSON stores the quartic reduction, the trace-zero basis, the common rows, a choice at each right point and the extra planes. Only the spelling of paths differs between the panel's input and this package. The choice file is under `object/` here. The table extract replaces the raw HTML in the public package.
