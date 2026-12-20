# Verify or regenerate A389690(27)

From a fresh writable copy, use a POSIX shell, Python 3.10 or later, and a C++17 compiler named `c++`. No dependencies, network access or prebuilt executables are needed.

```sh
sh verify-it-yourself/run_checks.sh
```

The last line is `PASS`. Both programs should report 67,108,864 sets, 1,590 nonempty bins, a maximum of 10,400 and one maximiser. [The complete transcript](verify-it-yourself/RECEIPTS.md) also shows the witness and the extra control. The check recomputes the counts from scratch. On a slower host the time limits may prevent verification. A timeout gives no result.

## Rebuild the file without reading the answer

Use the independent block reader

```sh
python3 -B how-we-built-it/rebuild.py window > window.txt
cmp window.txt object/A389690_27.txt
python3 -B how-we-built-it/rebuild.py replay > replay.txt
cmp replay.txt object/A389690_27.txt
```

Or replay the original driver with its 262,144-mask chunks. The wrapper makes a fresh temporary directory, compiles the selected source, provides the earlier comparison list and sets a new deadline. It runs the fixed controls and row 27. Progress goes to standard error. Each comparison must exit successfully with no output.

```sh
python3 -B how-we-built-it/replay_original.py window > original-window.txt
cmp original-window.txt object/A389690_27.txt
python3 -B how-we-built-it/replay_original.py replay > original-replay.txt
cmp original-replay.txt object/A389690_27.txt
```

[REPRODUCE.md](REPRODUCE.md) gives the other exact commands, including `--earlier` for historical maxima and selected histograms. It also covers all-mask agreement, repeated calls and a two-label swap that preserves frequencies. The [proof and state invariants](how-we-built-it/state-argument.md) explain why the finite recurrence suffices.

## Reading the evidence

The dated record contains the source URLs, exact observations, response metadata and page digests. Raw third-party pages remain outside this package. The panel reports describe independent runs in temporary review directories. Scratch paths in command transcripts refer to those original sessions. The reports are unchanged. Their linked public-source receipts are included. The copy at [claim/REPRODUCE.md](claim/REPRODUCE.md) preserves a relative link in the novelty report. Run the commands from this package root.
