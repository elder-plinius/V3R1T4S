# Reproduce
g++ -O3 -march=native -std=c++20 -pthread code/ashm_m1.cpp -o m1
g++ -O3 -march=native -std=c++20 -pthread code/ashm_m2.cpp -o m2
./m1 7 3
./m2 7 3
Each prints a(0)..a(7) and takes about 10 minutes on 3 threads. Use 6 instead of 7 for a sub-second calibration run.
Method 1: forward partial-sum DP over D4 orbits, row-major, exact 128-bit meet-in-the-middle.
Method 2: backward partial-sum DP over D4 orbits, column-major, materialized middle layer, modular arithmetic.
