context: fresh native Codex subagent

**A_8(7,4;3) ≥ 16816150.** The strongest independent lower bound I found was 16814136. The claimed gain is 2014. This verdict covers novelty only.

### Status

I fetched [Kurz’s status page](https://arxiv.org/abs/2112.11766) once at 2026-12-13T22:18:28Z (HTTP 200). [Version 3, p. 80, equation (7.2)](https://arxiv.org/pdf/2112.11766#page=82) gives q⁸ + q⁵ + q⁴ + q² − q = 16814136 at q = 8. The PDF was fetched at 2026-12-13T22:16:39Z.

[Bayreuth](https://subspacecodes.uni-bayreuth.de/table/8/7/4/3/) timed out on the single connection attempt beginning 2026-12-13T22:17:04Z. The [latest capture returned for this cell](https://archive.org/wayback/available?url=https%3A%2F%2Fsubspacecodes.uni-bayreuth.de%2Ftable%2F8%2F7%2F4%2F3%2F&timestamp=20261213) was [dated 2025-09-08 08:24:04 UTC](https://web.archive.org/web/20250908082404id_/http://subspacecodes.uni-bayreuth.de/table/8/7/4/3/). I retrieved it between 2026-12-13T22:17:50Z and 2026-12-13T22:17:54Z (HTTP 200). It matches `table-snapshot.html` byte for byte and the digest in `RECORD.md`. The largest lower entry was 16814136 and the smallest upper entry was 17076801. The restricted ceiling 16781961 assumes a full lifted MRD code. This construction deletes graphs before augmentation.

The [dual lookup](https://archive.org/wayback/available?url=http%3A%2F%2Fsubspacecodes.uni-bayreuth.de%2Ftable%2F8%2F7%2F4%2F4%2F&timestamp=20261213) returned no capture. The archive API reported timeouts on alternate queries for HTTP k=3. Orthogonal complementation preserves size and distance. I searched both k = 3 and k = 4 as one record.

### Prior work and derivations

[Honold and Kiermaier, §§5–6, Theorem 4(iii)](https://arxiv.org/pdf/1504.06688#page=31) already give the construction framework. Their general extension adds q² + 1 = 65 planes meeting the special solid in a line. Counting `codes/hk8.json` independently gives 14680576 retained graphs, 2133495 planes meeting it in a point and 2079 distinct line entries. The 585 right points use 10 option indices. The larger simultaneous extension accounts for the entire gain. Relabeling, field automorphisms and duality preserve cardinality.

I applied Kurz (7.8) and its dual to nearby bounds in (7.3), (7.4), (7.7) and the [cited collection](https://doi.org/10.5281/zenodo.25161089). Hyperplane restriction from length eight gives 2097692 by averaging. Quotienting four-spaces at a point gives ⌈68739215937/(8⁴+1)⌉ = 16777939. Applying both operations to length-nine four-spaces, rounding up after each and taking the better order, gives 2097180. None forces the claim. The collection as initially checked through [v1.2](https://doi.org/10.5281/zenodo.25166109) lists no matching length-seven result.

A full Singer orbit has size 299593 because 7 is prime and a stabilizing scalar outside the base field would generate the entire extension. The packing ceiling is exactly 57 orbits. One fewer gives only 16777208. A competitive cyclic construction would therefore solve the q-Fano problem, still listed as open in [November 2026](https://arxiv.org/pdf/2611.30333#page=1).

### Search from 2024-12-13 through 2026-12-13

I checked [2502.12518](https://arxiv.org/pdf/2502.12518) Tables I–II, [2507.07842](https://arxiv.org/pdf/2507.07842) Tables 1–2, [2508.01258](https://arxiv.org/pdf/2508.01258) Table 11, [2508.03196](https://arxiv.org/pdf/2508.03196) Table 1, [2510.27071](https://arxiv.org/pdf/2510.27071) Table 5 and [2609.24239](https://arxiv.org/pdf/2609.24239) Table 1. Their new bounds concern longer lengths. The first paper uses the target as an ingredient. [Kumar and Singh, Example 3.5](https://doi.org/10.65908/gja.2026.8503.1041) also uses the formula giving 16814136.

Web, DataCite and Crossref searches covered “constant dimension codes”, “subspace codes” and q-analogs of the Fano plane. I also searched the web for “16816150” with “subspace codes”, “A_8(7,4;3)” and “A_8(7,4;4)”. I found no independent tie or improvement. Index and abstract searches cannot exclude unpublished work or unindexed tables.

GitHub searches included “constant dimension codes”, “subspacecodes”, “expurgation” with “subspace”, and “7,4;3” with “subspace”. [The related plane repository](https://github.com/jboisclair1/constant-dimension-codes) uses a different field and had no releases. The [VerifyHash release](https://github.com/verifyhash/record-subspace-code-a2-8-4-4-5005/releases/tag/v1.0.0) and its [record releases](https://github.com/verifyhash/coding-theory-records/releases) supplied no matching result. I found none in the public [Trophy Case](https://github.com/elder-plinius/V3R1T4S/blob/main/TROPHY_CASE.md), [known-knowns tree](https://github.com/elder-plinius/V3R1T4S/tree/main/known-knowns), [releases](https://github.com/elder-plinius/V3R1T4S/releases) or titles, bodies and branch names of [519 open](https://github.com/elder-plinius/V3R1T4S/pulls?q=is%3Apr+is%3Aopen) and [870 closed](https://github.com/elder-plinius/V3R1T4S/pulls?q=is%3Apr+is%3Aclosed) pull requests.

### First-party archive check

The local modification time on `codes/hk8.json` is 2026-12-13T22:15:36.520180Z. That timestamp establishes no public priority. The [collection](https://zenodo.org/api/records/25161089) redirected to v1.2 at 2026-12-13T22:17:54Z. [Zenodo](https://zenodo.org/api/records/25167942) records v1.3 creation at 2026-12-13T22:17:56.087890Z and [DataCite](https://api.datacite.org/dois/10.5281/zenodo.25167942) records registration at 2026-12-13T22:17:58.000Z. At 2026-12-13T22:30:25Z the collection redirected to [v1.3](https://doi.org/10.5281/zenodo.25167942).

I verified the [download](https://zenodo.org/api/records/25167942/files/codes-and-proofs-v1_3.zip/content) against its published SHA-256. Its witness and `codes/hk8.json` match byte for byte (45610 bytes, SHA-256 `ff861e87547172ee3c8cf35877b2296e6beb70c7b996e4c83ab9bcc6422c4c51`). The archive manifest confirms the digest, and its certificate and [guide](https://zenodo.org/api/records/25167942/files/README_v1_3.md/content) both report 16816150.

I retain the novelty pass for the original result archived in v1.3. The dataset has the same contributor and collection cited in `REPRODUCE.md` and preserves this exact witness. [Submission guidance](https://github.com/elder-plinius/V3R1T4S/blob/main/kit/SUBMIT.md) allows first-party archives as evidence. I count the deposit and this claim once when applying the [strict improvement rule](https://github.com/elder-plinius/V3R1T4S/blob/main/kit/RUN.md). The gain over v1.3 itself is zero. A claim of a further improvement over that public record would fail.

pass: true
