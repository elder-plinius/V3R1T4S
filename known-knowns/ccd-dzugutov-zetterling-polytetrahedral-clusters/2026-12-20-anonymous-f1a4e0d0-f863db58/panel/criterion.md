# Criterion skeptic

context: subagent (Claude Code Agent tool, fresh context)

Judged: the files in claim/ only. All numbers below come from my own code (own energy, analytic gradient and Hessian, own mpmath polish), except where marked as the claim's scripts. SHA256SUMS all OK.

## Clause by clause

| Clause | Finding | Met |
|---|---|---|
| Exact potential of the table | Constants parsed from data/Dzugutov_potential.html: A 3.00, B 2.109, a 1.65, b 1.94, c 0.52, d 0.55, m 4 | yes |
| Calibration, ten posted files to 1e-6 | All 248 files of data/mDzugutov_all.tar reproduce their table rows within 1e-6; largest difference 9.95e-07 (N = 231: 4.4e-07) | yes |
| At least 1e-4 below the table row | object/mdz_231.xyz has 231 atoms, E = -616.771456023727171507; row N = 231 is -613.502734; margin 3.268722 | yes |
| Table re-fetched just before claiming | The two copies in data/ are byte-identical. The fetch times are the author's statement; I had no network | on record only |
| 30-digit polish, gradient norm < 1e-10 | Norm 3.065e-13 as supplied, 1.629e-27 after one 30-digit step; energy unchanged to the digits shown | yes |
| Hessian | 6 modes with abs < 1e-6 (largest 5.87e-13), 0 negative, lowest nonzero 5.425502 | yes |
| Polished posted file at least 1e-4 higher | Posted N = 231 polishes to -613.502733603531642 (norm 1.594e-27, 6 zero, 0 negative); 3.268722 above the object | yes |
| Below any value from arXiv / Google Scholar | arXiv: the supplied record has 36 of 36 entries; by title and abstract I saw no competing N = 231 value. Scholar: not searched, as disclosed | **not met in full** |

So the full criterion is not met, and the claim says so. The only question is p1.

## p1

- "A certified improvement": the improvement over the table and the local-minimum certification both hold.
- "modified-Dzugutov potential": yes. "N in 101..250": N = 231. I read this as one size in the range, not all sizes. The claim is about one table cell and does not suggest more.
- Scholar: p1 does not repeat the literature clause. If "certified" were read as importing every clause of the full criterion, the Scholar gap would remain. I read it as the local-minimum certificate, because the criterion uses the word "certified" only there.
- "report it with the structural motif (icosahedral network type)": a motif is reported. It is a Frank-Kasper, sigma-like packing, not an icosahedral network. I read the bracket as the kind of label wanted, not as a required structure.

## Motif wording

- Coordination counts confirmed, and identical at cutoffs 1.40, 1.45 and 1.50: 52 with 12, 42 with 14, 12 with 15, none with 13 or 16; the other 125 have 6 to 11.
- All 42 Z14 and all 12 Z15 have proper Frank-Kasper shells (12 five-rings plus 2 or 3 six-rings). Bonds between atoms with 12 or more neighbours have only 5 or 6 common neighbours (447 and 56).
- Small overstatement: only 42 of the "52 Z12" are complete icosahedral shells. The other 10 have 12 neighbours but incomplete shells. "52 atoms with 12 neighbours, 42 of them icosahedral" would be exact.
- The claim's scripts reproduce: 5 columns, 6 edges (mean 2.029), 1 triangle, 1 square; 202 of 231 sigma, 84 A15. One triangle plus one square is a fragment, so "local pattern" is the most that can be said, and is what is said.
- Posted file: 79, 21, 1 and 17 atoms with 12, 13, 15 and 16 neighbours, and radius of gyration 3.1061 against 3.0484. It is a different packing.

## Null models, disclosures, subsumption

- I agree that no null model is needed: this is an explicit object compared with a table value, with no statistical inference.
- Posted neighbours, public objects at other sizes and the author's five unsubmitted objects are disclosed. None is at N = 231. By the author's beam log the best edit from any of them is -614.229690, above this object. I checked the 148-of-231 overlap with the 241 object using the claim's script; I did not rerun the beams or the other overlaps.
- N = 230 and 232 relatives are disclosed and not claimed. They should not be counted as separate evidence for this cell.
- Not checkable here: the search history, the 18,500-cut figure, and that no public N = 231 object exists beyond the sources listed.
- Nothing shows this is the global minimum, and the claim does not say it is.

## Verdict

p1 is met by a genuine result that none of the listed objects subsumes. The full criterion is not met.

confirmed_scope: The 231-atom cluster in object/mdz_231.xyz has energy -616.771456023727 under the modified Dzugutov potential (A 3.00, B 2.109, a 1.65, b 1.94, c 0.52, d 0.55, m 4) and is a numerically certified local minimum (6 zero modes, no negative mode) lying 3.268722 below the N = 231 row (-613.502734) of the supplied copy of the Cambridge Cluster Database modified-Dzugutov table, which meets partial win p1 for that one size only, with a Frank-Kasper motif, without a Google Scholar search, and with no claim of global minimality or of any other size.

pass: true
