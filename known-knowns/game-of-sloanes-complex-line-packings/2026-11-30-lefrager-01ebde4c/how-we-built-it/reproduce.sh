#!/bin/sh
# Rebuild object/4x44_new.txt from the upstream record. Run from the package folder: sh how-we-built-it/reproduce.sh
# Needs: g++ with OpenMP, curl, python3 with numpy and scipy (tested with numpy 2.5.5, scipy 1.18.1).
# The final SLSQP step is sensitive to the BLAS kernel: OPENBLAS_CORETYPE=Haswell reproduced it bit for bit on two
# different machines (AMD EPYC and an Intel laptop); with another kernel it may land in a nearby basin instead.
set -eu
W=$(mktemp -d)
curl -sSf https://raw.githubusercontent.com/gnikylime/GameofSloanes/main/CurrentBestPackings/4x44_hlc.txt -o "$W/4x44_hlc.txt"
echo "f8d096470b95f9eb4e919538c2415ca285c3be479735a7b1d5916a967b6ec2a9  $W/4x44_hlc.txt" | sha256sum -c -
python3 how-we-built-it/make_start.py "$W/4x44_hlc.txt" "$W/start.txt"
cmp "$W/start.txt" how-we-built-it/start_4x44.txt && echo "start: identical to how-we-built-it/start_4x44.txt"
g++ -O3 -fopenmp -march=x86-64-v3 how-we-built-it/gos_polish.cpp -o "$W/gos_polish"
mkdir -p "$W/out"
OMP_NUM_THREADS=1 "$W/gos_polish" 4 44 "$W/start.txt" "$W/out" fine
cmp "$W/out/e_0.txt" how-we-built-it/alm_output_4x44.txt && echo "ALM output: identical to how-we-built-it/alm_output_4x44.txt"
OPENBLAS_CORETYPE=Haswell OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 DIM=4 N=44 \
  python3 how-we-built-it/slsqp_polish.py "$W/out/e_0.txt" "$W/slsqp.txt"
python3 how-we-built-it/rotate.py "$W/slsqp.txt" "$W/4x44_new.txt"
python3 verify-it-yourself/check_submission.py --file "$W/4x44_new.txt"
echo "rebuilt file: $W/4x44_new.txt (the last one or two digits of some coordinates can differ from object/ with another BLAS kernel; the coherence does not)"
