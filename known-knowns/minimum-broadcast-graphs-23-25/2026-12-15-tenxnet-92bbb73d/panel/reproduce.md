# Panel: reproduce

context: fresh general-purpose subagent, started with only this task description and read access to the package folder (writes limited to panel/ and a separate scratch folder); no access to the contributor's conversation

## Verdict

`object/bcast_n23_e33.json` is a simple graph on 23 labelled vertices with exactly 33 edges. Each of its 23
explicit schedules is a valid five-round telephone-model broadcast from its own source. An independent exhaustive
search on the edge list alone (schedules ignored) reaches the same conclusion. The package's own
`run_checks.sh` reproduces its documented output, and the sha256 matches INDEX.csv. I found no problem with
the object.

## Order of work

1. Read README.md, INDEX.csv, RUN_IT_YOURSELF.md, HOW_WE_FOUND_IT.md, the-record-we-beat/record.md and the
   object file, only to learn the format: `schedules[i]` is the list of 5 rounds for source i, and each round is a
   list of `[caller, callee]` pairs.
2. Wrote `panel/reproduce_check.py` (Python 3 standard library only) from the problem definition. I did this
   before opening anything in verify-it-yourself/ or the contributor's checkers in how-we-built-it/.
3. Ran my checker. Then I read and ran the package's verify-it-yourself/ code, compared the results and checked
   the sha256.

## What panel/reproduce_check.py does

- `check OBJECT`:
  - Strict JSON parsing: duplicate keys and NaN/Infinity are rejected, and every label must be a JSON integer
    (booleans and floats are rejected).
  - Graph: n = 23; labels in 0..22; no loops; no parallel edges in either orientation; exactly 33 edge entries
    and 33 distinct edges; declared rounds = 5.
  - Schedules: there must be one schedule per source 0..22. Schedule i is replayed starting with only vertex i
    informed, with at most 5 rounds. In each round, every pair must be an edge, the pairs must form a matching,
    and exactly one endpoint must be informed at the start of the round. Updates are applied together at the
    end of the round. All 23 vertices must be informed at the end.
  - Edge list alone: an exhaustive search for every source. It uses only sound pruning: the informed set at
    most doubles each round, distance to the informed set, dominance by monotonicity, and exact bipartite
    matching for the last round. Every schedule the search finds is re-checked by the replay above.
- `selftest OBJECT`: tests the search against a naive brute force and known results, then runs 17 corrupted
  variants and all 33 single-edge-deleted (32-edge) subgraphs.
- `crosscheck OBJECT`: a second, deliberately unpruned search. It builds every informed set reachable after 4
  rounds and decides round 5 with a separately written BFS matching. It is compared with the first search on
  the graph and on all 33 subgraphs.
- `pkgcompare PACKAGE --workdir DIR`: runs the package's two checkers on the same variants and subgraphs.
- `index INDEX.csv`: compares the sha256 of each listed file with the value in INDEX.csv.

## Commands and real output (run from the package folder, Python 3.13.18)

```
$ python3 -I panel/reproduce_check.py check object/bcast_n23_e33.json
object: object/bcast_n23_e33.json
sha256: 92bbb73dfdba575fe273b575f51164a35c5b926642b7d151881ed09e7381088b
graph: n=23, edge entries=33, required n=23 edges=33
degree sequence: 2^10 3^7 4^5 5^1; isolated vertices: none; connected: True; diameter: 4; radius: 3
extra top-level keys: none
explicit schedules valid: 23/23; every call written [informed, uninformed]: True
edge-list-only exhaustive search: 23/23 sources inform all within 5 rounds (3474 search states, 0.08s; witnesses re-verified by replay); failing: none
note: 4 rounds cannot suffice (2^4 = 16 < 23), so every source has broadcast time exactly 5
RESULT: PASS                                                        [exit 0]
```

Condensed below; the verbatim output is in `<scratch>/final_selftest.txt`.

```
$ python3 -I panel/reproduce_check.py selftest object/bcast_n23_e33.json --outdir <scratch>/variants
[1] random graphs (n=3..9, rounds 2..4): 7290 cases vs naive brute force, 0 disagreements
    known broadcast times (cycles C3..C13, paths P2..P12, K2..K17, stars): all correct
    Q3: 12/12 single-edge deletions leave a vertex unable to finish in 3 rounds (B(8)=12)
    Q4: 32/32 single-edge deletions leave a vertex unable to finish in 4 rounds (B(16)=32)
[2] the unmodified object must pass -> accepted (OK)
[3] 17/17 corrupted variants REJECTED, each for the intended reason, e.g.
    01 edge [0,1] deleted (claim still 33)        -> edge list has 32 entries, required 33
    02 source 0 round 1 [0,1] -> [0,3]            -> call [0, 3] is not an edge of the graph
    03 source 0 round 1 [0,1] -> [3,1]            -> call [3, 1] joins two uninformed vertices
    04 source 0 round 3 [1,4] -> [1,0]            -> call [1, 0] joins two informed vertices
    05 second call by vertex 0 in round 1         -> ... (not a matching)
    06 vertex informed in round 1 relays in round 1 -> ... (not a matching)
    07 a call moved to a sixth round              -> schedule lists 6 rounds, more than 5
    08 source 5 given source 4's schedule; 09 every source given source 0's -> joins two uninformed vertices
    10 missing schedule; 11 parallel edge; 12 loop; 13 label 23; 14 n=24;
    15 edge written [false,true]; 16 float labels; 17 duplicated "edges" key -> all rejected
[4] 32-edge subgraphs (each of the 33 single-edge deletions, claim set to 32 edges):
    explicit schedules rejected 33/33; the edge-list search finds 6 to 12 sources per subgraph
    that cannot finish in 5 rounds; every 32-edge subgraph fails: True
SELFTEST RESULT: PASS                                               [exit 0, about 7 s]
```

```
$ python3 -I panel/reproduce_check.py crosscheck object/bcast_n23_e33.json
layered procedure vs naive brute force on random small graphs: 7204 cases, 0 disagreements
  G (all 33 edges) failing sources: search none | layered none
  (33 lines G - {u,v}: identical failing-source lists from both methods)
compared 782 (graph, source) pairs: 0 disagreements; up to 66622 informed sets enumerated before the last round; 29.2s
CROSSCHECK RESULT: PASS                                             [exit 0]
```

```
$ sh verify-it-yourself/run_checks.sh
check_schedules: OK: simple graph, n=23, 33 edges, every source informs all vertices within 5 rounds
check_exhaustive: OK: every one of the 23 vertices informs all others within 5 rounds
PASS                                                                [exit 0, 0.12 s]
```

This is identical to the expected output in RUN_IT_YOURSELF.md and to RECEIPTS.md.

```
$ python3 -I panel/reproduce_check.py pkgcompare . --workdir <scratch>/pkgcompare
object: package check_schedules exit 0, check_exhaustive exit 0
variants rejected by this checker: all; accepted by the package's checkers: [15, 17]
32-edge subgraphs: package check_exhaustive failing-source sets identical to this checker's on 33/33
PKGCOMPARE RESULT: AGREE                                            [exit 0]
```

```
$ python3 -I panel/reproduce_check.py index INDEX.csv
object/bcast_n23_e33.json: INDEX.csv 92bbb73dfdba575fe273b575f51164a35c5b926642b7d151881ed09e7381088b, actual 92bbb73dfdba575fe273b575f51164a35c5b926642b7d151881ed09e7381088b -> MATCH
$ sha256sum object/bcast_n23_e33.json
92bbb73dfdba575fe273b575f51164a35c5b926642b7d151881ed09e7381088b  object/bcast_n23_e33.json
```

Extra rebuild check: I ran copies of how-we-built-it/build_schedules.py and check_witness.py in the scratch
folder, with `{n, edges}` only as input. They rebuilt 23 schedules (8 identical to the object's, 15 different).
`reproduce_check.py check` accepts the rebuilt file (RESULT: PASS).

`<scratch>` is (local scratch path)

## Comparison with the package

- On the object, my checker and both package checkers (check_schedules.py and check_exhaustive.py) all accept.
- On the 33 single-edge-deleted subgraphs, three separate exhaustive implementations return the same set of
  failing sources for every subgraph and every source: my pruned search, my unpruned layered search and the
  package's check_exhaustive.py.
- This also covers the package's negative controls in RECEIPTS.md (deleting edges 0, 10, 20 and 32), which I
  reproduced.

## Problems found

- None in the object.
- Two minor weaknesses in the package's checkers, which do not affect this object:
  - They accept variant 15 (an edge written `[false, true]`, which Python reads as {0,1}) and variant 17 (a
    JSON text with a duplicated "edges" key, where Python keeps the last value).
  - check_schedules.py does not check the type of call labels.
  - The real file contains only JSON integers and has no duplicate keys, which my strict loader confirms.
    So this does not change the verdict.
- Format note: the schedules have no explicit source field. Schedule i belongs to source i by its position,
  as documented in the README. My checker enforces this by starting schedule i with only vertex i informed.
- Not checked, because it is outside this role: the literature claims (best published upper bound 34, and the
  Lü-Zhang lower bound 33). Deleting any one edge breaks the graph, so it is edge-minimal. That is consistent
  with B(23) >= 33 but does not prove it.
- panel/criterion_check.py was not written by this reviewer and was neither read nor modified.

## Integrity of the package

I recorded the sha256 of all 24 package files outside panel/ before running any command, and again after all
runs. The two lists are identical, and no new files appeared outside panel/.

pass: true
