# How we found it

Contributor text, unverified.

The brief was the V3R1T4S target alternating-sign-hypermatrices-a144017-n7: find the exact number of 7 x 7 x 7 alternating sign hypermatrices, OEIS A144017(7). The preregistration was frozen before the computation (`how-we-built-it/PREREG.md`). It listed the partial win A389236(6) first, but the run went on to the full target A144017(7).

The approach follows the meet-in-the-middle idea on the target page. An ASHM is built slice by slice, and the partial sums of the slices are 0/1 matrices. Reversing the vertical direction turns a suffix into a prefix, so the count is a sum over middle-layer states of a forward count times a backward count. The dihedral symmetry of the square, applied to all slices at once, reduces the number of states by up to a factor of 8.

Two programs were written. The first builds the layers forward from the zero matrix, row by row, and finishes with a read-only meet-in-the-middle sum in exact 128-bit arithmetic. The second builds the layers backward from the all-ones matrix, column by column, stores the middle layer explicitly, and combines residues modulo two primes. Both reproduced the known terms a(0)..a(6) before the n = 7 runs, and both gave 57106401448859236 at n = 7.
