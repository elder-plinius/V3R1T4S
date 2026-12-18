# Reproducing the 339 rows

From this directory use a POSIX shell and Python 3 with its standard library.

~~~sh
sh verify-it-yourself/run_checks.sh
python3 how-we-built-it/rebuild339.py > rebuilt.txt
cmp rebuilt.txt object/array.txt
~~~

The checker ends in PASS. The comparison is silent on success. The generator needs only its six fixed schedules. No downloads or seed arrays are used.

## Optional replay of the search

Use a scratch directory under this folder. C++17 with unsigned 128-bit integers and Python 3 are required. The following commands replay the repair from the included precursor log.

~~~sh
mkdir -p replay/attempts/orbit/code
cp how-we-built-it/*.cpp how-we-built-it/build.py how-we-built-it/threemat.py replay/attempts/orbit/code/
cp how-we-built-it/three.out replay/attempts/orbit/
cd replay
c++ -O3 -std=c++17 attempts/orbit/code/mixwalk.cpp -o mixwalk
./mixwalk 3 > attempts/orbit/walk3.out
python3 -B attempts/orbit/code/threemat.py walk3 0
cmp attempts/orbit/walk30.txt ../object/array.txt
~~~

To regenerate the precursor before the repair, run these commands inside replay. To use the saved winning schedule directly, copy ../how-we-built-it/walk3.out to attempts/orbit/walk3.out and run only the expansion and comparison. Stochastic trajectories can vary across compilers and standard libraries.

~~~sh
c++ -O3 -std=c++17 attempts/orbit/code/three.cpp -o three
./three 0 36 300000 > attempts/orbit/three.out
~~~
