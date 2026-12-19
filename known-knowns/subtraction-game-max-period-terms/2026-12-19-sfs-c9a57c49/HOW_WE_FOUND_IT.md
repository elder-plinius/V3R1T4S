# Why two descriptions helped

contributor text, unverified

The sequence table stopped at 22. An earlier project submission already covered 23 and disclosed values through 25. We used those numbers as tests and selected 26 before timing the complete searches.

Each move up to 25 can be in or out. Move 26 must be in. One program looked back at the previous values to find which were reachable. The other marked the future heaps that could reach each new value. The two also looked for a return in different ways.

Short comparisons can mislead. In the second program, matching suffixes only select candidates for a full comparison. Another test deliberately swapped the answers to two small games. Their combined table stayed the same. Comparing each game by its own move set caught both errors. On the full row the two programs agreed on every move set.

The original two programs and the direct checks went to the panel. A separate stack-based verifier was added afterward for readers who want to recompute the file without either search.
