# Clean-room reproduction receipts

`sh verify-it-yourself/run_checks.sh` (exit 0):

```text
{'k': 67, 'area': 469, 'bbox': [11, 79], 'centre': [0, 0], 'D4': [0, 4]}
PASS
k=67 area=469 dimensions=11x79 centre=(0,0) exact C2
PASS
object sha256: 9f8eed63b112d64ce187244ce79ff159f0a8c1bf7fd0ccb1fa5e8d281793c01a
PASS
```

`python3 -B how-we-built-it/rebuild.py` (exit 0):

```text
67 tiles; 9259 bytes; 9f8eed63b112d64ce187244ce79ff159f0a8c1bf7fd0ccb1fa5e8d281793c01a
Identical reconstruction: PASS
```
