# Run it yourself

## 1. Check the shipped numbers (seconds, standard library only, no network)

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. The checker hashes the object files, recomputes the seven pooled cross-entropies from
`object/per_position_probs.csv`, reruns the REC-group bootstrap with its own seeds, reads the 400 null controls and
applies the pre-registered decision rule.

## 2. Rebuild everything from the source data (about 25 minutes on two cores, standard library only)

```sh
mkdir -p rebuild && cd rebuild
curl -sS -o sperm-whale-dialogues.csv \
  https://raw.githubusercontent.com/pratyushasharma/sw-combinatoriality/main/data/sperm-whale-dialogues.csv
sha256sum sperm-whale-dialogues.csv
# expected: 1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2
C=../how-we-built-it/code
python3 $C/build_object.py sperm-whale-dialogues.csv per_position_probs.csv folds.csv bin_edges.csv
python3 $C/run_primary.py sperm-whale-dialogues.csv primary          # CEs, G and its interval
python3 $C/run_contrarian.py sperm-whale-dialogues.csv               # D2-D5 and the exploratory echo rates
python3 $C/null_d1.py sperm-whale-dialogues.csv 1 400 d1.jsonl       # 400 controls, the slow step
python3 $C/baseline_r1.py sperm-whale-dialogues.csv                  # R1 check: 2.780997 (frozen recipe)
python3 $C/baseline_r1_interp_diag.py sperm-whale-dialogues.csv      # R1 diagnostic: 2.780154
python3 $C/synthetic_check.py                                        # known positive and known negative
```

`per_position_probs.csv` should match `object/per_position_probs.csv` byte for byte (same Python float
arithmetic). Expected outputs are in `how-we-built-it/outputs/`. The null controls can be split across processes
(`null_d1.py ... 1 200 a.jsonl` and `... 201 400 b.jsonl`); seeds make them deterministic.
