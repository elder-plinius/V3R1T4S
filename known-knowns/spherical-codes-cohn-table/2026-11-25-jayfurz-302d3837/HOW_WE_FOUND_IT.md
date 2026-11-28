# How we found it (contributor text, unverified)

The table lists minimal polynomials for several hundred of its rows, up to degree 101; rows of the Tammes problem
with 33 or more points almost never have one. We refined the posted code of row (3,33) on its contact system with
Newton's method in ball arithmetic to 7000 decimals, then searched for an integer relation among the powers of
y = 2c/(1+c) with LLL fed a few hundred bits at a time. In this variable the coefficients are about half as long
as in c (16 digits against 37), which brings degree 97 within easy reach. A first, exploratory run on 22 November
2026 (degree bound 200, 9000 decimals) returned the polynomial; the strict run in this package, which sees only
the first 2800 decimals, returns it again, and it still vanishes at all 7000. The same pipeline returns the
table's own polynomials for rows (3,19), (3,25) and (3,26), and returns nothing on two control numbers. What
failed before: a 60-digit search of degree at most 24 (October 2026) found nothing for any row of this size, and
a public census of the table's codes records "no polynomial for the cosine" for this row. Before the panel, a
fresh-context referee tried to break the claim: it refined the code itself to 20000 decimals, where the
polynomial still vanishes, and recovered the polynomial with three lattice searches of its own; its verdict was
SURVIVES.
