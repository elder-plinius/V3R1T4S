# Why the computation gives the least period

## From moves to a deterministic state

PROVED-HERE. Let n be the largest move. For a fixed subtraction set S define g(i) as the least nonnegative integer missing from the values g(i−d) for legal moves d in S with d ≤ i. At most |S| values are excluded, so each g(i) lies between 0 and |S|. The first n symbols come from legal predecessors only. From then on the complete ordered vector

    W(t) = (g(t), …, g(t+n−1))

determines its own successor. This finite deterministic sequence enters a cycle. A repeated full vector gives equal futures by induction. If the first repeated vector occurs at positions u and v with u < v, then the cycle length is v−u. A shorter return would have caused an earlier repeat. Its length is also the least eventual period of the symbols. A period of the vectors repeats their first components and an eventual period of the components repeats whole vectors sufficiently far along the cycle. The first repeated vector's earlier position is the least possible onset of that periodic tail.

## Two ways to find the cycle

PROVED-HERE. The window search stores g as a one-hot word. A missing predecessor contributes an all-zero word, distinct from the word 1 representing g=0. Each move d looks back at offset n−d from the oldest entry. The bitwise union of the selected words lists the excluded values. The lowest clear bit, isolated by `(~seen) & (seen + 1u)`, represents the next value. With n≤27 this fits in 32 bits. The doubled ring gives an ordered contiguous copy of the last n symbols wherever the ring starts.

The window program uses a cycle detector with successive blocks of lengths 1, 2, 4, and so on. Each anchor is compared in order with its subsequent states. A transient state cannot recur. The first return to a cycle state takes exactly the least cycle length. Eventually an anchor lies on the cycle and the block is at least as long as the cycle. The program checks the final symbol as a filter before comparing all n symbols. No output is accepted on the strength of the filter.

PROVED-HERE. The replay search instead sends each computed nimber forward to every position where it will be an option. The current slot is consumed and cleared before new events are sent. With positive moves of size at most 27, two distinct live heap positions never alias in the 32 slots. A slot therefore holds exactly the option set for the next heap when it is consumed. The next nimber is the index of its lowest clear bit.

Replay stores every complete state endpoint. Its suffix index routes the last at most 12 symbols into buckets. Equal windows necessarily have equal suffixes and land in the same bucket. The linked list preserves all earlier candidates for the current set. Every accepted match compares all n bytes. Collisions can cost time but cannot certify a false period. The generation changes for each call, including repeated masks, and resets the index on wrap. The first complete repeat gives the minimal return distance.

## From sets to counts

PROVED-HERE. The n−1 bits in the lower mask uniquely indicate moves 1 through n−1. Move n is mandatory. This bijection partitions the inputs by contiguous half-open mask intervals. The counts are summed only after checking interval endpoints, positivity, order and totals. Allocation failure, overflow and incomplete execution preclude acceptance.

NUMERICAL. The two complete searches at 27 used 256 intervals of 262,144 masks each. The standalone verifier uses 64 intervals of 1,048,576 instead. All 67,108,864 assignments also agreed by mask in the separate comparison. A deliberate exchange on the four-set example preserved the distribution while changing two individual answers. The witness check rejected every proper divisor of 10,400 as a period of the cycle. Any shorter period of that infinite repetition would imply a proper divisor period by taking the greatest common divisor with 10,400.

## Scope

The first maximiser at 26 from [draft #1515](https://github.com/elder-plinius/V3R1T4S/pull/1515) yields the displayed witness on adding 27. Its period stays the same. The other earlier maximiser has period 40 after the same addition. These edits alone give no upper bound, uniqueness or full distribution at 27. The contribution is limited to the exact missing cell. There is no claim about general growth, no improvement in length over the row at 26 and no proposed correction to an earlier row.
