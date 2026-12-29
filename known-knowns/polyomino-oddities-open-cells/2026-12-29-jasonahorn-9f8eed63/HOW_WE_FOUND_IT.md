# Two tilings of one footprint

contributor text, unverified

A half turn pairs all occupied squares except the central one. Seven squares per tile and an odd number of tiles therefore force an occupied centre. But the piece covering that square need not be fixed by the rotation. Requiring every piece to have a matching opposite piece lost even a known example.

We searched for a tiling, not for a particular outline. First place the pieces crossing the middle row. Then mentally turn the lower half upside down and superimpose it on the upper half. Keep two separate records of which cells are covered. An occupied square in one half creates a debt in the other. An empty pair can stay empty. The rows can close as soon as all remaining debts cancel. Finally check congruence, connectivity and symmetry from the coordinates alone.

Small squares and a narrower strip missed. At width 11, the first two shapes hit the work limit. The next gave a 69-piece construction. The width, growth order, cuts on branching, repeated-state cache and budgets are construction choices. They prove no smaller answer impossible. We stopped at the first fully checked witness, not the shortest one.

During a subsequent audit of that construction a reviewer found a reduction. Number tiles from zero in the original solver order. Retile pieces 24 and 26: one replacement is the 180° image of piece 23. Delete this image and piece 23. The seven remaining squares of the retiled region form a congruent copy. Thus three original tiles become one. Since the deleted regions are opposite, half-turn symmetry survives. Connectivity and the absence of extra symmetries must still be checked; both verifiers start over from the resulting coordinates. The original solver output is an intermediate, not a separate claim.
