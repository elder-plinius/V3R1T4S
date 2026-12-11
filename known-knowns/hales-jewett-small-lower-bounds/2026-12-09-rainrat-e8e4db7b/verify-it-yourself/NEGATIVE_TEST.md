# Negative test — the checker rejects broken objects

`kit/check_run.py` flips the middle digit of the object file and warns if the checker
still prints PASS.  On this object that flip lands on one of the three inert padding
zeros in a `<position> 0 0 0 <colour>` line (byte 532 of 970 is column 3 of line 50),
so PASS is the correct answer: only the first field (position) and the last field
(colour) are read.  A change that actually matters is caught:

## Colour corruption

Cell 0 is recoloured from 2 to 1, which makes `{0,1,7}` monochromatic:

```sh
python3 check_1d.py bad.txt 97 0,1,7
```

```
BAD shape=(0, 1, 7) base=0 k=1 colour=1
BAD shape=(0, 1, 7) base=0 k=2 colour=1
window: 97
shapes: [(0, 1, 7)]
homothets checked: 624
monochromatic homothets: 2
FAIL
```

Exit status 1.

## Duplicate position

Replacing line 2 with a copy of line 1:

```
positions do not cover 0..96: missing [1], extra []
```

The reader rejects malformed input instead of silently accepting a 96-cell window.
