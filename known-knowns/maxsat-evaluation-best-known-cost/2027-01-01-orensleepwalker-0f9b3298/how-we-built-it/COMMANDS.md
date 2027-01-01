# Commands (provenance; the search uses random seeds)
WORKSPACE, HOME and SCRATCH replace local paths.
inst.wcnf is the unpacked instance.
1. g++ -O3 -std=c++20 -o reduce reduce.cpp; ./reduce inst.wcnf red.wcnf      an equivalent smaller covering problem (108473 clauses, 7934 variables)
2. g++ -O3 -march=native -std=c++20 -o rwls2 rwls2.cpp; ./rwls2 red.wcnf 150 1000 m1000.v      one fresh start of 150 s (seed 1000 gave the answer)
3. multi.sh runs many fresh starts; evidence/fresh_starts.txt lists them
4. python3 mkbound.py INSTANCE weights.csv 75; python3 check_bound.py INSTANCE weights.csv      the lower bound (evidence/)
