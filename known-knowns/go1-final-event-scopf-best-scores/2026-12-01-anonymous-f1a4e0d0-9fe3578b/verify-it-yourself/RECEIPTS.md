# Verification Receipts

Captured on 2026-12-01T12:56:41Z from the package root directory via `sh verify-it-yourself/run_checks.sh` (using locally cached sha256-pinned OEDI 6153 scenario 55 files and untouched `GOCompetition/Evaluation` commit `6449d3c58616a49be1787726b308ef00f42e7b10`).

```text
smoke_test examples/case2: obj=87932692.73915075 cost=4857.04594734 pen=87927835.69320340 infeas=0
decompressed solution2.txt: bytes=5725842 sha256=c73228bf8f415a743fd4b5f03769c4e65136281863dc8eb70965ec6ecb88b9e1
official RT (Network_03R-200 scn 55): obj=257020.102242951 cost=256964.108075471 pen=55.994167480 max_nonobj_viol=7.000e-12 infeas=0
official OF (Network_03O-200 scn 55): obj=257020.102242951 cost=256964.108075471 pen=55.994167480 max_nonobj_viol=7.000e-12 infeas=0
independent go1.py: obj=257020.102243628 feasible=True diff_vs_official=6.774e-07
workbook D1_best=259244.645883487 (gravityx); D2_best=257225.282147072 (Lehigh  University); min_bar=257225.282147072; threshold=257225.024921790
margin_vs_min_bar=205.179904121 (7.976662e-04 relative)
PASS
```
