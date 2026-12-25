# Verify
From this folder: `sh verify-it-yourself/run_checks.sh` (last line PASS). verify-it-yourself/RECEIPTS.md holds a real run.

One row by hand (the columns of verify-it-yourself/expected.txt are: hash, object sha256, instance sha256, source, our cost, best_known_cost):

    python3 verify-it-yourself/fetch.py HASH HASH.wcnf.xz SOURCE
    python3 verify-it-yourself/verify.py HASH.wcnf.xz object/HASH.sol.xz OUR_COST BEST_KNOWN_COST

The second command prints the clause counts and the cost, then PASS. Identity of a file: `pip install gbdc`, then
`python3 -c "import gbdc; print(gbdc.wcnfhash('HASH.wcnf.xz'))"` prints the hash.
An object is one line: `v`, a space, then one signed literal per variable (positive = true; xz-compressed).

# Rebuild
how-we-built-it/ holds the search code, COMMANDS.md and the evidence scripts (check_bound.py, width_test.py with their logs). The searches use time limits and random seeds, so a new run may end at a different cost.
