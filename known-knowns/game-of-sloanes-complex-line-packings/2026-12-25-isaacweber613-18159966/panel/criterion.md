# Criterion skeptic report: complex line packing (7, 16)

context: claude-code Agent subagent

confirmed_scope: The 16 vectors in C^7 stored in `object/7x16_zthr.txt` (sha256 18159966b742d9983b755987a1853996817fc01e75a77238b86fe7cb094887fc), read in the table's layout and normalised, have coherence 0.292772491790952..., which is lower by about 9.568e-6 than the Best Coherence 0.29278206 listed for row (7, 16), not marked provably optimal, in the live Game of Sloanes README fetched 2026-12-23T17:49:17Z, and is above that row's listed lower bound 0.29277002.

Verdict: the FULL success criterion is met. Neither partial win is claimed or needed: p1 is for sporadic rows or for matching a bound to 1e-10 (this value is 2.47e-6 above the bound), and p2 is for an optimality certificate, which is not supplied.

## Clause by clause (own code, mpmath, 40 digits)
| clause | result |
|---|---|
| 3 <= d <= 7 | d = 7: met |
| a row of the live table | exactly one (7, 16) row: met |
| re-fetched live | my single fetch, HTTP 200, is byte-identical to `live_table_README.md`: met |
| coherence at 40 digits after normalising | 0.29277249179095207557...: met |
| strictly lower by >= 1e-8 | lower by 9.568e-6: met |
| not marked provably optimal | Notes cell is empty (rows 14 and 15 do carry the circle mark): met |
| at least the listed lower bound | above by 2.47e-6; also above the unrounded Welch value: met |
| >= 16 significant digits | 18 in every entry: met |
| file format | 224 lines, one number each, real parts vector by vector, then imaginary parts; the component-major reading gives 0.732, so the layout is unambiguous: met |

## Command output: live fetch
```
Wed Dec 23 17:49:17 UTC 2026
HTTP/1.1 200 OK
699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d  (my fetch)
699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d  live_table_README.md
```
## Command output: own mpmath check and row parse
```
tr rows 297 header ['d', 'n', 'Best Coherence', 'Lower Bound', 'Creator', 'Text File', 'Notes']
rows (7,16): 1
['7', '16', '0.29278206', '0.29277002', 'jrr', 'File', '']
'<tr><td>7</td><td>16</td><td>0.29278206</td><td>0.29277002</td><td>jrr</td><td><a href="CurrentBestPackings/7x16_jrr.txt">File</a></td><td></td></tr>'
claimed mu 0.29277249179095207557450616745737874 pair (2, 7) near-max 120 pairs 120 max|norm-1| 1.8858e-16
lines 224 sig digits min/max 18 18
T-mu 9.56820904792443e-6 >=1e-8 True mu-LB 2.47179095207557e-6 True
Welch 0.29277002188455995381
wrong (component-major) layout mu 0.732016468379
jrr 0.29278205733391325128 minus claimed 9.565542961e-6 near-max 120
owhs 0.29277261271724423311 minus claimed 1.209262922e-7 near-max 120
```
## Command output: supplied checker (`check_submission.py`, arguments from `REPRODUCE.md`)
```
coherence 0.2927724917909520755745061674573787414977 at vectors 2 7 ; pairs within 1e-8: 120
below the table value 0.29278206 by 0.0000095682
below the best other public file 0.2927726127172 by 0.0000001209
above the lower bound 0.29277002 by 0.00000247
PASS
```
## Command output: symmetry and equivalence (own code; order, number of fixed lines)
```
zthr unitary symmetries 3 [(1, 16), (3, 1), (3, 1)] smallest singular value 1.5086
owhs unitary symmetries 3 [(1, 16), (3, 1), (3, 1)] smallest singular value 1.5084
jrr unitary symmetries 1 [(1, 16)] smallest singular value 1.5037
zthr equivalent to owhs : 0 unitary, 0 antiunitary (tol 1e-4)
zthr equivalent to jrr : 0 unitary, 0 antiunitary (tol 1e-4)
```
The object has a symmetry of order 3 with 5 free orbits and one fixed line, as stated. It is not equivalent to either supplied public file.

## Command output: rebuild from the stated random start (4 runs, all alike; Python 3.11.9, numpy 2.2.6, numba 0.61.2)
```
start 753 (m3 w0001122 f1): coherence 0.2927724917910, exact local minimum: True, 120 pairs at the maximum, smallest curvature 1.2e-03
e2af5ac1fc6d82faa2b72b7f89c3aa877a3a34eef2141527f7802048ff3f9d93  rebuilt file
out mu 0.29277249179095210716 minus object mu 3.1581e-17 max entry diff 3.54e-05 unitary matches at 1e-9: 3
```

## Wording checks and defects (none affects the criterion)
1. `REPRODUCE.md` says the rebuilt file has the object's sha256 on every run on the contributor's machine. In my Python setup it did not, in 4 of 4 runs. The rebuilt packing is the same one up to a unitary change of basis (triple products agree to 1e-9), so the origin statement is supported, but the byte-identity statement is not confirmed. The document does warn that rounding may differ elsewhere.
2. "No published packing was used as a seed" is the contributor's account. The code in `find/` reads no packing and the rebuild starts from random numbers, which is consistent with it; the search history itself cannot be verified from the files. The claim openly says the order-3 idea came from `7x16_owhs.txt`, so the origin is not independent of public work.
3. The pull request numbers and the values for `7x16_sol.txt` and `7x16_hlc.txt` were not checked (no copies supplied). "Other public files known to us" is not a claim of an exhaustive search, and the scope above makes no claim beyond the table.
4. The table's row is not the best public value: `7x16_owhs.txt` is lower than the row. The object is still lower than that file, by 1.209e-7, so the win is not subsumed by it.
5. "Exact local minimum" is a floating-point test. No optimality, global or local, is confirmed here.
6. The claim's own two fetch times are its record; I can confirm only my own fetch, made after them with the same content.

pass: true
