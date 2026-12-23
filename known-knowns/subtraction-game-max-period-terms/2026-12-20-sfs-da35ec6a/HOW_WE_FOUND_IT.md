# How we built the calculation

contributor text, unverified

The task was to find the largest eventual period at a fixed largest move. We started with small known terms and checked the distinction between losing positions and full game values. A previous study left an independent reviewer without enough evidence to trace the whole calculation. We kept that decision and tried a different cell with a new evidence format.

Two programs traversed the same list of games in order. A swap of two different labels can leave a histogram unchanged, so we compared the entire ordered output too. We kept a count table for each block and a digest binding that block's endpoints to its labels. A third program worked one game value at a time and regenerated the ordered records in a clean copy. We moved a count from one nonmaximal bin to another to test the final comparison. The total and maximum stayed fixed. The verifier rejected the change.
