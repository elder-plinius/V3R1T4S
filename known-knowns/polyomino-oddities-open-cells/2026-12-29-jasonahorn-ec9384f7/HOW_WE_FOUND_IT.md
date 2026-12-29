# How the figure arose

contributor text, unverified

A half turn of an odd number of occupied cells fixes one cell. The construction starts with a tile covering that cell. Every occupied cell without an occupied opposite creates a demand. The program takes a demand with few legal placements and tries copies covering it, preferring moves that pay off other demands. It need not fill the whole box. Forcing the pieces themselves to come in rotated pairs would miss this tiling: after rotation even the central piece crosses seams.

The original first-hit rule was “First complete, checked candidate ends exploration.” All times here are UTC on 2026-12-29. A separate square batch was running from 03:21:05 when a different batch reached that stop at 03:23:51.738430. The square batch was then processing item 21. Item 20 (h41) began only at 03:24:16.013875 and logged success at 03:24:28.441048. The earlier stopping point stands. This file is an **incidental find**, not a second preregistered result. The verification protocol in `how-we-built-it/PREREG.md` was written later that day (UTC reading 06:02:10, file timestamp 06:02:55.714729). It identifies the old protocol by digest. No new search was used for selection.

For the comparison we first tried reading pieces in rectangular image crops. Neighbouring figures intruded, so we switched to connected coloured regions and matched those against the independent transcription. The same tile's two mirror examples fail the half-turn test, even on every odd subset of whole pieces. They did not seed the saved construction. The verifier checks the saved configuration directly, not a claim about how often the search succeeds or which smaller counts might work.
