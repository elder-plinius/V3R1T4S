# Preregistration, Sat Dec 26 17:06:39 UTC 2026. Read so far: file structure, dates and satellites of the velocity files; no speed of any glacier.
Criterion: p2, verbatim in target.md, with rules (1) and (2) of the success criterion.
Population: every glacier of the newest Lovell et al. inventory (v4) matched to an RGI 7.0 ID, main flowline at least 4 km, inside an ITS_LIVE v2.2 time series cube.
Screen (finds candidates, proves nothing): three points at 30, 50 and 70% of the main flowline; pair speeds v with 5 to 100 days between the images; own speed = median of all pairs before 2024; a glacier is flagged when at one point or
more the running 120-day median after 1 January 2024 (at least 10 pairs) reaches both 3 times the own speed and the own speed plus 60 m/yr.
Rule 1 test for flagged glaciers, all points every 120 m along the flowline: speed along the flow direction; a pair counts on a segment of 2 km or more when 60% of its points are valid, its value is their median; own median = median over
all pairs of the whole record with 10 to 400 days; threshold = the larger of 3 times the own median and the own median plus 100 m/yr; 30-day bins of pairs with 10 to 60 days; the fast span is the longest run of bins at or above the threshold
with at most one empty bin between two; pass = 120 days or more, 10 or more pairs lying fully inside the span at or above the threshold, from 2 or more of Landsat, Sentinel-1, Sentinel-2.
Onset: the first bin of that span; must be 1 January 2024 or later. For a clean claim every 30-day bin of 2022 and 2023 must also stay below twice the own median or 50 m/yr above it, whichever is larger.
Rule 2 test: (a) two ArcticDEM strips (s2s042), one before the onset and one after, shifted onto each other on ice-free ground (outside all RGI 7.0 outlines), at 32 m or finer; or (b) ICESat-2 repeat heights. Upper part = upper half of the
flowline, lower part = lower half. Pass: a median height change of -5 m or less over a stretch of 1 km or more in the upper half and of +5 m or more over 1 km or more in the lower half, each at least 3 times the spread on ice-free ground; or a
front advance of 200 m or more seen in the strips or in optical images, with +5 m or more behind it.
Water-ending glaciers are allowed for p2, but preferred only if the front advances.
Novelty: not among the events of Guillet et al. 2025; not in the regional event lists found by search (for Svalbard at least Strozzi et al. 2026, The Cryosphere 20, 1679).
Controls: the same rule 1 test on 400 glaciers of the same regions that the inventory does not list, same length limit, drawn at random (seed 26); it must pass for fewer than 1 in 100 of them, and passes are looked at one by one.
null_test: required
Published baseline: none has code for this step; no score is compared.
