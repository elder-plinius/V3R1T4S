# Gate — run 2026-11-27-1739, target orientable-sequences-binary-n17-and-kary

status: CONFIRMED_PARTIAL

confirmed_scope: "Two independent checkers (claim/orientable_checker.py, the bank's method, and claim/verify2.py, a distinct window-based implementation) confirm that each of the 9 sequences in object/kary_records.jsonl is a valid orientable sequence OS_k(n) of the declared period over the declared alphabet (every cyclic length-n window distinct, no window equal to the reversal of any window), that the reproduce-panel's independent checker agrees on all 9 cells, and that every period lies strictly inside the success interval (best_known, upper_bound] of Table 7 of arXiv:2507.02526 with best known values as corrected from Table 4 of arXiv:2603.18646v2 by the novelty panel: (4,4) 106 in (88,112] proven optimal by ILP dual bound, (3,6) 309 in (303,315] proven optimal, (3,8) 3030 in (3006,3096] proven optimal, (5,5) 1430 in (1420,1450] proven optimal, (4,5) 441 in (404,452], (6,4) 562 in (552,612], (4,6) 1825 in (1744,1958], (6,5) 3602 in (3546,3684], (8,4) 1952 in (1872,1984]; calibrations (3,4)=30 and (2,6)=16 reproduced and a de Bruijn sequence rejected by the checkers."

Scope type: partial win p2 of the bank entry (k-ary orientable sequence records). The
full-win branch (binary n = 17..20) is not claimed.

Panel (all fresh skeptic sessions, reports in this folder):
- reproduce.md — pass: true; third independent checker, zero discrepancies, 170
  single-letter mutations all rejected.
- novelty.md — first verdict pass: false on the draft claim (5 transcription errors,
  (3,7) 954 not a record); after the corrections were applied it re-verified the
  corrected claim: pass: true. The corrections are part of this package.
- criterion.md — pass: true; criterion text, per-cell openness, bars (its own
  extraction of both tables) and sequences (its own calibrated checker) all verified;
  10 CSV transcription fixes in the auxiliary column best_2507T7 applied after the
  verdict, none material to any claimed cell.
- model.md — pass: true, no blocking defect; ILP-model equivalence with Definition 1.2
  confirmed, adversarial tests passed; two latent defects it found were fixed in the
  shipped claim/verify2.py and how-we-built-it/solver.py.

Object: outbox/2026-11-29-cybertuz-bd776fd8/object/kary_records.jsonl,
sha256 bd776fd816687bea887521049840102c3cedd7ff155c246a10154b962372322f.

Outcome of the gate: the run's claim is downgraded from the draft's 10 cells to the 9
above; (3,7) is withdrawn and is documented as a reproduced published optimum, not a
record. No cell of the full criterion is closed.

Corrections made after this gate was issued are documented in CORRECTIONS.md at the
package root; this file is otherwise exactly as it stood at gate time.
