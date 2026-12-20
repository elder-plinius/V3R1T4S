# How we built it

glue_hunt.c is the solver that found the four structures (sha256 46c2cfa6f00b1cc23591e298752d669fe37f93ca5b99a0da146d9210603623cc);
glue_params.h holds its potential constants (sha256 d15cbbdc76ba999b5188b47348269a894982b1aa3a2aeb103b5110589012f1eb).
It implements the glue Al (Ercolessi-Adams 1994, cubic-spline form of Alglue.f) and glue Pb (Lim-Ong-Ercolessi 1992,
piecewise polynomial form of Pbglue.f) energies and analytic gradients, L-BFGS local minimisation, and a hunt mode
that combines cross-size and cross-metal seeding, surface relocations, basin hopping and Deaven-Ho cut-and-splice
crossover. It needs only a C compiler and libm.

Build:

    cc -O3 -o glue_hunt glue_hunt.c -lm

Usage:

    ./glue_hunt <al|pb> verify FILE
    ./glue_hunt <al|pb> polish FILE OUT
    ./glue_hunt <al|pb> hunt N PTS_DIR OTHER_PTS_DIR OUT BUDGET_SECONDS SEED

PTS_DIR is the unpacked CCD points directory of the same metal, OTHER_PTS_DIR the one of the other metal.

## Discovery runs

| cell | command | recorded result |
|---|---|---|
| Pb_120 | ./glue_hunt pb hunt 120 pb/points al/points pb_120.txt 20 20261258 | E_best -196.742914732, src=GA (Deaven-Ho crossover), 2242 local minimisations |
| Al_123 | ./glue_hunt al hunt 123 al/points pb/points al_123.txt 20 20261306 | E_best -362.144488731, src=N+1, 331 local minimisations |
| Al_104 | ./glue_hunt al hunt 104 al/points pb/points al_104.txt 20 20261312 | E_best -303.610482196, src=N+1, 475 local minimisations |
| Al_130 | ./glue_hunt al hunt 130 al/points pb/points al_130.txt 20 20261313 | E_best -383.921310945, src=N+1, 290 local minimisations |

## Polishing

The double-precision hunt outputs were polished by Newton steps using the analytic Hessian, and the energies and
gradients were checked in 45-digit arithmetic. The polished coordinates are the files in object/. The posted
structures were polished with the same procedure to give the files in the-record-we-beat/.

The CCD point files are third-party data and are not included here; they are at
https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/Al/points/all.tar and
https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/lead/points/all.tar.

No PREREG.md was frozen before this search, so none is included.
