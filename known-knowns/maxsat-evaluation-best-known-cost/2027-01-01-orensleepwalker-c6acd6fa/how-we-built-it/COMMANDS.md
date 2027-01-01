# Commands (provenance; the search uses random seeds)
WORKSPACE, HOME and SCRATCH replace local paths. inst.wcnf is the unpacked instance, p09.txt the compact task (evidence/p09.txt, made by evidence/pddl2txt.py from p09.pddl).
1. g++ -O2 -std=c++20 -o hls hls.cpp; ./hls p09.txt 60 SEED o1.txt      annealing over the places each truck visits and the package assignments; 60 s; all four runs of this call ended at 1348
2. PYTHONHASHSEED=0 python3 map.py o1.txt o1.units      names the chosen actions in the file's variables (reads inst.wcnf and p09.txt)
3. g++ -O2 -std=c++20 -o comp comp.cpp; ./comp inst.wcnf o1.units o1.v o1.res greedy      unit propagation completes the assignment (ordering variables)
4. python3 exact3.py p09.txt 5000 ex3.txt      exact solution of the road-network problem with HiGHS: 1298 (+ 50) after 8 s
5. python3 mkcert.py p09.txt 90 cert.json; python3 check_bound.py p09.txt cert.json      the certificate of the lower bound (evidence/)
hp.py is a first, slower model; it is kept for completeness.
