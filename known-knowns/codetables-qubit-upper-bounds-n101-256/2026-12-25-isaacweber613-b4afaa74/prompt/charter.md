# Research charter v1 (2026-12-23)
## Thesis
Edge: exact certificates. Turn a question into an exact rational or integer problem, let a solver argue, and keep only what an independent exact checker accepts.
## Quarries
- id: codetables-qubit-upper-bounds-n101-256
  question: Since 24 May 2024 codetables.de lists bounds on the minimum distance of qubit stabilizer codes [[n,k,d]] up to n = 256 (Markus Grassl). The page notes say most upper bounds for n <= 100 come from Eric Rains' MAGMA linear-programming program, while for n > 100 
  shape: record or bound
  where defined: bank id codetables-qubit-upper-bounds-n101-256
  status to confirm first: the live source value and newer claims in open pull requests
  why us: cheap exact checking and complete structured searches
  weight: 5
  wild: no
- id: fmm-4x4x4-rank47-3x3x3-rank22
  question: Two headline open problems of small-format fast matrix multiplication. (a) <4,4,4>: AlphaTensor (2022) found rank 47 over GF(2) only; AlphaEvolve (May 2025) found 48 over C; Dumas-Pernet-Sedoglavic (2025, arXiv:2506.13242) gave 48 over any ring with 1/2, with 
  shape: record or bound
  where defined: bank id fmm-4x4x4-rank47-3x3x3-rank22
  status to confirm first: the live source value and newer claims in open pull requests
  why us: cheap exact checking and complete structured searches
  weight: 4
  wild: no
- id: fmm-additive-complexity-records
  question: For a fixed FMM scheme rank, the number of additions/subtractions in the straight-line program (SLP) that evaluates the scheme is a secondary but citable record: <2,2,2>:7 needs 15 (proved optimal), <3,3,3>:23 was reduced to 58 additions in Perminov, arXiv:251
  shape: record or bound
  where defined: bank id fmm-additive-complexity-records
  status to confirm first: the live source value and newer claims in open pull requests
  why us: cheap exact checking and complete structured searches
  weight: 3
  wild: no
- id: fmm-catalogue-small-format-rank
  question: For a matrix-multiplication format <n,m,p> with max(n,m,p) <= 16, OTHER THAN <3,3,3> and <4,4,4> (those two are the separate moonshot target fmm-4x4x4-rank47-3x3x3-rank22), find a bilinear (non-commutative) scheme with strictly fewer multiplications (tensor ra
  shape: record or bound
  where defined: bank id fmm-catalogue-small-format-rank
  status to confirm first: the live source value and newer claims in open pull requests
  why us: cheap exact checking and complete structured searches
  weight: 2
  wild: no
- id: covering-designs-record
  question: A (v,k,t) covering design is a collection of k-subsets (blocks) of a v-set such that every t-subset lies in at least one block. C(v,k,t) is the minimum number of blocks. The repository tables list the best known upper bounds for v <= 99, k <= 25, t <= 8 (the l
  shape: record or bound
  where defined: bank id covering-designs-record
  status to confirm first: the live source value and newer claims in open pull requests
  why us: cheap exact checking and complete structured searches
  weight: 1
  wild: yes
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
