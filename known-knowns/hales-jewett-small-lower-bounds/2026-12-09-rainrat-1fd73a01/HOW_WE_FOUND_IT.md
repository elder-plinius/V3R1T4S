# How we found it

*contributor text, unverified*

The target was the set of open lower bounds in arXiv:2606.22155.  The two
Hales-Jewett cells and the harder 1-D windows resisted, but two open three-colour
Gallai numbers did not: Table 3 lists `G_3({0,1,7}) >= 87` and
`G_3({0,2,7}) >= 87` as "certified colorings, no refutation yet", so these are
lower bounds from one finite colouring, not the true thresholds.

The instance is a 1-D window: colour `{0,...,N-1}` with three colours so that no
`{c, c+2k, c+7k}` is monochromatic.  This is a 3-uniform NAE hypergraph, so the
same weighted breakout walk used for `G_4({0,1,3})` runs on it unchanged.  A small
driver pushes the window upward one point at a time and stops at the first window
with no witness.

The walk found colourings for every window up to 100; the 100-point colouring is
the claimed object.  It was checked by two independent exhaustive checkers
(Python and C), and three fresh-context skeptics reproduced it and checked the
literature and the status page.
