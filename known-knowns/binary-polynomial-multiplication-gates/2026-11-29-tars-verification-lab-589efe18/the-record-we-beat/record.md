# Record beaten: M(18), binary polynomial multiplication (two-input AND/XOR gates)

Bank status_source (NIST Circuit Complexity, list of circuits):
- URL: https://csrc.nist.gov/Projects/circuit-complexity/list-of-circuits
- Author fetch 2026-11-29T10:37:01Z, HTTP 200, sha256 ed049b741ba01aacdd8b71bd74be701530817ca0718908aff5e2f498c6ad8dcb; panel NOVELTY fetch 2026-11-29T10:58:47Z, HTTP 200.
- Extracted cell: "18 SLP , Graph 195 259 454 8 1" (454 gates).

Find and Peralta 2019 (open-access text), Table 5:
- URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC6774206/ ; fetch 2026-11-29T10:37:37Z, HTTP 200, sha256 7978868c173c60a61e2c0a29a01cb96c355db7e74652940493b7d8985e082774.
- Extracted row: "18 438 438 10 9 1" (n, s_CH, s_K, d_CH, d_K, alg): Cenk-Hasan 438, Find-Peralta 438.

Find-Peralta circuits: https://www.cs.yale.edu/homes/peralta/CircuitStuff/BinPolMult.tar.gz ; fetch 2026-11-29T10:39:13Z, HTTP 200, sha256 b2b6047cc6e191eac58be51284a1dd8b1954a277d4d76884925f89e3c5f3cf1c; s_18_m_1.opt.rem recounts to 438 (162 AND, 276 XOR).

Bernstein table: https://binary.cr.yp.to/m.html ; fetch 2026-11-29T10:37:01Z, HTTP 200, sha256 cb23dcd6f65dc44677e21f37db4fc9b71a8bfda730fc2bbc1c017e98d7768a3c; row "18 456 2000.08 Bernstein".

De Piccoli-Visconti-Rizzo 2020 (JCEN 10, 197-210, DOI 10.1007/s13389-019-00210-w):
- ePrint PDF https://eprint.iacr.org/2018/091.pdf: agent fetches 2026-11-29T10:37:53Z and 13:49:44Z returned HTTP 403 (not retried; no sha256 available). Read by hand by the repo owner (human) 2026-11-29 14:49, confirmed first-hand 14:51 Europe/Zurich: Table 2 smallest n = 24, no n = 18 value.
- Author manuscript https://air.unimi.it/bitstream/2434/640967/2/26_AV_PolynomialProduct.pdf: panel fetch 2026-11-29T10:58:07Z, HTTP 200, sha256 c99f686c0933275bfb42d090f0ac18fd81131d7761b844097ae31ca3793e148f; Table 2 rows start at n = 24, no n = 18.
- Version of record not read first-hand (caveat kept by the gate).

Bar = 438. Object = 433.
