# Correction of PREREG.v8.md, fixed Sun Dec 27 03:34:54 UTC 2026, BEFORE any height of Tana Glacier was read (files are being fetched, none was opened by a program that prints heights)
null_test: required
Reason: the self-test on made-up data showed an error of 0.5 m without any noise. Passes after the onset have different time gaps (about 3 or 4 years) to their matching passes before; the median of the changes was corrected with the MEAN gap.
Change: corrected change = median over the passes after of [ after minus mean of its matching passes before minus yearly change times ITS OWN gap ]. Everything else in PREREG.v8.md stays as it is, limits included.
Self-test now: without noise the error must be below 0.05 m; with noise and season the mean error over 60 made-up data sets must be below 0.3 m, and all planted changes of 9 m must be found, none in the control period.
