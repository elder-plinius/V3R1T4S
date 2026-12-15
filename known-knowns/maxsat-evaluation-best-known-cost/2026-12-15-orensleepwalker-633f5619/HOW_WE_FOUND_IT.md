# How we found it (contributor text, unverified)
These files are small for MaxSAT, but general solvers stall on them. Three answers came from OR-Tools CP-SAT on the plain file with long time limits. For four files it worked better
to read the data set and rule model back out of the file and solve one rule-set problem per class, with CP-SAT and large-neighbourhood search, then write the rules back as a full
assignment of the original file and check it there.

A first version of this claim failed our own review: a public list was lower than our answers on two data sets, a third file turned out to be one of them renumbered, and we had not
said that heart-h and hungarian are also one problem. A new search, started from our own answer, lowered diabetes below the public number; our hungarian answer carries over to heart-h
through the renumbering; and the bupa pair, where we found nothing lower, is left out.
