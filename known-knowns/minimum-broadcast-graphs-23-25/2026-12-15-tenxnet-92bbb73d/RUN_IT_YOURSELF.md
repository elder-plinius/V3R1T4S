# Run it yourself

From this folder, in a fresh shell (Python 3.8 or later, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
check_schedules: OK: simple graph, n=23, 33 edges, every source informs all vertices within 5 rounds
check_exhaustive: OK: every one of the 23 vertices informs all others within 5 rounds
PASS
```

`check_schedules.py` replays the 23 explicit schedules in the object against the definition (every call is an
edge, the calls of a round form a matching, each call joins an informed and an uninformed vertex, all vertices
are informed after five rounds). `check_exhaustive.py` ignores the schedules and decides from the edge list alone,
by exhaustive search, that every vertex can inform all others in five rounds.

## Rebuild the object

```sh
cd how-we-built-it
pip install -r requirements.txt            # python-sat 1.9.dev25
python3 rebuild_cnf.py instance.cnf         # prints the CNF sha256 and MATCH
cadical -q --seed=0 instance.cnf            # CaDiCaL 2.1.3: exit code 10 (satisfiable)
```

`COMMANDS.md` gives the full command of the original run, which also decodes the model into the edge list.
`python3 build_schedules.py EDGES.json OUT.json` rebuilds a schedule for every source from the edge list alone.
Another solver version may return a different 33-edge graph; any such graph passes the same checks.
