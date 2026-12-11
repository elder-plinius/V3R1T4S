#!/bin/sh
# Run from the package root folder: sh verify-it-yourself/run_checks.sh
# Requires Python 3 with numpy, scipy, pandas, openpyxl.
# Offline mode: set GO1_EVAL_DIR (clone of GOCompetition/Evaluation at 6449d3c5),
#   GO1_RT_DIR (Network_03R-200/scenario_55), GO1_OF_DIR (Network_03O-200/scenario_55),
#   GO1_XLSX (C1_E4_scenario_results_20200106.xlsx), and optionally GO1_PYTHON.
# Online mode: if unset, downloads the sha256-pinned OEDI 6153 files and clones GOCompetition/Evaluation at commit 6449d3c5.
set -eu

PY="${GO1_PYTHON:-python3}"
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT

EVAL_DIR="${GO1_EVAL_DIR:-}"
if [ -z "$EVAL_DIR" ]; then
  EVAL_DIR="$WORK/GO1-Evaluation"
  git clone --quiet https://github.com/GOCompetition/Evaluation.git "$EVAL_DIR" || { echo "git clone failed"; echo FAIL; exit 1; }
  git -C "$EVAL_DIR" checkout --quiet 6449d3c58616a49be1787726b308ef00f42e7b10 || { echo "git checkout failed"; echo FAIL; exit 1; }
fi

XLSX="${GO1_XLSX:-}"
if [ -z "$XLSX" ]; then
  XLSX="$WORK/C1_E4_scenario_results_20200106.xlsx"
  "$PY" -c "import urllib.request,sys; r=urllib.request.Request('https://data.openei.org/files/6153/C1_E4_scenario_results_20200106.xlsx', headers={'User-Agent':'V3R1T4S-verify'}); open(sys.argv[1],'wb').write(urllib.request.urlopen(r, timeout=120).read())" "$XLSX" || { echo "workbook download failed"; echo FAIL; exit 1; }
fi

RT_DIR="${GO1_RT_DIR:-}"
if [ -z "$RT_DIR" ]; then
  RT_ZIP="$WORK/rt.zip"
  "$PY" -c "import urllib.request,sys,zipfile,os,hashlib
r=urllib.request.Request('https://data.openei.org/files/6153/Challenge_1_Final_Event_Real-Time_Synthetic_Scenarios.zip', headers={'User-Agent':'V3R1T4S-verify'})
b=urllib.request.urlopen(r, timeout=600).read()
assert hashlib.sha256(b).hexdigest()=='dba1705e5ecd61db385797882e6a21c16126a5cdfe2e986ccb7392b4441694f4'
open(sys.argv[1],'wb').write(b)
os.makedirs(sys.argv[2], exist_ok=True)
with zipfile.ZipFile(sys.argv[1]) as zf:
    for m in zf.namelist():
        if 'Network_03R-200/scenario_55/' in m and not m.endswith('/'):
            open(os.path.join(sys.argv[2], os.path.basename(m)), 'wb').write(zf.read(m))
" "$RT_ZIP" "$WORK/rt55" || { echo "RT zip download failed"; echo FAIL; exit 1; }
  RT_DIR="$WORK/rt55"
fi

OF_DIR="${GO1_OF_DIR:-}"
if [ -z "$OF_DIR" ]; then
  OF_ZIP="$WORK/of.zip"
  "$PY" -c "import urllib.request,sys,zipfile,os,hashlib
r=urllib.request.Request('https://data.openei.org/files/6153/Challenge_1_Final_Event_Offline_Synthetic_Scenarios.zip', headers={'User-Agent':'V3R1T4S-verify'})
b=urllib.request.urlopen(r, timeout=600).read()
assert hashlib.sha256(b).hexdigest()=='e6859a0eb76faa69c8ade8571ed6325ee75870b2e2093bbbb49093b74aed4d0c'
open(sys.argv[1],'wb').write(b)
os.makedirs(sys.argv[2], exist_ok=True)
with zipfile.ZipFile(sys.argv[1]) as zf:
    for m in zf.namelist():
        if 'Network_03O-200/scenario_55/' in m and not m.endswith('/'):
            open(os.path.join(sys.argv[2], os.path.basename(m)), 'wb').write(zf.read(m))
" "$OF_ZIP" "$WORK/of55" || { echo "OF zip download failed"; echo FAIL; exit 1; }
  OF_DIR="$WORK/of55"
fi

PYTHONDONTWRITEBYTECODE=1 "$PY" verify-it-yourself/check_go1.py \
  "$EVAL_DIR" "$RT_DIR" "$OF_DIR" "$XLSX" \
  object/solution1.txt object/solution2.txt.xz
