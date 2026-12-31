#!/bin/sh
# Build the checker against FLINT/MPFR/GMP bundled in python-flint (macOS or Linux) or system libraries.
# usage: PY=/path/to/python-with-python-flint sh build.sh
set -e
PY=${PY:-python3}
cd "$(dirname "$0")"
if [ "$(uname -s)" = "Darwin" ]; then
  D=$($PY -c "import flint, os; print(os.path.join(os.path.dirname(flint.__file__), '.dylibs'))")
  clang++ -O2 -std=c++17 -headerpad_max_install_names -o cert cert.cpp "$D"/libflint*.dylib "$D"/libmpfr*.dylib "$D"/libgmp*.dylib
  for l in $(otool -L cert | awk '/\/DLC\//{print $1}'); do
    install_name_tool -change "$l" "$D/$(basename "$l")" cert
  done
else
  D=$($PY -c "import flint, os; p = os.path.join(os.path.dirname(flint.__file__), '..', 'python_flint.libs'); print(os.path.abspath(p) if os.path.isdir(p) else '')" 2>/dev/null || true)
  if [ -n "$D" ] && ls "$D"/libflint*.so* >/dev/null 2>&1; then
    g++ -O2 -std=c++17 -pthread -Wl,-rpath,"$D" -o cert cert.cpp "$D"/libflint*.so* "$D"/libmpfr*.so* "$D"/libgmp*.so*
  else
    g++ -O2 -std=c++17 -pthread -o cert cert.cpp -lflint -lmpfr -lgmp
  fi
fi
