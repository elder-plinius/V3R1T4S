# Search replay

From the package directory, install the requirements with
`python3 -m pip install -r how-we-built-it/requirements.txt` in a Python environment,
then run `bash how-we-built-it/replay.sh`. The native build uses GCC or a compatible
compiler and OpenMP. The shared table requires approximately 99 GiB
of RAM plus worker and solver overhead. The seed is `work/hq-batch/batch-20261213-YHyKb1/27-6-9/start.txt`.

HyperQueue job 25 used 20 workers, seed range 3131 through 3150,
and a six-hour wall-clock search before CP-SAT repair. Its source revision was
`6aa1a58fc75e96777fbe3fffd22fa586cf692aed`. The elapsed time was 22588.443
seconds on the recorded host. A time-limited replay can produce a different code.
The archived result can be checked independently without rerunning the search.

The manifest and log retain the recorded commands. Local workspace paths were
replaced with `[workspace]`, and native binaries are rebuilt from the source snapshots.
