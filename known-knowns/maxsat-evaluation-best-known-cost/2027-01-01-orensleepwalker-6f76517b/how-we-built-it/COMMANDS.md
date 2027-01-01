# Commands (provenance; the search uses random seeds)
WORKSPACE, HOME and SCRATCH replace local paths.
heart.csv is datasets/heart.csv of github.com/FlorentAvellaneda/InferOptimalObliqueDT; inst.wcnf is the unpacked instance.
1. g++ -O3 -std=c++20 -o odt odt.cpp; ./odt heart.csv 2400 21 b21.txt      (seed 22 for a second run) searches trees from random starts
2. python3 lines.py b21.txt heart.csv tree0.json      writes the seven splits as whole-number lines (needs numpy and scipy)
3. python3 orient.py b21.txt tree0.json final.txt; python3 lines.py final.txt heart.csv tree.json      mirrors splits so that the left side is the lower one
4. python3 totree.py final.txt inst.wcnf final.v      writes the tree as a full assignment of the file
