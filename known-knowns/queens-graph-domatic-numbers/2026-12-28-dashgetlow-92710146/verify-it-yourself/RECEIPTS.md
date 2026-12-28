# Local verification, 28 December 2026 UTC

All three commands in [the instructions](../RUN_IT_YOURSELF.md) were tested on clean copies of the object and verification sources. Each command header below begins with its program and first argument, followed by exit status, elapsed seconds and the captured output. Solver paths are omitted.

```text
['sh', 'verify-it-yourself/run_checks.sh'] 0 5.839829125 n=13 cap=7 distinct=288 two-left nodes=15333545
Covered 3718 square-label pairs. Team sizes and counts [(7, 8), (8, 13), (9, 1)]
Dominating sevens 288 marks 13 upper 22 attained 22
PASS
['python3', '-B'] 0 57.119820333 prefixes expected 1018963693 teams 288 marks 13 [0, 1, 12, 16, 22, 25, 40, 84, 118, 143, 156, 167, 168] hits Counter({1: 168, 2: 100, 3: 20})
board Counter({8: 13, 7: 8, 9: 1}) seven indices [27, 176, 96, 108, 42, 140, 270, 74]
required 15 marks at most 13 upper 22
PASS
A 23 UNSAT, saved and fresh proofs VERIFIED
B 23 UNSAT, saved and fresh proofs VERIFIED
A 4097 variables 81118 clauses checked, model equals exact 22 board
B 7610 variables 66058 clauses checked, model equals exact 22 board
PASS
['sh', 'how-we-built-it/rebuild.sh'] 0 9.731014958000003 n 13 k 0 visited 1 found 0
n 13 k 1 visited 37 found 0
n 13 k 2 visited 970 found 0
n 13 k 3 visited 21752 found 0
n 13 k 4 visited 447110 found 0
n 13 k 5 visited 8641973 found 0
n 13 k 6 visited 159969044 found 0
n 13 k 7 visited 288 found 288
74 [(8, 92, 16), (8, 92, 16), (8, 92, 16), (8, 92, 16), (6, 94, 16), (6, 94, 16), (6, 80, 14), (6, 80, 14), (6, 80, 14), (6, 80, 14), (6, 74, 16), (6, 74, 16)]
n 13 k 0 visited 1 found 0
n 13 k 1 visited 16 found 0
n 13 k 2 visited 196 found 0
n 13 k 3 visited 2444 found 0
n 13 k 4 visited 30261 found 0
n 13 k 5 visited 363795 found 0
n 13 k 6 visited 4478391 found 0
n 13 k 7 visited 54067128 found 0
n 13 k 8 visited 5164 found 5164
order 4 rows 366 Counter({4: 360, 2: 6}) degrees [26, 30, 40, 43, 46, 46, 49, 56]
no hit nodes 133 cap 100000
order 2 rows 1140 Counter({2: 1124, 1: 16}) degrees [62, 62, 69, 69, 73, 73, 98, 98]
found 794
PASS
```

The first corruption test moved the centre from team 21 to 20. This still meets the mathematical conditions because the centre was free in the construction. The final checker tests both domination and the indexed identity of the witness. Changing the centre triggers the identity test. Changing the top-left label from 0 to 1 fails domination. The first receipt above is the repeat of the updated checker.
