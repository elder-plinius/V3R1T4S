# Criterion skeptic report, (d,n) = (7,17)

context: claude-code Agent subagent

confirmed_scope: The 17 vectors in C^7 stored in object/7x17_zthr.txt (sha256 34fbf1cbe79e8b292c4493d39199fbeca656419c3072cd62667b455342d19b82), read in the Game of Sloanes file layout and normalised, have coherence 0.29882170965050841... (mpmath, 40 digits), which is lower by 0.0000181803... than the Best Coherence 0.29883989 listed for the row (7,17), not marked provably optimal, in the live README table fetched 2026-12-23T17:24:34Z, and is above that row's listed lower bound 0.29880715.

Criterion met: the FULL success criterion is met (a main-grid row, so neither p1 nor p2 is the applicable label).

## Clause by clause

| clause | finding | met |
|---|---|---|
| n unit vectors in C^d, 3 <= d <= 7 | d=7, n=17, 238 = 2*7*17 numbers; norms are 1 to 1.5e-16 as stored | yes |
| a row of the live table | exactly one (7,17) row, in the main grid | yes |
| re-fetched live | claimant's last fetch 17:23:57Z; mine 17:24:34Z, HTTP 200, same sha256 as live_table_README.md | yes |
| mpmath, 40 digits, after normalising | own code, output below | yes |
| strictly lower by at least 1e-8 | margin 1.818e-5; still 1.817e-5 if the listed value was rounded up by 5e-9 | yes |
| not marked provably optimal | Notes cell empty; the legend's mark for provably optimal is &#9675; | yes |
| at least the listed lower bound | 1.456e-5 above; Welch bound recomputed as 0.298807152334, matching the table | yes |
| at least 16 significant digits | every entry has 18 | yes |
| file format | one number per line, real parts vector by vector, then imaginary parts; unit norms confirm the layout | yes |

## Command output

Fetch (one plain curl, no retry), then sha256sum:

```
2026-12-23T17:24:34Z
200 57122
699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d *live.md
Cache-Control: max-age=300
X-Cache: HIT
Source-Age: 37
329:<tr><td>7</td><td>17</td><td>0.29883989</td><td>0.29880715</td><td>jrr</td><td><a href="CurrentBestPackings/7x17_jrr.txt">File</a></td><td></td></tr>
70:              <li> &#9675; indicates that the configuration is provably optimal.</li>
```

Own mpmath script:

```
object/7x17_zthr.txt sha256 34fbf1cbe79e8b292c4493d39199fbeca656419c3072cd62667b455342d19b82
  lines 238 LF only max |norm-1| 1.4403e-16
  significant digits min/max 18 18  one-number-per-line True
  mu = 0.2988217096505084102453304639359492461702 pair (15, 17) unnormalised 0.2988217096505084826824196
  table-mu 1.81803494915898e-5  mu-LB 1.45596505084102e-5  pairs within 1e-8/1e-12: 136 136  min overlap 0.298821709651
  sorted lowest overlaps ['0.2988217097', '0.2988217097', '0.2988217097', '0.2988217097']
public-files/7x17_jrr.txt sha256 5ccb596bb4fa7998beb798655984881a8174b6bd6f60c5062c0f30abaf366fae
  lines 238 LF only max |norm-1| 7.2934e-16
  significant digits min/max 0 15  one-number-per-line True
  mu = 0.2988398876722054038359766987427788213177 pair (5, 16) unnormalised 0.2988398876722055497429885
  table-mu 2.32779459616402e-9  mu-LB 3.27376722054038e-5  pairs within 1e-8/1e-12: 136 136  min overlap 0.298839887672
  sorted lowest overlaps ['0.2988398877', '0.2988398877', '0.2988398877', '0.2988398877']
public-files/7x17_kfr.txt sha256 6fe7c36e1af3656bb35e48317b9e57271762e6c1fb3936e08f02cf62bd57ab35
  lines 238 LF only max |norm-1| 1.6217e-16
  significant digits min/max 16 17  one-number-per-line True
  mu = 0.2988283371374965324393568728358684467225 pair (14, 16) unnormalised 0.2988283371374965705195107
  table-mu 1.15528625034676e-5  mu-LB 2.11871374965324e-5  pairs within 1e-8/1e-12: 136 136  min overlap 0.298828337137
  sorted lowest overlaps ['0.2988283371', '0.2988283371', '0.2988283371', '0.2988283371']
strictly lower by >=1e-8: True  >0.000018: True  >=LB: True  truncated 0.29882170965: 0.2988217096505
Welch 0.298807152334
worst-case rounding margin 1.81753494916e-5
```

Row uniqueness and bound:

```
Welch-Rankin 0.298807152334 (orthoplex needs n>d^2=49, Levenstein n>49: not applicable)
Bukh-Cox 0.235602566906 (formula from memory)
296 [('7', '17', '0.29883989', '0.29880715', 'jrr', '')]
```

Shipped check_submission.py (exact rationals), arguments as in REPRODUCE.md:

```
file object/7x17_zthr.txt sha256 34fbf1cbe79e8b292c4493d39199fbeca656419c3072cd62667b455342d19b82
d 7 n 17 pairs 136
coherence 0.2988217096505084102453304639359492461702 at vectors 15 17 ; pairs within 1e-8: 136
below the table value 0.29883989 by 0.0000181803
below the best other public file 0.2988283371371 by 0.0000066275
above the lower bound 0.29880715 by 0.00001456
PASS
```

Optional rebuild from a copy of find/ (numpy 2.4.6, numba 0.68.1), then sha256sum of its output:

```
start 5850: coherence 0.2988217096505, exact local minimum: True, 136 pairs at the maximum, smallest curvature 9.3e-04
34fbf1cbe79e8b292c4493d39199fbeca656419c3072cd62667b455342d19b82 *out.txt
```

## Wording, hidden quantifiers, origin

- The claim is limited to one file against one table value. It does not claim optimality, and none is shown. Do not call it "optimal" or "a proven local minimum": the local-minimum test is floating point, as REPRODUCE.md says.
- "Live" is as of the fetch. My response came from GitHub's CDN cache (Source-Age 37 s, max-age 300 s), so it is not independent of a change made in the minutes before it. Re-fetch before any submission.
- The table is not the best public value. By CLAIM.md, 7x17_kfr.txt sits in pull request #24. I confirmed that copy's coherence as 0.29882833713750, and the object is still lower by 6.63e-6, so it is not subsumed by that file.
- The "Other public files" list is limited to files "known to us". The values for 7x17_jde.txt, 7x17_bmem.txt and 7x17_hlc.txt, and the pull request attributions, have no evidence in claim/; I did not check them, and they are outside confirmed_scope. A "best known anywhere" claim is not supported.
- Origin: the rebuild from seed 3, start 5850 gives a byte-identical file, and the code reads no packing. That supports the statement that the object comes from a random start. The search history ("many" starts, how the cutoff was used in the actual run) rests on the contributor's account. The criterion does not depend on origin.

## Defects (minor, none affects the criterion)

1. REPRODUCE.md passes `--best 0.2988283371371`, while CLAIM.md and my computation give 0.2988283371375 for 7x17_kfr.txt. The difference is 4e-13.
2. REPRODUCE.md's quoted rebuild line omits the leading "start 5850:" and the trailing smallest-curvature figure.

pass: true
