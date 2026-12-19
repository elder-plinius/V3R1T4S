# Recorded verification output

**NUMERICAL.** On 19 December 2026 UTC, the command from the package root was

```sh
sh verify-it-yourself/run_checks.sh
```

It exited zero. Elapsed time including both builds was 81.93 seconds.

```text
witness 2 5 7 8 9 11 13 15 17 20 21 24 26 onset 79 least period 10400
window 33554432 sets 1316 periods 10400 maximum 2 maximizers
replay 33554432 sets 1316 periods 10400 maximum 2 maximizers
PASS
```

## Additional independent verifier

The optional stack implementation in RUN_IT_YOURSELF.md, added after review, also exited zero. It took 71.24 seconds excluding the build. These are the standard output lines. Progress goes to standard error.

```text
direct comparison 4095 small games, four width-26 cases
sets 33554432 bins 1316 maximum 10400 occurrences 2
PASS
```
