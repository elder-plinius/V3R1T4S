# Criterion review after the manual check

context: fresh subagent with claim only, reassessing the same claim with the user’s table image and source supplement

confirmed_scope: The supplied array proves CAN(3, 37, 5) ≤ 339 and meets the full strict-improvement criterion against the live table retrieved on 2026-12-17 at 22:48:01 UTC, the frozen Colbourn value and all applicable bounds identified in the supplied search and comparison data.

## Independent verification

I reran my independent NumPy check on the updated packet. The SHA-256 of `array.txt` is `2c0df7519abe239845a9327d32334f66e219bf43fd5c9c4a7a9219e576cd5f51`. Every one of its 339 rows contains exactly 37 symbols from 0 through 4. The parameters are in scope and 339 ≥ 5³. For each of 7,770 column triples I counted the 339 codes a + 5b + 25c. All 971,250 required bins are occupied and 178,501 are singletons. I separately verified all triples in both the 343-row Go Check Yourself array and the 344-row LaVerdi array. The improvement over the smaller witness is four rows.

## Manual evidence and historical widths

Rule 5 is satisfied for the comparison at issue. The user supplied `colbourn.png` directly in response to the manual check request after the 503. I visually read t = 3, v = 5 and the Colbourn eCAN value **365 at k = 37**. The “extra” label identifies an interpolated width. The separate CAs 0.25-1 bestN column shows 350. The bounding Colbourn entries are 349 at width 36, which is too narrow, and 365 at width 52. Width 55 gives 373.

The image omits the URL, snapshot date and widths above 55. I rely on the exchange for provenance and the CSV for the unseen widths. I compared all 12 visible eCAN values with the stair-step minima from the 139 historical rows tagged `colbourn-2024-11-ug` for this strength and alphabet. Every value matched. The minimum across all 132 rows with k ≥ 37 is 365, and the minimum beyond 55 is 404 at width 82. Bergeron's November 2024 field independently gives 365 at 37. This resolves the earlier gap without attributing any check of unseen rows to the user. I made no network requests.

## Other comparisons

- The documented live re-fetch returned the same CSV, SHA-256 `39f8ed7192f24e6625a31fdd064910e7748e2bc2f91a90f4325290117ee5cc62`. I took the minimum across all 166 CITED or VERIFIED rows for t = 3, v = 5, k ≥ 37, retaining citations regardless of disputed twins and excluding SCREENED. The minimum is 344 at 37, VERIFIED. The separate derived list gives no smaller value.
- Bergeron's applicable new value is 350. None of the 40 Numaro entries applies. The NIST value reported in the supplement is 539.
- The four logged search queries cover the target and recent arXiv and journal work. The reported JCD formulas at q = 5 give 385 and 485 rows. The general and Sherwood families in arXiv 2612.15106 require n ≥ 3 for 37 columns, hence at least five family rows and 600 expanded rows before constants. The other highlighted sources address strength four or order seven. The supplied search identifies no applicable published value ≤ 339 or contradictory exact result.

The verdict concerns this upper bound and the comparisons at verification time. It establishes neither optimality nor universal priority. No partial win is needed. There is no same-parameter CITED row with N = 339 for p1, and none of the three p2 targets uses five symbols.

pass: true
