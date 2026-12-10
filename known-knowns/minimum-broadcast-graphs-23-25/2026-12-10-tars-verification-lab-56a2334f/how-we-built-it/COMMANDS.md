Environment: Python 3.13, python-sat 1.8 (pip install python-sat), minisat22 oracle.
All chains (nice, 7200 s cap): python3 ls.py N "DEG:COUNT,DEG:COUNT" SEED 7200  (N = vertex count, SEED = integer)
 n=23: "3:20,2:3" seed 1; "4:1,3:18,2:4" seed 2 | n=24: "4:2,3:18,2:4" seed 3; "4:4,3:14,2:6" seed 4; "4:1,3:20,2:3" seed 5 | n=25: "4:3,3:22" seed 6; "4:4,3:20,2:1" seed 7; "4:5,3:18,2:2" seed 8
Winning chain: python3 ls.py 25 "4:3,3:22" 6 7200 (stops at score 0; 1820 iterations). logs/ls_out_all_chains.jsonl is the log of all eight chains (stopped by hand after ~75 min, none besides seed 6 solved).
Calibration: the same code finds a 19-vertex 25-edge broadcast graph (B(19)=25) in 26 s; it did not find B(20)=26 in 280 s (see verify-it-yourself/calibration/cert_ls_19_25_1.json).
