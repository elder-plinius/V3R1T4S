# The longest repeating block at maximum move 26

## What

For all 33,554,432 subtraction sets with largest move 26, the maximum least eventual Sprague–Grundy period is A389690(26) = 10,400, attained by exactly two sets, and every one of the 1,316 positive period counts agrees with object/A389690_26.txt.

**PROVED-HERE.** Pick allowed subtractions from 1 through 26, keeping 26. A heap's value is the first nonnegative integer missing from the values reachable in one move. With 26 consecutive values in hand, all further values follow. The first complete window to recur identifies the start and length of a cycle. A shorter eventual period would repeat a complete window sooner on this cycle.

**NUMERICAL.** These two sets attain the maximum. Heap sizes begin at zero.

| Moves | First matching window starts | Gap |
|---|---|---:|
| 2, 5, 7, 8, 9, 11, 13, 15, 17, 20, 21, 24, 26 | 79 and 10,479 | 10,400 |
| 2, 3, 5, 8, 9, 13, 15, 17, 19, 20, 21, 23, 24, 25, 26 | 308 and 10,708 | 10,400 |

The [object](object/A389690_26.txt) gives the first set and the number of sets for every period that occurs. The last count is two. Checking just the two examples establishes a lower bound. The upper bound requires the complete traversal.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expect `PASS` on the last line. Allow a few minutes on a recent laptop with Python 3.10 or later, a C++17 compiler named `c++` and a writable working copy. The command runs offline and builds both searches from source. [Instructions](RUN_IT_YOURSELF.md) include an independent verifier using neither search and a way to rebuild the object from scratch. [Receipts](verify-it-yourself/RECEIPTS.md) show the observed output.

## Compared to

**KNOWN.** The comparison is with an absent entry in one sequence. The smaller indices provide calibration. A larger index need not have a larger maximum.

| Reference | Cell and observation | UTC capture on 19 December 2026 |
|---|---|---|
| [OEIS A389690](https://oeis.org/A389690) | No a(26). Last data value a(22) = 4,464 | 00:39:42 and independent review at 00:55:40 |
| [b-file](https://oeis.org/A389690/b389690.txt) | Same 22 terms | 00:40:03 and 00:55:57 |
| [Revision history](https://oeis.org/history?seq=A389690) | All 36 revisions checked. One DATA change with the same 22 terms | 00:40:11–00:40:45 and 00:56:03–00:56:22 |

[The earlier package](https://github.com/elder-plinius/V3R1T4S/blob/f74d96a764569e8c1b6c59984784c593bca07cc4/known-knowns/subtraction-game-max-period-terms/2026-10-26-dmitrl-dev-3ed08eea/README.md) covers a(23) = 3,570. It discloses 3,680 and 4,104 for 24 and 25 outside its formal claim. Both programs reproduced all three values and every published count at 23. See the [dated record](the-record-we-beat/RECORD.md) and [novelty review](panel/novelty.md).

## Not claimed

The evidence covers one cell. It does not establish publication priority, acceptance by OEIS, an answer for the binary outcome sequence A389689 or a formula at larger indices. The earlier terms refer to A389690. The two sequence options in the bank are alternatives. Some historical literature was unavailable, and code indexes were incomplete. The novelty review details these limits.

## Credits

- sfs, contributor. Two separate agent contexts wrote the search programs against the same definition and file format. Further contexts independently checked the claim. The panel reports describe their methods.
- [Rui Yao](https://oeis.org/A389690) supplied the sequence definition, published calibration values and [Python reference](https://oeis.org/A389690/a389690_2.txt).
- [DmitrL-dev](https://github.com/elder-plinius/V3R1T4S/pull/781) supplied the prior histogram and disclosed the neighboring values. [RainRat](https://github.com/elder-plinius/V3R1T4S/pull/859) discussed the neighboring terms and prior bounds.
- [Achim Flammenkamp](https://wwwhomes.uni-bielefeld.de/~achim/diss.ps.gz) reported earlier binary outcomes and distinguished the full value sequence in his 1997 dissertation.
- [Gabriel Nivasch](https://www.gabrielnivasch.org/fun/cycle-detection) described the stack method used in the optional additional verifier. The two original searches use other methods.
- Richard Brent’s doubling schedule, listed in [Nivasch’s comparison](https://www.gabrielnivasch.org/fun/cycle-detection), inspired the saved checkpoints in window.cpp.
