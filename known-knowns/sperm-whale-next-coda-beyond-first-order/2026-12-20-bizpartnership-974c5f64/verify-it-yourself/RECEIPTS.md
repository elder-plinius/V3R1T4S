# Receipts: real output of sh verify-it-yourself/run_checks.sh (2026-12-20)

```
ok   sha256 object/per_position_probs.csv
ok   sha256 object/d1_controls.csv
ok   sha256 object/result.json
ok   sha256 object/folds.csv
ok   sha256 object/bin_edges.csv
ok   2047 test positions
ok   positions are distinct
ok   every probability in (0, 1]
ok   five held-out folds present
ok   CE p_rep = 2.623397 (claimed 2.623397)
ok   CE p_self = 1.946303 (claimed 1.946303)
ok   CE p_other = 2.519120 (claimed 2.519120)
ok   CE p_full = 1.933346 (claimed 1.933346)
ok   CE p_lagfull = 1.939251 (claimed 1.939251)
ok   CE p_self_clicks = 0.827032 (claimed 0.827032)
ok   CE p_full_clicks = 0.827054 (claimed 0.827054)
G 0.012957  own-seed 95% interval [0.000887, 0.024279]  (claimed [0.000509, 0.024331])
D2 delta 0.005905  own-seed interval [-0.005502, 0.015960]  (claimed [-0.005244, 0.015936])
D3 clicks-only G -0.000022  own-seed interval [-0.001865, 0.001806]
ok   400 D1 controls with seeds 1..400
D1: real G 0.012957, best control 0.008191, real beats all controls: True
ok   best control matches result.json
decision rule: with the author's intervals LOCAL DRIFT ONLY; with this checker's intervals LOCAL DRIFT ONLY; result.json says LOCAL DRIFT ONLY
ok   verdict recomputed from the author's intervals matches result.json
PASS
```
