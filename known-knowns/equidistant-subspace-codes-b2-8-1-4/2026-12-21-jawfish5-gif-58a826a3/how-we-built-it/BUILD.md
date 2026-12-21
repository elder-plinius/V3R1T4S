# Build and search commands

Tools: gcc (C11, no libraries beyond libc), python3 standard library. The search programs write results into a folder named out in the current directory.

    mkdir -p out
    gcc -O3 -march=native how-we-built-it/code/explore_kurz.c -o out/explore_kurz && ./out/explore_kurz
    gcc -O3 -march=native how-we-built-it/code/diag_lifted.c -o out/diag_lifted && ./out/diag_lifted
    gcc -O3 -march=native how-we-built-it/code/hunt_lifted_and_lns.c -o out/hunt_lifted_and_lns && ./out/hunt_lifted_and_lns
    gcc -O3 -march=native how-we-built-it/code/hunt_orbits.c -o out/hunt_orbits && ./out/hunt_orbits
    gcc -O3 -march=native how-we-built-it/code/hunt_orbits_full.c -o out/hunt_orbits_full && ./out/hunt_orbits_full
    gcc -O3 -march=native how-we-built-it/code/hunt_orbits_more.c -o out/hunt_orbits_more && ./out/hunt_orbits_more
    gcc -O3 -march=native how-we-built-it/code/hunt_b2_8_1_4_deep.c -o out/hunt_b2_8_1_4_deep && ./out/hunt_b2_8_1_4_deep

What each program does:
- explore_kurz.c: lifts Kurz's printed 5-dimensional 4 x 4 constant-rank-3 basis and extends it by exact max-clique (32 + 4 = 36).
- diag_lifted.c, hunt_lifted_and_lns.c: sample lifted 5-dimensional constant-rank-3 spaces, extend exactly, then large-neighbourhood search (best 40).
- hunt_orbits.c: first subgroup-orbit sweep; its C_7 dual-block run was capped at 2048 orbits and gave 49.
- hunt_orbits_full.c: full C_7 dual-block orbit graph (5307 equidistant orbits) with weighted max-clique, then unrestricted extension; writes out/best_record_57.json. This is the program that found the object.
- hunt_orbits_more.c, hunt_b2_8_1_4_deep.c: more subgroups, and large-neighbourhood search plus random restarts from 57 (no improvement).

The copies here differ from the runs only in the output folder: absolute output paths were replaced by out/.

No PREREG.md was written before the search, so none is included.

controls/: kurz_lifted_32.json (lift of the basis printed by Kurz) and best_code_40.json (a reproduced 40-member code from the lifted search), both used as positive controls by the checker.
