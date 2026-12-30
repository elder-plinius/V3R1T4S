context: independent reproduction verifier (2026-12-30 clean-copy smcount3 dual-counter audit)

# Skeptic Reproduction Report: Stable Marriage Order-19 Profile

Independent reproduction and verification of the frozen preference profile `object/instance_n19.txt`:

1. **Preference Lists Verification**:
   - Parsed `object/instance_n19.txt` (unchanged SHA-256 `74dd73657f01b9ab73fabca46ed2d2835be4909b3d8bb8c06fdc6379a71af617`): verified that all 38 preference rows (19 men and 19 women) are strict complete permutations of `{1, ..., 19}`.
2. **Dual Counting Verification**:
   - Method 1 (Irving-Leather rotation poset closed-set DP): 128 rotations, 95,449 memoized states, exactly `642,696` stable matchings.
   - Method 2 (Gusfield breakmarriage lattice traversal): visited `642,696` matchings from Gale-Shapley man-optimal to woman-optimal, verifying zero blocking pairs on each.
   - Exact numerical agreement: `agree: yes` (`642,696 = 642,696`).
3. **Archived Auxiliary Instances (`how-we-built-it/`, not claimed as current records)**:
   - Re-verified archived instances: `n = 14` (`23,744`), `n = 18` (`530,528`), and `n = 22` (`12,277,568`), all passing permutation and dual counting checks with exact agreement.

pass: true
