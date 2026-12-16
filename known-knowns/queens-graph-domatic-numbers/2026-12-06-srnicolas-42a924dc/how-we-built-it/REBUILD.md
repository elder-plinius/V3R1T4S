From this folder, with g++ supporting C++17 and Python 3:
```sh
g++ -O3 enum.cpp -o enum
./enum 11 1 7
g++ -O3 windows.cpp -o windows
./windows 82 20000
python3 to_grid.py witness-local-82.txt > rebuilt.txt
cmp rebuilt.txt ../object/board.txt
```
The existing starting packing contains 15 disjoint size-seven classes, not an earlier finished board. Seed 82 deterministically regenerates the object with the libstdc++ shuffle implementation used for the run; the supplied object's verifier works independently of the compiler and generator.
