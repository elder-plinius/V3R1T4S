# How We Found It

contributor text, unverified

We investigated the Chebyshev minimax overlap optimization problem for complex line packings in complex projective space $\mathbb{C}P^{4}$.
Starting from the incumbent $(5, 47)$ configuration on the Game of Sloanes README leaderboard, we identified active contact sets $\mathcal{A} = \{(j, k) : u_{jk} \ge \mu - \epsilon_{\text{active}}\}$ and set up linearized direction-finding subproblems on the horizontal tangent bundle.
Using Active-Set Sequential Quadratic Programming with HiGHS linear programming and backtracking linesearch, we equalized contact manifolds and drove down maximum coherence on $(5, 47)$ to `0.5365483510672764280564821576972643110073` in 40-digit `mpmath`.
