# How we found it (contributor text, unverified)

The table lists minimal polynomials for 680 of its rows, up to degree 101; rows of the Tammes problem with 33 or
more points almost never have one. We refined the posted code of row (3,36) on its contact system with Newton's
method in ball arithmetic to 17000 decimals, then searched for an integer relation among the powers of
y = 2c/(1+c) with LLL fed a few hundred bits at a time. In this variable the coefficients are about half as long
as in c, which brought degree 195 within reach. A first, exploratory run found the polynomial; the strict run,
which sees only the first 7500 decimals, found it again, and it still vanishes at all 17000. The same pipeline
returns the table's own polynomials for rows (3,19), (3,25) and (3,26), and returns nothing on two control
numbers. What failed before: a 60-digit search of degree at most 24 (October 2026) found nothing for any row of
this size. A fresh-context referee attacked the claim in four rounds over two days; the statement was never broken,
and the last round ended SURVIVES after it refined the code itself to about 26000 digits.
