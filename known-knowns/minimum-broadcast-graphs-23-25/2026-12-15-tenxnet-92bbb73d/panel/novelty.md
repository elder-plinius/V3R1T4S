# Panel: novelty

context: fresh general-purpose subagent, started with only this task description and read access to the package folder; no access to the contributor's conversation

Reviewer role: novelty (sceptical search for prior work). The other panel files in this folder were not read, so this
review is independent of them. No existing package file was modified; this review adds only `panel/novelty.md` and
`panel/novelty_check.py`. All times below are UTC on 2026-12-15, the claim date.

Package revision reviewed: the package was edited by its contributor while this review ran (README.md and
`the-record-we-beat/record.md` at 09:06:59; files in `verify-it-yourself/` and `how-we-built-it/COMMANDS.md` around
08:55). This report reflects README.md and record.md as of 09:06:59. HOW_WE_FOUND_IT.md and INDEX.csv were unchanged,
and the object `object/bcast_n23_e33.json` was unchanged throughout (sha256
`92bbb73dfdba575fe273b575f51164a35c5b926642b7d151881ed09e7381088b`).

## Verdict

- **No prior publication of B(23) <= 33 was found.** No paper, thesis, preprint, catalogue, OEIS entry or V3R1T4S
  result gives a 33-edge broadcast graph on 23 vertices or the value B(23) = 33.
- **The best published upper bound is 34.** This is confirmed by the primary source (Fakharan 2025) and independently
  by Lü–Zhang 2000 (title), Barsky 2011, Grigoryan 2013, Li 2018 and the latest preprint by the same group
  (arXiv:2611.34167, 25 Nov 2026), which does not update small values.
- **The published lower bound is 33** (Lü and Zhang 2000; also reached by computer case analysis in Barsky's 2011
  thesis). So, if the object is valid, it settles B(23) = 33, as the package says.
- **Composition.** The package states that the object is not a composition (README "Not claimed"; HOW_WE_FOUND_IT).
  Every check I could run supports that (see "Composition analysis"). One check was out of reach: the published
  34-edge graph itself (probably Mahéo–Saclé 1994) could not be fetched, so "object = that graph minus one edge"
  is not excluded by direct comparison. Every later source still reporting "33 or 34" makes this unlikely.

## Sources checked

### Primary source and the compared cell

| source | URL | accessed | what it says about B(23) |
| --- | --- | --- | --- |
| M. Fakharan, PhD thesis, Concordia 2025, §1.3 | https://spectrum.library.concordia.ca/id/eprint/996508/1/Fakharan_PhD_F2025.pdf | 08:35:25, retrieved by a plain request (HTTP 200); 675 409 bytes; sha256 `50049e5c16c5de93455a3330d78621206acaca15ce4188282a6e01366b2033a0` (identical to the hash recorded in `the-record-we-beat/record.md`) | Printed p. 20: "B(23) = 33 or 34 [21, 83]". Printed p. 21: "From 2014 till now, the values of B(23), B(24) and B(25) are unknown." Ref [21] is Lü–Zhang 2000 (listed with spurious extra co-authors); ref [83] is Mitchell–Hedetniemi 1980. The package quotes these cells correctly. |
| Bank entry `minimum-broadcast-graphs-23-25` in `bank/targets.json` | https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json | 08:33:21, HTTP 200, sha256 `7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2` | Same gaps (B(23) in {33,34}); status_checked 2026-10-25; one listed pitfall reads "search for later exact-case results before claiming". That search is this review. |

### Literature trail (does anything after the thesis, or anything at all, give 33?)

| source | accessed | what it says |
| --- | --- | --- |
| Lü Changhong, Zhang Kemin, "The broadcast function value B(23) is 33 or 34", Acta Math. Appl. Sinica (Engl.) 16 (2000) 329–331, doi:10.1007/BF02679898 | Springer page requires login; metadata via Crossref/OpenAlex/Semantic Scholar/ECNU Pure/zbMATH (Zbl 1118.94323), 08:33–09:04 | The title gives the state of knowledge. Its reference list, as indexed by zbMATH, cites Mahéo–Saclé 1994 and Bermond–Fraigniaud–Peters 1995, but neither Bermond et al. 1992 nor Mitchell–Hedetniemi 1980. |
| M. Mahéo, J.-F. Saclé, "Some minimum broadcast graphs", Discrete Appl. Math. 53 (1994) 275–285, doi:10.1016/0166-218X(94)90190-2 | Crossref 08:33; ScienceDirect page and its open-archive PDF both returned **HTTP 403** to plain requests (08:45–08:46); zbMATH Zbl 0807.94028 review text unavailable | Abstract as indexed (search snippet): "we give the size B(n) of a minimum broadcast graph of order n for the values 20, 21 and 22 of n, **improve the upper bound of B(23)**". This is most likely the source of the 34-edge graph. |
| G. Barsky, MCompSc thesis "Lower Bounds on Broadcast Function for n = 23, 24 and 25", Concordia 2011, https://spectrum.library.concordia.ca/7474/1/Barsky_MCompSc_S2011.pdf | 08:34:37, HTTP 200, sha256 `32dc7586302add4092ce0a54f081239b95cbe4f75d7f31f4154a75fe18724803` | Table 1: B(23) lower 33, upper 34 (credits Bermond et al. 1992). Table 3: "23: 33,34". §3.4/§4.3: B(23) >= 33 by computer case analysis. Conclusion (p. 61): the goal "to design a broadcast graph with the number of edges equal to the new lower bound" was not reached. |
| H. Grigoryan, PhD thesis, Concordia 2013, https://spectrum.library.concordia.ca/977773/1/Grigoryan_PhD_F2013.pdf | 08:47:25, HTTP 200, sha256 `fde5d4a8e33c5347e26125f51d0144c77859bedff034e1a7b7b5c8f7a7414339` | Table 1: "23 / 33 or 34 / [11, 84]", where [11] is Lü–Zhang 2000 and [84] is Mahéo–Saclé 1994. |
| Z. Li, PhD thesis, Concordia 2018, https://spectrum.library.concordia.ca/983827/1/Li_PhD_S2018.pdf | 08:35:27, HTTP 200, sha256 `ae06608fa4f230d16444f98bed7083a250e41daa23a743086c58df453b283ff9` | "23 ≤ n ≤ 25 are the only values of n ≤ 32 for which B(n) is not known." Its general constructions give far more than 34 edges at n = 23. |
| Barsky, Grigoryan, Harutyunyan, DAM 175 (2014) "Tight lower bounds on broadcast function for n=24 and 25" | metadata (OpenAlex) | Covers n = 24 and 25 only; this is the "2014" in Fakharan's sentence. |
| S. C. Altay, M. Fakharan, H. A. Harutyunyan, arXiv:2611.34167 v1 (25 Nov 2026), https://arxiv.org/abs/2611.34167 | 08:36, full PDF, sha256 `2e3c822400fbe5400683d195e215bdce74f9624f8f6b959ceb0c73a3f7429784` | No table and no statement about B(23). Its general bound (Theorem 4.2 in the PDF) B(n) ≤ ⌈n⌊log n⌋/2⌉ gives 46 at n = 23. Latest work by the thesis group, and still no B(23) result. |
| P. Fraigniaud, H. A. Harutyunyan, arXiv:2607.07260 (Jul 2026); arXiv:2601.23104 (Jan 2026); arXiv:2412.03024 (NP-completeness); arXiv:1312.1523 (Averbuch et al.) | 08:36, full PDFs grepped | No mention of B(23), 23 vertices, 33 or 34 edges. |
| arXiv API, queries "broadcast graph(s)", "broadcast function", "minimum broadcast", "telephone model AND broadcast", sorted by date | 08:36:10 | 22 on-topic hits, newest 2611.34167. None concerns n = 23. |
| OpenAlex: all works citing Lü–Zhang 2000 (6) and Mahéo–Saclé 1994 (37 listed, 1994–2026) | 08:33:56 | No title or abstract claims B(23) = 33. The relevant ones (theses above, DAM 2014, LNCS 2014/2016/2017/2018/2019, DAM 2018/2023/2025, Disc. Math. 2026) were checked by title (and abstract where indexed); the four Concordia theses were searched in full text. |
| zbMATH Open API: titles "minimum broadcast" (2001–2026), "broadcast graphs" (2010–2026), "broadcast function" (2015–2026) | 09:04 | Nothing on n = 23. Only the B(26) paper (2001), general constructions, relaxed or multiple-originator variants, and a lower-bound paper (Harutyunyan–Li 2018). |
| Kemin Zhang's publication list, http://maths.nju.edu.cn/~zkmfl/ | 08:36:59 | For n = 23, only the 2000 "33 or 34" paper; later items are B(26), B(27)/B(52). |
| Dinneen, Pritchard, Wilson, "Degree- and time-constrained broadcast networks", Networks 2002 (https://www.cs.auckland.ac.nz/~mjd/networks/bdgnetworks.pdf) | 09:03:12 | Different problem (maximum order for given degree and time); nothing on B(23). |
| Web searches (standard and extended): "B(23) broadcast graph 33 edges", "minimum broadcast graph 23 vertices", "\"B(23)=33\"", "\"B(23)=34\"", Chinese-language "最小广播图 23 … B(23) 广播函数", GitHub- and MathOverflow-restricted queries, "minimum broadcast graph SAT solver 2026" | 08:31–09:03 | Only the Lü–Zhang title, the theses above, and the V3R1T4S bank PR. No 33-edge graph and no claim that B(23) = 34. |

### Catalogues

| source | accessed | finding |
| --- | --- | --- |
| OEIS A007192, https://oeis.org/search?q=id:A007192&fmt=json | 08:32:11, HTTP 200, sha256 `1c8d492128732f854119c40b53ef9008175ccdf6c1fac40456a5c4225a2f28d2` (Cloudflare cache hit, the same bytes as the package's 08:29:30 fetch) | Data ends at n = 22 (…, 26, 28, 31). Revision 13, last edited 2015-07-21. The comment "20-23: Maheo and Sacle" attributes the n = 23 entry to Mahéo–Saclé, but no a(23) is listed. |
| OEIS full-text searches "broadcast graph", "minimum broadcast", "broadcast function", and the A007192 data string | 08:44:44 | Only A007192 and A250116 (a different model, data to n = 12). |

### The V3R1T4S repository

| item | accessed | finding |
| --- | --- | --- |
| `TROPHY_CASE.md`, https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/TROPHY_CASE.md | 08:32:41, HTTP 200, 31 306 bytes, sha256 `83af764f5a6551a5a27bbb135324931659bda04e60b66a2c0e711b991b356113` | 53 rows across degree-diameter, codes, Lehmer, matrix multiplication, VNN-COMP, RobustBench and commitments. No broadcast entry. |
| `known-knowns/` folder listing (GitHub web page) | about 08:48 | 98 entries, none about broadcast graphs. |
| GitHub search API (repository-scoped API calls were blocked in this environment; search works): PRs with "broadcast" | 08:32:58 and 08:48:11 | 2 PRs: **#679** "[bank] minimum-broadcast-graphs-23-25" (closed 2026-10-25, not merged; the maintainer added the target to `bank/targets.json` and quoted the thesis values), and **#1415** "[claim] … 39-edge broadcast graph on 25 vertices (B(25) <= 39)" (open draft, 2026-12-10; its text says "Not claimed: … anything for n = 23 or 24"). Merged PRs with "broadcast": 0. Issues: 0. PRs with "minimum-broadcast-graphs", "telephone", "33 edges" or "23 vertices": nothing else on this target. |

Nothing merged or listed in V3R1T4S covers B(23) with 33 edges. Under the bank rule, the unmerged #1415 would not set
the bar in any case, and it does not concern n = 23.

## Composition analysis

Code: `panel/novelty_check.py` (standard library; networkx used only as an optional cross-check). Its broadcast
checker is independent of the package. It agreed with a naive brute force on 2 135 random (graph, source) cases, and
on Q4 (passes in 4 rounds; Q4 minus an edge fails). The run took 5.4 s on Python 3.13.18 and ended `NOVELTY-CHECK: PASS`.

**Invariants of `object/bcast_n23_e33.json`** (sha256 `92bbb73d…1088b`, matching INDEX.csv):

| invariant | value |
| --- | --- |
| order, size | 23 vertices, 33 edges |
| degree sequence | 2^10 3^7 4^5 5^1 (as the README says) |
| diameter, radius | 4, 3 |
| girth | 4 (triangle-free; exactly one 4-cycle) |
| bipartite | no |
| planar | no (networkx) |
| vertex and edge connectivity | 2 and 2 |
| automorphism group order | **1** (rigid graph; cross-checked with networkx) |
| degree-2 vertices | 10, pairwise non-adjacent; suppressing them leaves a simple 13-vertex, 23-edge graph with degrees 5, 4^5, 3^7 |
| broadcast check | all 23 sources finish in 5 rounds; no single edge can be removed (edge-minimal, consistent with B(23) >= 33) |

**Tests against published objects and standard constructions:**

1. *Smaller published graph plus a vertex.* Deleting any one vertex never leaves a 22-vertex 5-round broadcast graph.
   So the object is not a minimum broadcast graph on 22 vertices (B(22) = 31, Mahéo–Saclé) plus a degree-2 vertex,
   nor any 22-vertex broadcast graph plus a vertex.
2. *Published 23-vertex graph.* I transcribed the drawing of Barsky 2011, Fig. 28 (credited there to Bermond et al.
   1992), by pixel analysis with an overlay check. As drawn it has **35 edges, not the 34 stated in the text**: a
   22-cycle, chords (2j, 2j+5 mod 22) for j = 0..10, and a hub joined to the antipodal ring vertices 10 and 21. It is
   a 5-round broadcast graph and edge-minimal, so it contains no 34- or 33-edge broadcast graph. It has |Aut| = 2,
   diameter 5, girth 5 and maximum degree 4, while the object has a degree-5 vertex and so is not a subgraph of it.
3. *Published 24-vertex graph.* I transcribed Barsky 2011, Fig. 10, the 24-vertex, 36-edge graph of Bermond et al.
   1992. It is cubic, bipartite, girth 6, |Aut| = 48 (vertex-transitive), and my checker confirms it is a broadcast
   graph, which validates the transcription. Deleting any vertex gives a 33-edge graph on 23 vertices; none is a
   broadcast graph (each fails from 7 sources). Deleting a vertex and adding any one edge (24 × 220 = 5 280 cases)
   also never gives a broadcast graph. So the published B(24) graph yields neither 33 nor 34 at n = 23 this way.
4. *Published 25-vertex graph* (Barsky Fig. 22, 40 edges per the text). Only 35 edges are visible in the low-resolution
   drawing, and that graph is not a broadcast graph, so the transcription is unusable. Reaching n = 23 from it would
   require deleting two vertices, which is not a standard composition. Not pursued.
5. *Standard families.* The object is not regular, so it is not a hypercube or Knödel graph. It is not bipartite, so
   it is not a subgraph of any hypercube. Being rigid and irregular, it shows none of the structure of compounding
   constructions, which glue copies of smaller minimum broadcast graphs and are typically symmetric; and 23 is prime,
   so no equal-copy compound exists. General published bounds at n = 23 are far above 33: 46 (Altay–Fakharan–
   Harutyunyan 2026) and about 52 for the general formulas summarised in Li 2018. These facts agree with the
   package's account that the object came from a SAT solver with no published graph as input.
6. *Not checkable here:* the 34-edge graph behind the published bound (most likely Mahéo–Saclé 1994; ScienceDirect
   HTTP 403, zbMATH review not available). I therefore cannot directly exclude that the object equals that graph minus
   one edge. Anyone studying B(23) after 1994 would make that check, and Lü–Zhang 2000, Barsky 2011, Grigoryan 2013,
   Li 2018 and Fakharan 2025 all still give "33 or 34". The risk is low, and even in that case no publication states
   B(23) <= 33.

## Non-blocking issues for the contributor

- **Credit for the previous upper bound.** The README (09:06:59 revision) still gives the "previous upper bound" credit
  to Mitchell and Hedetniemi (1980) "as cited by Fakharan", and lists Mahéo and Saclé (1994) only "for n = 20-23" via
  the OEIS comment. The thesis citation ([83]) looks like a slip. Mahéo and Saclé's 1994 abstract says they *improve*
  the upper bound of B(23), so a 1980 paper cannot already have had 34. Grigoryan 2013 credits B(23) ∈ {33,34} to
  [Lü–Zhang, Mahéo–Saclé], and Lü–Zhang's own references include Mahéo–Saclé but not Mitchell–Hedetniemi. Barsky 2011
  instead credits a 34-edge graph to Bermond et al. 1992, but his figure of it shows 35 edges. Suggest crediting
  Mahéo and Saclé (1994) explicitly for B(23) <= 34, with Fakharan's table as the status source.
- `the-record-we-beat/record.md` reports an HTTP 403 on re-fetch at 08:27 and, since its 09:06:59 revision, cites a
  panel re-fetch at about 08:35 (in `panel/criterion.md`, not read here). Separately, this review's own plain request
  at 08:35:25 returned HTTP 200 with exactly the recorded sha256, which independently confirms the table snapshot.
- Optional corroboration of the lower bound: Barsky 2011 (§3.4, §4.3) reaches B(23) >= 33 independently of Lü–Zhang.

## Reproduce

```sh
python3 panel/novelty_check.py      # from the package root; about 5 s; last line: NOVELTY-CHECK: PASS
```

The two published drawings are embedded in the script as edge lists. Their transcription method, and the source
PDF's URL and hash, are given in the script's docstring.

pass: true
