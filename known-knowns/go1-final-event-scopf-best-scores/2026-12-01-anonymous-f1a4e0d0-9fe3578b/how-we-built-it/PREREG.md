# PREREG (frozen Tue Dec  1 11:42:39 UTC 2026, before any Network_03 solution is scored by the official evaluator in this run)

Target: `go1-final-event-scopf-best-scores`, Network_03 scenarios (Division 1 `Network_03R-200` rows and Division 2 `Network_03O-200` rows of `C1_E4_scenario_results_20200106.xlsx`).

Criterion (verbatim, from `repo/bank/targets.json`):
"Solution files (solution1.txt and solution2.txt in the Challenge 1 format) for one scenario row of the 'Division 1' or 'Division 2' tab of https://data.openei.org/files/6153/C1_E4_scenario_results_20200106.xlsx whose data (case.raw, case.rop, case.con, case.inl) is in Challenge_1_Final_Event_Real-Time_Synthetic_Scenarios.zip (Division 1) or Challenge_1_Final_Event_Offline_Synthetic_Scenarios.zip (Division 2) on https://data.openei.org/submissions/6153, that the evaluator https://github.com/GOCompetition/Evaluation (evaluation.py) scores with zero hard-constraint infeasibility and an objective strictly lower than the row's 'best score' cell by more than 1e-6 * |best|. As a smoke test the verifier first runs the evaluator on the repository's examples/case2 (sol1.txt, sol2.txt), since no team solutions are published."

## Statistic and Official Checker
- Official evaluator: untouched `tools/GO1-Evaluation/evaluation.py` (git commit `6449d3c58616a49be1787726b308ef00f42e7b10`, `https://github.com/GOCompetition/Evaluation`), invoked with Python 3.12 (`venv-opf` site-packages, single NumPy 2 compatibility alias `np.float_ = np.float64` injected in the caller without modifying `evaluation.py`).
- Required smoke test (completed and saved before freezing, `baseline/case2_smoke.txt`): `examples/case2` (`sol1.txt`, `sol2.txt`) scores `obj = 87932692.73915075`, `cost = 4857.045947343127`, `penalty = 87927835.6932034`, `max_obj_viol = 1.75294113159`, `max_nonobj_viol = 0.0`, `infeas = 0`.
- Secondary independent checker: `go1.py` (from Run 56, written from `Challenge_1_Problem_Formulation.pdf`), required to agree with `evaluation.py` on objective to <= `1e-6` relative and on feasibility.
- Hard-constraint feasibility threshold: `evaluation.run(...)` must return `infeas == 0` (zero hard-constraint infeasibility) on BOTH the Real-Time (`Network_03R-200`) and Offline (`Network_03O-200`) files of the claimed scenario.

## Thresholds and Claim Selection Rule
- For every Network_03 scenario `s`, `bar(s) = min(D1_best(s), D2_best(s))` as extracted from freshly fetched `data/C1_E4_scenario_results_20200106.xlsx` (`baseline/net03_bars.txt`), because Real-Time and Offline files differ only in starting values.
- A scenario `s` qualifies as a full-win candidate (`solution_claim`) if and only if untouched `evaluation.py` returns:
  1. `infeas == 0` on both `Network_03R-200/scenario_s` and `Network_03O-200/scenario_s`, AND
  2. `obj < bar(s) - 1e-6 * abs(bar(s))` on both.
- Single-cell claim policy (`kit/RULES.md` rule 4): if multiple scenarios qualify, the primary claim packaged for the three-skeptic panel will be ONE scenario — specifically **Scenario 55** (the single cell with the largest margin in Run 56, `D2 best = 257225.282147072`, `D1 best = 259244.645883487`, threshold `< 257225.024921790`), using the lowest-objective feasible solution pair obtained across the lenses of this run (either Run 56's candidate if unimproved, or a strictly better solution found by this run's `optimizer`/`far-import` lenses).
- Partial win `p2` is not claimed in this run (single network only).

null_test: not needed because the claim is an explicit feasible solution pair (`solution1.txt`, `solution2.txt`) scored by a deterministic official evaluator (`GOCompetition/Evaluation/evaluation.py`) against a fixed published table value (`C1_E4_scenario_results_20200106.xlsx`); no statistical or search-over-noise claim is made.

Baseline (step 3c): not an empirical-score benchmark; the `examples/case2` smoke test (`baseline/case2_smoke.txt`) and the workbook slack-score reproduction (`evaluation.py` vs workbook `slack score` column) serve as the evaluator validation baseline. No competition team solutions are published.

Changing any rule above after scoring Network_03 solutions requires a new timestamped `PREREG.v2.md`.
