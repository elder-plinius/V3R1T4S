# Real output of verify-it-yourself/check.py
```
files changed: none
RULE 1 speed_km38-40.csv own median 20, 3 times that 60 m/yr; longest run 173 days, 282 date pairs, ['Landsat', 'Sentinel-1', 'Sentinel-2'], 2026-03-21 to 2026-09-10, median 311 m/yr OK
RULE 1 speed_km40-42.csv own median 58, 3 times that 174 m/yr; longest run 189 days, 253 date pairs, ['Landsat', 'Sentinel-1', 'Sentinel-2'], 2025-03-19 to 2025-09-24, median 362 m/yr OK
RULE 1 speed_km42-44.csv own median 73, 3 times that 219 m/yr; longest run 189 days, 247 date pairs, ['Landsat', 'Sentinel-1', 'Sentinel-2'], 2025-03-19 to 2025-09-24, median 583 m/yr OK
RULE 1 speed_km44-46.csv own median 77, 3 times that 231 m/yr; longest run 181 days, 206 date pairs, ['Landsat', 'Sentinel-1', 'Sentinel-2'], 2025-03-23 to 2025-09-20, median 727 m/yr OK
RULE 1 speed_km46-48.csv own median 84, 3 times that 252 m/yr; longest run 191 days, 253 date pairs, ['Landsat', 'Sentinel-1', 'Sentinel-2'], 2026-03-21 to 2026-09-28, median 2203 m/yr OK
RULE 1 speed_km48-50.csv own median 66, 3 times that 198 m/yr; longest run 229 days, 283 date pairs, ['Landsat', 'Sentinel-1', 'Sentinel-2'], 2026-01-24 to 2026-09-10, median 2428 m/yr OK
RULE 1 speed_km50-52.csv own median 44, 3 times that 132 m/yr; longest run 185 days, 175 date pairs, ['Landsat', 'Sentinel-2'], 2025-03-23 to 2025-09-24, median 498 m/yr OK
RULE 1 speed_km52-54.csv own median 14, 3 times that 42 m/yr; longest run 181 days, 275 date pairs, ['Landsat', 'Sentinel-1', 'Sentinel-2'], 2026-03-13 to 2026-09-10, median 2310 m/yr OK
RULE 1 speed_km54-56.csv own median 5, 3 times that 15 m/yr; longest run 191 days, 284 date pairs, ['Landsat', 'Sentinel-1', 'Sentinel-2'], 2026-03-21 to 2026-09-28, median 2295 m/yr OK
RULE 1 speed_km56-58.csv own median 3, 3 times that 9 m/yr; longest run 205 days, 253 date pairs, ['Landsat', 'Sentinel-1', 'Sentinel-2'], 2026-02-17 to 2026-09-10, median 2315 m/yr OK
RULE 2 sea level 2.6 m; ice edge moved out, m, by (track, beam): {(164, 2): 1800, (164, 3): 2100, (164, 4): 1000, (164, 5): 900, (164, 6): 500, (164, 7): 400, (325, 2): 300, (325, 3): 400, (325, 4): 1300, (325, 5): 1400, (606, 2): 700, (606, 3): 300, (767, 5): 100, (767, 6): 850, (767, 7): 850}
RULE 2 ice 500 to 1000 m behind the old edge: +60.1 m (4 passes after, 33 before)
RULE 2 ice 0 to 500 m behind the old edge: +75.8 m (4 passes after, 34 before)
RULE 2 median of 15 beams +850 m, smallest +100, largest +2100 OK
RULE 3 no retreat before: edge 2022 to June 2024 against 2019 to 2021, m, by (track, beam): {(164, 2): -100, (164, 3): -200, (164, 4): 1750, (164, 5): 1550, (606, 2): 100, (606, 3): 50, (767, 5): 100, (767, 6): 200, (767, 7): 200} OK
RULE 3 rise of the yearly speed (image pairs one year apart, begun in 2021 minus begun in 2019), m/yr, by shortest distance to the sea of 2021:
   0-1 km: median +1, largest +13 (6 kilometres on lines [1, 2, 3, 4, 5])
   1-2 km: median +12, largest +25 (8 kilometres on lines [1, 2, 3, 4, 5])
   2-3 km: median +22, largest +33 (7 kilometres on lines [1, 2, 3, 4, 5])
   3-4 km: median +24, largest +37 (6 kilometres on lines [1, 3, 4, 5])
   4-6 km: median +6, largest +23 (8 kilometres on lines [1, 2, 3, 5])
   6-20 km: median +6, largest +12 (2 kilometres on lines [1, 2])
RULE 3 the rise was larger inland (+24) than in the last km before the sea (+1) OK
PASS
```
