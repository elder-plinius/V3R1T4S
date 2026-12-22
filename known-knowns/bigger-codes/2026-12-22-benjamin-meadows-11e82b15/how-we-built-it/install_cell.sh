#!/bin/bash
# install_cell.sh SOURCE TARGET: copy a generated code file and make its rebuild line
# describe both the original deterministic generation command and this installation.
set -e
srcf="$1"; dst="$2"
first=$(head -n 1 "$srcf")
case "$first" in '# rebuild: '*) ;; *) echo "missing rebuild header" >&2; exit 1;; esac
cmd=${first#'# rebuild: '}
tmp="$dst.tmp.$$"
{
  printf '# rebuild: %s; cp %s %s\n' "$cmd" "$srcf" "$dst"
  tail -n +2 "$srcf"
} > "$tmp"
mv "$tmp" "$dst"
