# Build and search commands

Tools: gcc (C) and python3 (standard library only). No other requirements.

## Plane construction

how-we-built-it/build_planes.py builds the five chain rings and their projective Hjelmslev planes, checks the ring axioms, and writes planes/RING.json. how-we-built-it/export_inc.py writes the incidence lists planes/RING.inc used by the search. In the copies included here, the absolute output and input directory used during the search was replaced by the relative directory "planes"; nothing else was changed. Running both from how-we-built-it/ while packaging reproduced the incidence files used by the search byte for byte.

    cd how-we-built-it && python3 build_planes.py && python3 export_inc.py

## The solver

how-we-built-it/arc_tabu.c is the tabu local search used (sha256 c1c55f66c7b56c96d2f58b55a6d3d004184cf81bf0ff64c57b3f12e45bc38ccc). Usage:

    arc_tabu INC_FILE N TARGET_K MAX_SEC SEED [OUT_FILE]

It starts from a random greedy set of target_k points, then repeatedly removes a point that lies on lines with more than n arc points and adds a point that lies on few lines that already have n arc points, with tabu tenures and random restarts after 120000 steps without improvement. When a set of target_k points has no line with more than n points, it saves the set and immediately tries target_k+1. It stops when the wall-clock limit max_sec is reached, so the stopping point depends on machine speed. The output file lists the point indices of the best saved set, with a header "k n".

## Provenance of this object

The saved solver log how-we-built-it/logs/Z25_n23.log (sha256 57b0ffbb2f1d989c8621285925106024198d9918860f6d358503567b830dd6dc) reads:

    FOUND n=23 k=566 (t=2.439s, steps=394754, restarts=1)
    FOUND n=23 k=567 (t=2.741s, steps=446012, restarts=1)
    DONE n=23 best_k=567 (tried k=568, best_E=12, steps=3350063, restarts=16)

It records that the search reached k=567 and then tried k=568 without success before its wall-clock limit. The command line, seed and time limit of that run were not recorded, so the log cannot be tied to a specific invocation. 
The index list is kept as how-we-built-it/logs/solver_output_indices_Z25_n23_best.txt. Its first line is "567 23", and it lists 567 distinct indices. Mapping those indices through the canonical point enumeration of build_planes.py gives exactly the 567 coordinate triples in object/Z25_n23_k567_coords.txt (sha256 8336b3b312b8217d08162ef65bc826e3d07b635ef8bb28a72ee9b0c37edcf0ed).

The search was not rerun while packaging, because its stopping point depends on wall-clock speed and the exact invocation was not recorded. The claim does not depend on reproducing the search: it rests on the object file, which the verifiers in verify-it-yourself/ check directly from the ring definition.

## Files

- arc_tabu.c: the tabu local search.
- build_planes.py, export_inc.py: plane construction and incidence export (relative paths, see above).
- logs/: the solver index list, and the saved solver log.

No PREREG.md was written before the search, so none is included.
