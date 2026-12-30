#!/bin/sh
set -eu
DIR="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
PY=""
for cand in "${PYTHON:-}" python3 python3.13 python3.12 python3.11 /opt/homebrew/bin/python3.13 /usr/bin/python3; do
    [ -n "$cand" ] || continue
    if command -v "$cand" >/dev/null 2>&1 && "$cand" -c "import numpy" >/dev/null 2>&1; then
        PY="$cand"
        break
    fi
done
if [ -z "$PY" ]; then
    echo "VERIFICATION ERROR: No Python 3 interpreter with numpy found"
    echo "FAIL"
    exit 1
fi
exec "$PY" -B "$DIR/check_darkmachines.py"
