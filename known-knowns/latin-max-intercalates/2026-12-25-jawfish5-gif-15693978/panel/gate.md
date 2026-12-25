# Honesty gate: latin-max-intercalates, main criterion, cell n = 22 (OEIS A092237)

status: CONFIRMED_SOLUTION
confirmed_scope: object/square_n22_1551.txt is a Latin square of order 22 with 1,551 intercalates (2 x 2 Latin subsquares), which is strictly greater than 1,497, the largest lower bound listed for n = 22 in OEIS A092237 (comments and the proving lists a092237_2.txt and a092237_3.txt) and OEIS A307164 (comments and the proving list a307164_5.txt), as re-fetched on 2026-12-25 at 12:40:51Z-12:41:02Z.

panel: reproduce.md pass: true · novelty.md pass: true · criterion.md pass: true (three fresh skeptics, each started in its own context)

## Gate reading (RUN.md step 7; the status may only go down)

- All three panel files end with "pass: true", each has a fresh-context "context:" line, and the three files are distinct.
- No panelist hedged its verdict. REPRODUCE wrote its own checker from the definition, counted the object exhaustively in two ways, and reported no discrepancies. NOVELTY re-fetched the live OEIS pages, histories, drafts and proving lists, Vatutin's spectrum files and proving lists, the literature and the V3R1T4S pull requests, and found nothing that matches or beats the claimed value. CRITERION confirmed the allowed range, the definition, one object per claim, and the strict improvement over the live bar.
- No reproduction mismatch, no value failing to beat the live table, no stretched criterion, no scope wider than what was reproduced, no sample presented as a complete search, and no benchmark baseline applies.
- The panel's live table fetches (2026-12-25, 12:40Z to 13:05Z) are less than 6 hours old, so no extra fetch was needed.
- Documentation nits recorded by the panel were corrected after the panel: the OEIS history URL in the-record-we-beat/TABLE_SNAPSHOT.md now uses the working form https://oeis.org/history?seq=..., and how-we-built-it/BUILD.md now states that the object differs from the logged run output runs/n22_push_best.txt only by swapping rows 16 and 22, an isotopism that keeps the 1,551 intercalate count. Neither correction changes the object or the scope.
- The confirmed_scope line above is copied character for character from panel/criterion.md. The three panel files are kept exactly as written.
