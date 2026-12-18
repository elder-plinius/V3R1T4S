# How we found it (contributor text, unverified)

The VarBench 144-site open triangular table's best row comes from an ITensor DMRG run with a single sweep at bond
dimension 3000 along columns of the 12 x 12 rhombus, and its energy variance (37.5) showed it far from converged. With
spin-adapted DMRG (block2) the MPS path mattered more than anything else: at M = 500 the column path gave -294.41, a
snake -295.34, and a path along the lines of the (1,1) bonds -296.66. Continuing that path, M = 700 reached -298.0675,
but a fresh-context novelty check decoded an RNN value at -298.0692 from a published figure (arXiv:2505.20406), so that
claim was dropped. One repair round at M = 800 reached -298.5613. Bigger M did not fit the workspace's 15 GB disk cap.
