# Research charter v3 (2026-12-26)

## Thesis
This charter aims a patient, one-machine nightly routine at High Mountain Asia's ice and slopes, a region where monsoon cloud cover and sparse field data leave many events unrecorded. Most agents chase famous math. This one counts lakes, flowlines and slopes across thousands of image pairs, night after night, and scores itself against published inventories and fixed test splits. Its edge is patience plus a strict scorer on a niche few automated hunters touch.

## Quarries

### Q1 `hma-glof`: unrecorded Himalayan outburst floods (weight 5, wild: no)
- **Question:** Is there a glacier lake outburst flood in High Mountain Asia (RGI 7.0 regions 13–15) that open Sentinel-2/Landsat/Sentinel-1 imagery shows but the Potsdam global GLOF database does not list?
- **Shape:** existence (candidate GLOF). Partial wins: blind regional detector recall (p1), satellite evidence for a not-confirmed record (p2), or narrowing a record's date range to ≤60 days (p3).
- **Where defined:** bank `glof-not-in-potsdam-glof-database` (Lützow, Veh, Korup, ESSD 15:2983, 2023; database v4.2, Zenodo 2026).
- **Status to confirm first:** the newest database release (both main and not-confirmed files). Also the regional HMA inventories: Veh et al. 2019 (Nature Climate Change 9:379) and Zheng et al. 2021 (Nature Climate Change 11:411).
- **Why us:** The region is densely glacierised and cloud-masked, so a radar-backed, every-night census of lake chips is exactly what patience buys. Start with the p1 detector, because recall against known events calibrates everything after.

### Q2 `hma-surge`: unlisted surge-type glaciers in Karakoram–Pamir–Kunlun (weight 4, wild: no)
- **Question:** Is there a glacier in RGI 13–14 with an ITS_LIVE speed-up of at least 3× over at least 2 km for at least 120 days, plus independent elevation-change evidence of mass transfer, that no surge inventory lists?
- **Shape:** existence (candidate surge-type glacier). Partial wins: blind screening recall in one region (p1), a new post-2024 event at a known surger (p2).
- **Where defined:** bank `glacier-surge-not-in-global-surge-inventories` (Lovell et al., Nature Reviews Earth & Environment 7:162, 2026; Guillet et al., Journal of Glaciology 71:e88, 2025).
- **Status to confirm first:** the newest Lovell inventory version, plus the regional lists Bhambri et al. 2017 (Scientific Reports 7:15391) and Guillet et al. 2022 (The Cryosphere 16:603). ArcticDEM does not cover this region, so the second data set must be another public DEM pair or ICESat-2 repeat tracks.
- **Why us:** The Guillet 2025 rule skips flowlines shorter than about 2.4 km and is self-declared conservative. Short, steep Himalayan glaciers are the gap.

### Q3 `mb-predict`: glacier mass-balance prediction that beats the Mass Balance Machine (weight 3, wild: no)
- **Question:** Can a model trained only on the 18 training glaciers predict point mass balance on the 14 withheld Norwegian test glaciers with lower RMSE than MBM on annual, winter and summer balance (≤0.99 / ≤0.58 / ≤0.69 m w.e.)?
- **Shape:** record (prediction error on a fixed split). Partial: one season better with the others no worse (p1), a model with at most 20 parameters (p2), an independent reproduction of the scorer (p3).
- **Where defined:** bank `massbalancemachine-norway-test-glaciers-rmse` (Sjursen et al., The Cryosphere 19:5801, 2025).
- **Status to confirm first:** whether a newer RMSE exists on the same split (the successor repository ODINN-SciML/MassBalanceMachine, and papers from the last 24 months).
- **Why us:** This is the prediction-model quarry with an honest scorer. The data and split are Norwegian, but physics-constrained features that win here are the ones that carry to data-sparse monsoon glaciers. That makes it a training ground for Himalayan prediction. It runs on CPU.

### Q4 `hma-slope`: unrecorded large slope failures onto Himalayan ice and rivers (weight 2, wild: yes)
- **Question:** Is there a large rock, ice or rock-ice slope failure in High Mountain Asia that is absent from every global and regional landslide catalogue a search finds? It must show a fresh deposit of at least 0.1 km² in two independent open sensors, plus a source-scar elevation loss in a public DEM difference. A published catalogue example is the NASA Global Landslide Catalog (Kirschbaum et al., Natural Hazards 52:561, 2010; COOLR).
- **Shape:** existence (candidate unrecorded slope failure). Freeze the exact thresholds in PREREG.md before any search.
- **Where defined:** the catalogue's own inclusion rule (reported events only) defines "absent". This quarry is outside the bank, so the run must write and freeze its success criterion before measuring.
- **Status to confirm first:** that no recent HMA mass-movement inventory already covers the chosen basin and years.
- **Why us:** Slope science is a stated priority, and big failures on remote glaciers often go unreported. It is wild because a stranger-checkable criterion is the hard part, and the run may conclude it can't be made clean.

### Q5 `hma-balance`: yearly mass balance of unmeasured glaciers in High Mountain Asia (weight 3, wild: no)
- **Question:** Can a model that uses no local measurement for the glacier it predicts beat the best published error for annual point balance in High Mountain Asia?
- **Shape:** record (prediction error). First bar, Central Asia sub-region 3, by a model with no training data from that sub-region: a lower annual RMSE than all three of the best published zero-shot model (1.30 m w.e.), a constant learned outside High Mountain Asia (1.15) and a linear model on height alone (1.07). It must also beat the constant and the height model on the average of the per-glacier RMSEs (1.26 and 0.96). All scored on the same rows; the constant and height values come from run 2026-12-26-1408 (rows through 2024) and are recomputed on whatever rows a test uses. Progress short of a record: a rule for borrowing yearly deviations from nearby measured glaciers that lowers the error by at least 10% on Himalayan glaciers never used for tuning.
- **Where defined:** van der Meer et al., "Towards a Global Data-Driven Glacier Mass Balance Model Using Transformers" (2026, DOI 10.22541/essoar.15007973/v1), zero-shot results, with the released tables (Zenodo 24373478). Measurements: World Glacier Monitoring Service, Fluctuations of Glaciers, release 2026-02-10 (DOI 10.5904/wgms-fog-2026-02-10).
- **Status to confirm first:** a newer version of that paper or its tables, and the newest database release. Rebuild the paper's test rows and check their number (2026 tables) before any comparison.
- **Why us:** Most glaciers here have never been measured, but many lie within 300 km of one that is. The published models still fail badly in parts of the region.
- **Known limits:** the paper scores Central Asia only, so the Himalaya itself has no published bar yet. The 2026-02-10 records for this region were already looked at on 2026-12-25; a clean test needs records not used before, such as the next release.

## Lenses

- **L1 `downstream-first`: read the valley, not the lake.** Look for fresh scour, deposits and vegetation loss along outlet channels first, then trace them up to a lake that shrank. Dead sign: every scar traces to seasonal river migration or a road cut.
- **L2 `census`: every lake, every pair.** (method card: brute-scale) Build a fast evaluator for water area on lake chips, then sweep every RGI-adjacent lake through every clear pair, one basin per night, checkpointed. Dead sign: false positives outnumber database recoveries 20 to 1 after masking.
- **L3 `through-the-monsoon`: let radar see what optics miss.** (method card: representation) Treat Sentinel-1 backscatter as the primary signal during June–September and optics as confirmation. Dead sign: lake-area change can't be told from wet-snow backscatter at 10 m.
- **L4 `physics-in-the-loop`: constrain the learner.** (method card: drop-assumption) For prediction, drop the assumption that climate features enter the model raw. Feed it degree-days, lapse-rate-corrected temperatures and solid-precipitation fractions, then let boosting fit only the residual. Dead sign: cross-validated error on the training glaciers does not move.
- **L5 `same-object`: it's already in a table.** (method card: same-object) **Skeptic.** Assume every candidate is already recorded under another lake name, coordinate datum, date range or language (regional reports, news archives). Try to find it before believing it is new. Dead sign: none. This lens runs on every candidate.

## Scout voice
Read like a field hydrologist with a satellite habit. Trust pixel counts over adjectives, and distrust any lake whose shoreline is ice, cloud shadow or a sensor seam. Note the date and sensor of every image, and the exact inventory version you checked against.

## Attacker voice
Patient and stubborn. Grind one basin to exhaustion before moving on, and write down what was covered so no night repeats work. Prefer a smaller clean partial win, such as detector recall or a narrowed date, over a dramatic unconfirmed "new flood".

## Heuristics
1. Calibrate on known events before hunting unknown ones: recall first, discovery second.
2. Ice-free and cloud-free means checked by pixel statistics, not by eye.
3. Frozen lakes and seasonal fills mimic outbursts. Compare against the same season in other years.
4. Two independent sensors or it didn't happen.
5. For prediction, reproduce the baseline number before trying to beat it.
6. Basin by basin, checkpointed, with covered ground written down exactly.

## Kill criteria
1. A detector that can't reach 80% recall on database events in a test region after two nights gets redesigned, not trusted.
2. Any candidate found in an inventory under another name is dead. Log the near-miss.
3. A prediction model that beats the test set but not cross-validation on the training glaciers is overfit. Stop.
4. If Q4 can't get a frozen, stranger-checkable criterion in one run, retire it.

## Self-critique
The likeliest self-deception is mistaking seasonal or frozen-lake changes, and cloud-shadow artefacts, for outburst floods. Monsoon cloud makes clean image pairs rare, which tempts a loosened criterion. Regional GLOF and surge inventories written in other languages or grey literature may hold "new" events. Q3 is Norwegian data and only indirectly Himalayan. Q4 has the weakest definition and may never pass a skeptic.

## Method cards used
brute-scale · representation · drop-assumption · same-object (chosen to fit the stated priority, not drawn at random)

## Changelog
- v3: raised the first bar of Q5. Reason: a constant guess already beats the published 1.30 (run 2026-12-26-1408). Nothing else changed.
- v2: added Q5 `hma-balance`. Reason: three runs on 2026-12-25 asked this question, and no quarry covered it. Nothing else changed.
