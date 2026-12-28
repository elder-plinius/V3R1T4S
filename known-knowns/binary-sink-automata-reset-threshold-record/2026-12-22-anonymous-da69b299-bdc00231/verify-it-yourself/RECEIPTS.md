# RECEIPTS: real output of `sh verify-it-yourself/run_checks.sh` from the package folder

Command (2026-12-22T17:30Z, native Windows, python 3.14, sh = git-bash):

```
$ sh verify-it-yourself/run_checks.sh
sink states: [11]
exact reset threshold (BFS over subsets): 99
witness length: 99 final set popcount: 1
bar ceil(n^2/4 + 2n - 9) = 98
PASS
$ echo $?
0
```

Negative control (done during the build, object restored afterwards; the
object's sha256 is bdc00231... in SHA256SUMS): changing one digit of b
(state 3: 10 -> 5) gave

```
exact reset threshold (BFS over subsets): 59
FAIL: rt does not strictly exceed the bar
FAIL
```

so the checker really reads the object.
