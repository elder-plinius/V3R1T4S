# How we found it (contributor text, unverified)

Brouwer's table is updated by hand, and a new code for one cell implies bounds for its neighbours that are not
always entered: A(n,d,w) is at least A(n+1,d,w) * (n+1-w)/(n+1) by shortening, and at least A(n-1,d,w). We ran
these implications over every cell of the fetched table. One cell came out above its tabulated lower bound:
A(45,8,8), where the table has 8258 and the 10002-word code hosted for A(46,8,8) gives at least
8263 by averaging. Shortening that code on its lightest coordinate (coordinate 31, in 1731 of the words) gives 8271.

There is no search behind this package: the whole construction is the hosted code and a 20-line script.
