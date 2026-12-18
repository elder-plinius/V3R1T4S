# Negative test — the checker rejects broken objects

`kit/check_run.py` flips the middle digit of the object file and warns if the checker
still prints PASS.  On this object that flip lands on one of the three inert padding
zeros in a `<position> 0 0 0 <colour>` line, so PASS is the correct answer: only the
first field (position) and the last field (colour) are read.  A change that actually
matters is caught:

## Colour corruption

Cells 0, 2 and 7 are all set to colour 0, which makes `{0,2,7}` monochromatic:

```sh
python3 check_1d.py bad.txt 100 0,2,7
```

```
window: 100
shapes: [(0, 2, 7)]
homothets checked: 665
monochromatic homothets: 7
FAIL
```

Seven monochromatic homothets: `{0,2,7}` itself and the six that share cell 0 or 2.

## Malformed input

A duplicate position is rejected with `positions do not cover 0..99: missing [...]`,
so a 99-cell file cannot be passed off as a 100-cell one.
