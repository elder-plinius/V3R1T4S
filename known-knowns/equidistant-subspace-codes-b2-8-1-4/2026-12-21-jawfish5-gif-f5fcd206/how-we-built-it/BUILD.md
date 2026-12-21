# Build and search commands

Tools: gcc (C11, no libraries beyond libc), python3 standard library. The search programs write results into a folder named out in the current directory.

    mkdir -p out
    gcc -O3 -march=native how-we-built-it/code/hunt_p1_c15.c -o out/hunt_p1_c15 && ./out/hunt_p1_c15
    gcc -O3 -march=native how-we-built-it/code/hunt_p1_frob.c -o out/hunt_p1_frob && ./out/hunt_p1_frob
    gcc -O3 -march=native how-we-built-it/code/hunt_p1_filtered.c -o out/hunt_p1_filtered && ./out/hunt_p1_filtered
    gcc -O3 -march=native how-we-built-it/code/hunt_p1_ext.c -o out/hunt_p1_ext && ./out/hunt_p1_ext

What each program does:
- hunt_p1_c15.c: C_15 dual-block orbits in F_2^10 through a fixed intersection point; writes out/p1_record_76.json. This is the program that found the p1 object.
- hunt_p1_frob.c, hunt_p1_filtered.c, hunt_p1_ext.c: further p1 attempts with C_15 : C_4 and extra orbits (best 76).

The copies here differ from the runs only in the output folder: absolute output paths were replaced by out/.

No PREREG.md was written before the search, so none is included.
