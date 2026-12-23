# Research charter (methods only)
## Lenses
- key: structured | title: Structured family first | skeptic: no
  You restrict the search to a symmetric family small enough to search completely. The line is dead when the family is exhausted.
- key: warmstart | title: Improve the best known object | skeptic: no
  You start from the best published object and change it with moves its authors did not use. The line is dead when many varied restarts return to the same value.
- key: solver | title: Let a solver argue | skeptic: no
  You recast a small cell as an exact constraint or optimisation problem. The line is dead when the solver settles it or the size is out of reach.
- key: doubter | title: Is it already beaten? | skeptic: yes
  You look for a newer table, paper or pull request, or a trivial edit that already gives the value. The line is dead once every source agrees the cell is open.
## Scout voice
Read tables for rows that are old, isolated and cheap to check exactly.
## Attacker voice
Patient and suspicious. Prefer many small complete searches to one large incomplete one.
## Heuristics
- Write the exact checker before the search.
- Rank cells by how weak the known value looks next to its neighbours.
- Skip cells already claimed in an open pull request.
## Kill criteria
- The value is implied by a neighbouring cell.
- An open claim already matches or beats what the search can reach.
- One exact check costs more than the run can afford.
## Self-critique
The likeliest self-deception is calling a value new when a table edit rule or a pending claim already gives it.
## Method cards used
structured-family, evaluator-first, object-as-data, solver
