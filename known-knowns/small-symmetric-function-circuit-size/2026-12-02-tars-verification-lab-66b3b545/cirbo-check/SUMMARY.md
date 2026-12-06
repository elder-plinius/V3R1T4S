# Cirbo v1.1.0 minimisation pipeline on MAJ_13 (audit point 5)

Installed from PyPI: `pip install cirbo==1.1.0` into a fresh virtual environment (installed on the first try; the wheel was
unpacked from the PyPI release, not built from the git tree). The pipeline used is `cirbo.minimization.minimize_subcircuits(circuit, 'XAIG', ...)`
(cut enumeration with mockturtle, don't-care evaluation, SAT resynthesis of subcircuits) wrapped by `cleanup(..., use_heavy=True)`
before and after each call, which is the tutorial `sat_based_minimization.py` pipeline. The optional ABC mutations (`ABCHeavyMutation`) need
a build with the abc_wrapper extension; they were not available in the PyPI wheel and were not run.

Command (from the package root, inside the venv; 7 processes, 20 minutes planned each, started at about 21:31 Europe/Zurich):

    python3 cirbo-check/cirbo_min.py START.ckt SEED 20 OUT.ckt

`cirbo_min.py` loads a circuit_improvement `.ckt` file into a Cirbo `Circuit` (tt 0001 = AND, 0010 = GT, 0110 = XOR, 0111 = OR),
checks it on all 8192 inputs, then repeats `minimize_subcircuits` with random parameters
(max_subcircuit_size 6-10, cut_size 4-6, cut_limit 10-50, solver_time_limit_sec 5-30) and re-checks every result on all 8192 inputs before accepting it.

Starts: published/maj13_size46.ckt (46, three seeds), how-we-built-it/maj13_42_from_restriction.ckt (42, three seeds),
object/maj13_size40.ckt (40, one seed). Results per log:

| log | start size | accepted-or-checked iterations | iterations that raised an error | wrong circuits | best size | clean END line | process crash text in log |
|---|---|---|---|---|---|---|---|
| log_from40_s1.txt | 40 | 11 | 1 | 0 | 40 | no (cut off at the wall-time limit) | yes |
| log_from42_s1.txt | 42 | 17 | 6 | 0 | 41 | no (cut off at the wall-time limit) | no |
| log_from42_s2.txt | 42 | 8 | 3 | 0 | 41 | no (cut off at the wall-time limit) | no |
| log_from42_s3.txt | 42 | 7 | 3 | 0 | 41 | no (cut off at the wall-time limit) | no |
| log_from46_s1.txt | 46 | 13 | 4 | 0 | 46 | no (cut off at the wall-time limit) | no |
| log_from46_s2.txt | 46 | 4 | 3 | 0 | 46 | yes | no |
| log_from46_s3.txt | 46 | 3 | 2 | 0 | 46 | no (cut off at the wall-time limit) | no |

Best size reached by Cirbo v1.1.0 in this attempt from a start above 40 gates: **41 gates** (from the 42-gate start; best per start size: start 46 -> 46, start 42 -> 41, start 40 -> 40). It did not improve the published 46-gate circuit, and it did not improve the 40-gate object. All accepted circuits were verified correct on 8192/8192 inputs.

Honest notes:
- All 22 iterations that raised KeyError/IndexError inside the library used cut_limit = 50 (only 4 iterations with cut_limit 50 ran through); those iterations are
  listed as errors and were skipped. One process (from40) printed `free(): invalid pointer` from native code, and six of the seven processes were stuck inside one `minimize_subcircuits` call at the wall-time limit and were stopped by hand
  (kill, then kill -9; a NOTE line was appended to each such log). Nothing was retried with other tools.
- This is a bounded attempt (about 20 minutes on 7 cores), not the full IWLS-scale metaheuristic of the Cirbo paper (which starts from the SUM + SAT hybrid
  and uses ABC). It shows that the current public minimisation pipeline, run for a short time, does not get below 40 on MAJ_13; it does not prove that no
  smaller circuit exists.
