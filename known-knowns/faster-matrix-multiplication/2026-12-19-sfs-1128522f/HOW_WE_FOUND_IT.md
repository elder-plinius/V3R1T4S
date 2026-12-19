# How we found it

**contributor text, unverified**

The question was whether we could keep all 65 products and pay for one fewer addition in a 2 × 6 by 6 × 7 integer multiplication. Andrew I. Perminov’s [published program](https://github.com/dronperminov/FastMatrixMultiplication/blob/b764e5cabd3f215af00368b3f06a16319b82cae9/schemes/results/addition_reduced_ZT/2x6x7_m65_cr262_cn778_ZT_reduced.json) already shares many sums. Attempts to delete individual intermediates or change their order in the original factorisation gave no saving.

Changing a sign alters an entry by twice its value. Modulo four, terms containing two such changes vanish. This gives a linear test on the sign choices. After removing the familiar sign symmetries, two directions remained. We chose one changing 62 signs, then checked the full integer product. We added one column to another in the right factor and applied the inverse change to the output factor. With the seed’s original signs the corresponding direct move would create coefficients of magnitude two. The chosen signs preserve ternary coefficients.

The first successful schedule expressed 94 required or shared sums in a particular order. Seven used three operands and 87 used two, giving 101 additions. Another schedule used 82 sums on a related map. We reversed its circuit and changed the required outputs back. Starting with 128 intermediate directions, we added two new goals and dropped six values together. That left 124 operations in the transposed calculation. Reversing it cost 124 + 42 − 65 = 101. The final program includes those operations explicitly. Balancing single-use expressions kept every stored coefficient ternary.

Some exploratory tests were misleading. A signed integer shift misread a negative low digit in an experimental filter. We discarded its exclusions, corrected the digit extraction and retested it separately. Neither the builder nor the proof uses that filter. The [initial registration](how-we-built-it/PREREG.md) fixed this cell. A [prospective extension](how-we-built-it/PREREG.v2.md) allowed other formats after the early direct rewrites stalled. None contributed to this object. We stopped opening cases when a strict improvement appeared.

The final choice followed the registered order of reduced count, expanded count and then file digest. Fourteen distinct saved candidates tied on the first two values. Only the selected program is included. The [verification](RUN_IT_YOURSELF.md) checks it over the integers and the [reviewers](panel/gate.md) assessed the dated comparison.
