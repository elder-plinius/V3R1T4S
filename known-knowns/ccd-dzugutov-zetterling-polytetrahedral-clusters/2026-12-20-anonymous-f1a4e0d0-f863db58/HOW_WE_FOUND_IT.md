# How we found it (contributor text, unverified)

A15 and sigma, the two crystal phases that had beaten this table in our earlier runs, are both decorated square-triangle tilings. So
this run generated random square-triangle tilings, decorated them the same way, and cut clusters from them. A compiled search (dls.c)
then rearranged the surfaces, and the results at neighbouring sizes were pooled and searched again, several rounds. Between N 214
and 236 the lowest states came to share one core: a triangle and a square of atom columns sharing an edge. N 231 had the largest
margin over every bar in PREREG.v2.md.
PREREG.v2.md replaced PREREG.md during the run. It only adds bars: growth from our own N = 195 object had turned out to reach our
leads at N 207..209, which were therefore dropped.
What failed: plain cuts (best -612.854 of 18,500 at N = 231); two tiling-only runs of 300 s stopped at -614.175 and -616.635; posted structures
as parents; more time on the older pools.
