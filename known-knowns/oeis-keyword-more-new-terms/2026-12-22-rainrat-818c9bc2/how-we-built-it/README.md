# How We Built It

- `PREREG.md`: Original run preregistration.
- `gpu_pegg_hunter.py`: RTX 5070 CUDA Twin-Golomb + simulated annealing + exact 1-opt polish solver that discovered `object/witness_a399997_n18_D133.json`.

## Dependencies (for search only; verification is stdlib-only)
- Python 3.10+
- `numpy`
- `cuda-python` + NVIDIA CUDA driver (`libcuda.so.1`) and NVRTC (`libnvrtc.so.12`)

## Command
```sh
python3 how-we-built-it/gpu_pegg_hunter.py --ns 18 --secs-each 120 --out a18_hunt.json
```
