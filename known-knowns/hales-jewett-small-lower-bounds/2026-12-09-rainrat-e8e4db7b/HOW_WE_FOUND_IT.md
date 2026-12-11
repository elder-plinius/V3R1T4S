# How we found it

*contributor text, unverified*

The target was the set of open lower bounds in arXiv:2606.22155.  Table 3 lists
`G_3({0,1,7}) >= 87` as "certified colorings, no refutation yet", so that bound is
one finite colouring from Appendix D, not the true threshold.

The instance is a 1-D window: colour `{0,...,N-1}` with three colours so that no
`{c, c+k, c+7k}` is monochromatic.  That is a 3-uniform NAE hypergraph, so the same
weighted breakout walk used for `G_4({0,1,3})` runs unchanged.  A small driver
pushes the window upward one point at a time and stops at the first window with no
witness.

The walk found colourings for every window up to 97; the 97-point colouring is the
claimed object.  It was checked by two independent exhaustive checkers (Python and
C).  A 98-point window resisted 8 seeds x 300 s at best one violated constraint;
that is evidence, not proof, that the exact value is 98.
