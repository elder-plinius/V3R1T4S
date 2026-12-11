# Published Baseline Reference (`cavalab/srbench` `srbench_2025`)

- Reference table: `https://github.com/cavalab/srbench/raw/srbench_2025/results/black-box-tuning/results.feather` (`sha256: 5b428264a346f6bbbeabded219f87454b9206afa70c19c012075c672533f342e`)
- Upstream experiment helpers fetched and SHA-256 verified at runtime by `how-we-built-it/verify_srbench_win.py`:
  - `https://raw.githubusercontent.com/cavalab/srbench/srbench_2025/experiment/symbolic_utils.py` (`sha256: c512bc378012e20ad667bea606154fa73b34df09aa86046f6f606a54fdd8d01e`)
  - `https://raw.githubusercontent.com/cavalab/srbench/srbench_2025/experiment/read_file.py` (`sha256: a98cd7bc64d5f64a45dba34a39c2112d5b3b0c16740193f530a67a3af8368b39`)
- On `579_fri_c0_250_5`: best algorithm with median `model_size <= 20` is `BSR` (`0.529910`, median `model_size = 18.0`).
- On `1028_SWD`: best algorithm with median `model_size <= 20` is `gplearn` (`0.243018`, median `model_size = 13.5`).
- On `650_fri_c0_500_50`: best algorithm with median `model_size <= 20` is `PYSR` (`0.774987`, median `model_size = 14.0`).
