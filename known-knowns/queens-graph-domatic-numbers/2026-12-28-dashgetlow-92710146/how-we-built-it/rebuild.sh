#!/bin/sh
set -eu
base="$PWD"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -R how-we-built-it/attempts "$tmp/"
cd "$tmp"
mkdir data
c++ -O3 -std=c++17 attempts/census/code/pivot.cpp -o pivot
c++ -O3 -std=c++17 attempts/construct/code/pool.cpp -o pool
./pivot 13 7
python3 -B attempts/construct/code/roots.py
./pool 4
python3 -B attempts/construct/code/tile.py 4 4 2
cmp board.txt "$base/object/board.txt"
echo PASS
