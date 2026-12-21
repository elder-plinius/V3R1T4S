# The record we beat (metadata only)

No third-party page is copied here whole; the extracted cells that the checker compares against are saved (listed below the table). Each row is one GET. The two rows dated 2026-10-19 were fetched with curl (User-Agent naming V3R1T4S, no retries); the panel's novelty skeptic fetched OEIS A195102 again at 2026-10-19T05:37:36Z (HTTP 200, same sha256 5761a679e8ccdb464615f6a89348ca1701337e8f8c8c82fc27acba951931db13) and did not refetch the thesis (details in `panel/novelty.md`). The two rows dated 2026-12-21 were fetched for the review of this package and give the state of OEIS A195102 on that date.

| Source | URL | UTC fetch time | HTTP | sha256 of the fetched file | Extracted cell |
|---|---|---|---|---|---|
| OEIS A195102 (json) | https://oeis.org/search?q=id:A195102&fmt=json | 2026-10-19T04:47:07Z | 200 | 5761a679e8ccdb464615f6a89348ca1701337e8f8c8c82fc27acba951931db13 | data field: 49 digits 1.6903029714052448533437801503241613482282780597095619666824 (leading digits); saved in oeis_A195102_data.txt |
| Thurlby thesis (PDF) | https://pure.port.ac.uk/ws/portalfiles/portal/43264172/Thesis_Final_Judi_Thurlby_September_2021.pdf | 2026-10-19T04:50:22Z | 200 | 65e64ebfa43a5384b652df6fe9e5eeda9a47958515fa42d8342baed1cae68173 | page 86, Table 4.6: alpha_4 331 digits, delta_4 325 digits proven; excerpt saved in thurlby_table_4_6_excerpt.txt (text extracted from the PDF by the triage agent) |
| OEIS A195102 (json), fetched again | https://oeis.org/search?q=id:A195102&fmt=json | 2026-12-21T15:49:38Z | 200 | 7257c3d9068c9a313a91f6c3ee4b7c840ad0d7eb10f9df189c3e3b36848213be | data field: 87 digits; revision 24; time field 2026-10-19T11:59:38-04:00; extension line `More terms from _William Toner_, Oct 19 2026`; the link list includes "William Toner, Table of n, a(n) for n = 1..5000"; the record is not saved here |
| OEIS A195102 table (b-file) | https://oeis.org/A195102/b195102.txt | 2026-12-21T15:49:25Z | 200 | f6a1d6d630fd294555fd763a6dbc79128e770bb321d3b117de8c193b35fbb353 | 5000 lines "n a(n)" (33893 bytes): 5000 terms of the magnitude of alpha_4, a(1) the integer part; the first 1200 lines are saved in oeis_A195102_table_first_1200_terms.txt |

Extracted cells, saved here so that `verify-it-yourself/run_checks.sh` can compare digit by digit:

- `oeis_A195102_data.txt`: the name, offset and data field of the OEIS record as fetched on 2026-10-19 (49 digits of alpha_4).
- `oeis_A195102_table_first_1200_terms.txt`: the first 1200 lines (terms 1 to 1200) of the OEIS A195102 table as fetched on 2026-12-21, unchanged, after four comment lines that give the URL, the fetch time and the size and sha256 of the whole fetched file. Terms 1201 to 5000 are not copied.
- `thurlby_table_4_6_excerpt.txt`: the digit tables for alpha_4 and delta_4 and their caption, as extracted from the thesis PDF text (page 86, Table 4.6): 331 digits of alpha_4 and 325 of delta_4, proven correct in the thesis.

The values compared on 2026-10-19 were: OEIS A195102 (49 decimal digits in its data field on that date) and the thesis (331 digits of alpha_4 and 325 of delta_4, from a proof with truncation degree N = 640). The bank text quotes OEIS as 50 digits and the thesis as about 330.

Current comparison with OEIS A195102, 2026-12-21: the data field of the entry shows 87 digits and the entry links a table of 5000 terms. That table is not a record this package beats: it lists more digits of alpha_4 than the package carries. The stored alpha_4_N1 and alpha_4_N2 match its first 1086 and 1101 terms, counting the integer part (N2 stores 1101 digits, so every stored digit matches); the values that the checker recomputes from the coefficients match its first 1086 and 1100 terms. The table does not cover delta_4. The time field of the record (2026-10-19T15:59:38Z) is about ten hours after the two fetches of 2026-10-19, which saw 49 digits in the data field; the extension line of the record is quoted in the row above.

Other digit counts found by the panel's novelty skeptic (not table cells we compare against, listed for completeness): arXiv 2409.20457 (validated enclosures for the quartic case, order m=2: the eigenvalue to 41 digits, in the novelty report's reading); no OEIS sequence for delta_4 exists.
