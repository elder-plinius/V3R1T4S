# How we found it (contributor text, unverified)

The table lists minimal polynomials for several hundred of its rows, up to degree 101; rows of the Tammes problem
with 33 or more points almost never have one. Row (3,98) came up in a census of the symmetry groups of the posted
codes with 73 to 100 points: it is one of two rows there with a group of order 12, and both gave a polynomial. We
refined the posted code on its contact system (96 of the 98 points; the other two touch nothing) with Newton's
method in ball arithmetic to 6500 decimals, then searched for an integer relation among the powers of
y = 2c/(1+c) with LLL fed a few hundred bits at a time. In this variable the coefficients are much shorter than
in c (18 digits against 28). A strict run on 23 November 2026 (degree bound 160, 5000 decimals seen) first
returned the polynomial; the strict run in this package repeats it on a fresh refinement, and the polynomial
still vanishes at all 6500 decimals. The same pipeline returns the table's own polynomials for rows (3,19),
(3,25) and (3,26), and returns nothing on two control numbers. What failed before: a 60-digit search of degree at
most 24 (October 2026) found nothing for any row of this size; a public census of the table's codes records "no
polynomial for the cosine" for this row; and our refinement tool, until it was repaired on 25 November 2026,
stopped a few digits short of its own target on systems this large.
