# How we found it (contributor text, unverified)
General MaxSAT solvers see these files as up to 40 million clauses. Underneath, each file is a small table: 100 to 500 cells by 100 or 300 mutations, with a cost for changing each
entry, and the changed table must fit a tree of mutations. We read the table back out of the file and searched directly over trees: move a mutation or a whole branch, place every cell
at its best node, accept or reject by simulated annealing, and rebuild parts of the tree. A run took minutes per file. The best tree was written back as a full assignment of the original
file and checked there.

A first version of this claim failed our own review. A reviewer took a public answer for one file, moved seven mutations inside its tree, and got below ours. The same clean-up on our own
16 answers lowered five of them, including that one. A second version failed review too: a crashed solver run printed a lower number for one file without an answer, so that file is left out. This package holds the other 15.
