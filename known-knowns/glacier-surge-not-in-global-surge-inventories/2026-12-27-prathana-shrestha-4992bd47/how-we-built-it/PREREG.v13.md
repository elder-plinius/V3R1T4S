# 09-00977 (Academy of Sciences Ice Cap, west side), second look, fixed Sun Dec 27 04:15:29 UTC 2026 AFTER the result of PREREG.v11.md was seen
null_test: required
Result of the first test (work/aos_heights.txt): NOT PASSED, because only one pass of summer 2026 with a partner on the same track lies in each fast stretch. Its single passes were then looked at: +140 to +250 m are clouds (weak beams of 1 Sept, all beams of 19 Sept); on the ground km 45-46 lies 26 to 50 m lower, km 51-59 lies 25 to 90 m
higher than the fixed surface (5 July, 27 July, 5 and 23 Sept). So the direction is known; this second look must show it on passes that were never fetched or opened.
Test: code/is2wide.py. After = all passes from 1 January to 30 June 2026 (folder aos26a) ALONE. Before = all passes from 1 January to 30 June of 2022, 2023 and 2024 (folders aos22a, aos23a, aos24a, never opened) and the summers 2021 to 2023 (seen). The first onset by rule 1 is February 2025.
- Heights minus the fixed surface (ArcticDEM mosaic), glacier outline, at most 3 km from the flowline, stretches of 2 km. Cloud rule: only points within 120 m of the surface; a pass counts in a stretch with 8 points or more and if the middle 80 % of its points lie within 60 m.
- Value = median of the passes after minus median of the passes before. Not limited to the same season: the snow cycle here is about 1 m (checked with control B). Corrected = value minus normal sinking (same track, same season, two years or more apart, passes from July 2019 to June 2024) times the time between the two medians.
- Upper part = stretches ending at km 46 or above it; lower part = stretches starting at km 48 or below. PASS: two neighbouring stretches of the upper part at -5 m or below AND two neighbouring stretches of the lower part at +5 m or above, plain AND corrected, each with 3 or more passes after and 3 or more before, each at
  least 3 times the spread on ice-free ground (2 km cells, slope under 15 degrees, 2 or more passes on both sides).
- Control A (false onset): before = summers 2019 and 2020, after = 1 January to 30 June 2023: must NOT pass. Control B: stretches upstream of km 30 stay within 5 m.
- No third look at passes that exist today. If it is missed, the glacier stays a lead.
Everything else (rules 1, 3, 4) as in PREREG.v11.md. That this is a second look is said in every report of it.
