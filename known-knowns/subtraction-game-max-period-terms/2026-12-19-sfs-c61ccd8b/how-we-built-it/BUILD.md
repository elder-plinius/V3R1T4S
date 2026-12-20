# Build and input conventions

From the package root

```sh
c++ -std=c++17 -O3 how-we-built-it/window.cpp -o window
c++ -std=c++17 -O3 how-we-built-it/replay.cpp -o replay
./window 3 0 4
./replay 3 0 4
```

Both should print

```text
3 0 4 4 6 0 1
2 1
4 1
5 1
6 1
```

For row 27 the lower mask ranges from 0 through 67108863. At each mask include move 27 and the moves numbered one more than its set bit positions. Each program accepts n, start and exclusive stop. The header gives n, start, stop, count, maximum, least maximizing lower mask and number attaining the maximum within that interval. Pairs after the header are period and count, sorted with no zero counts.

The search used 256 intervals of width 262144, retaining each result before starting the next. [Original driver](original/sweep.py), [interval reader](original/aggregate.py) and [reference](original/reference.py) are the files used. [The original-driver wrapper](replay_original.py) runs that search on this cell without needing the separate historical files from the private run. [The independent block reader](rebuild.py) can also verify the earlier rows using [the comparison list](earlier.txt). The [source record](../the-record-we-beat/RECORD.md) identifies the published values.

For an additional repeated-call check with the suffix index forced into one bucket, run

```sh
c++ -std=c++17 -O3 -DREPLAY_FORCE_COLLISIONS -DREPLAY_PORTABLE_MEX how-we-built-it/repeat.cpp -o force-repeat
./force-repeat
```

Expect `repeated and out-of-order calls PASS`. This test uses a few masks, including the dense and sparse endpoints. The full counts use the default build. See [the full instructions](../RUN_IT_YOURSELF.md).
