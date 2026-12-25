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

No stdout log of the search run that produced this arc was saved. The index list how-we-built-it/logs/solver_output_indices_T4_n14.txt (sha256 44a85310466289e0d05c67c70f147e2a317d392e418e7eb0a485eef168fa23e1) was written at 08:46 Mountain Time on 2026-12-25, in the same period as the sweep that ran arc_tabu on this cell, but the seed and time limit that produced it were not recorded. 
The index list is kept as how-we-built-it/logs/solver_output_indices_T4_n14.txt. Its first line is "222 14", and it lists 222 distinct indices. Mapping those indices through the canonical point enumeration of build_planes.py gives exactly the 222 coordinate triples in object/T4_n14_k222_coords.txt (sha256 5d0f98b4a0ad3aeac777e00fd743f04467a48ca2ad0e37da6381ecfcac477639).

The search was not rerun while packaging, because its stopping point depends on wall-clock speed and the exact invocation was not recorded. The claim does not depend on reproducing the search: it rests on the object file, which the verifiers in verify-it-yourself/ check directly from the ring definition.

## Files

- arc_tabu.c: the tabu local search.
- build_planes.py, export_inc.py: plane construction and incidence export (relative paths, see above).
- logs/: the solver index list.

No PREREG.md was written before the search, so none is included.
