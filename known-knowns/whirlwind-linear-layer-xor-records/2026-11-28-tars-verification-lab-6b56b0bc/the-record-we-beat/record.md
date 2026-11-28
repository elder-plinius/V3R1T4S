# Record beaten — Whirlwind M1 XOR count

Primary status page (bank status_source):
- URL: https://tosc.iacr.org/index.php/ToSC/article/view/13012
- Panel NOVELTY fetch (one plain request, no retry): 2026-11-28T21:10:33Z, HTTP 200, sha256 5a01646a18ac6470305247a9a5b354bc5f4b699de286e91cb59a55dceaa3df7d.
- The landing page states the M0 count (159) and does not print the M1 Table 4 row.

Final ToSC PDF (the table cell itself), fetched separately, not a retry of a blocked page:
- URL: https://tosc.iacr.org/index.php/ToSC/article/download/13012/12590
- Panel NOVELTY fetch: 2026-11-28T21:13:14Z, HTTP 200, application/pdf, sha256 b35ed346d291698e4756f32644457352060995805e98045970b5cea7a631ded9.
- Extracted cell, Table 4 row: "Whirlwind M1 [BNN+10] 32 | 180 | 190 | 181 | 169*" (g-XOR LXZZ21 180; s-XOR XZL+20 190, YWS+24 181, Ours 169, * = state of the art).
- Paper: Buji Xu and Xiaoming Sun, "Utilizing Circulant Structure to Optimize the Implementations of Linear Layers", IACR Transactions on Symmetric Cryptology 2026(2), DOI 10.46586/tosc.an2i89ylpgf9. Final version dated 2026-06-02.

Earlier scout fetch of the status_source (run 2026-11-28-2023, reused as this run's data/ snapshot): 2026-11-28T20:23:30Z, HTTP 200, sha256 4dc2ce0701c72ece99c16794854a97254dfe3658cb4344fcbe59d7da00431687. The HTML differed (dynamic page).

Supporting sources from that scout (one request each, User-Agent "V3R1T4S-run (research; contact via repo)"):
- arXiv PDF https://arxiv.org/pdf/2511.18226 at 2026-11-28T20:23:31Z, HTTP 200, sha256 85951f3006725dc6b1ee91396bf1ee755bb9ff45f25d7f4e7816c3fe16f76a4a (NOVELTY also refetched; same Table 4 M1 row 169*).
- ePrint 2026/2520 https://eprint.iacr.org/2026/2520 at 2026-11-28T20:23:31Z, HTTP 200, sha256 37ef33b361529635d6f3b7476d5bb4b8a82db766ee322f90a61abb1247e473b3. Abstract: "a 172-step g-XOR implementation for Whirlwind M0 and a 170-step implementation for Whirlwind M1".
- NIST circuit-complexity list https://csrc.nist.gov/Projects/circuit-complexity/list-of-circuits at 2026-11-28T20:23:32Z, HTTP 200, sha256 0d0d1674febf926903886c81e6b7b70ea545b5ab8c500deb908f3ef0cf028364. WhirlwindM1: external 190, repo 187.
- Reference matrix https://raw.githubusercontent.com/rub-hgi/shorter_linear_slps_for_mds_matrices/master/matrices_bp_format/Whirlwind_M1.txt at 2026-11-28T20:23:31Z, HTTP 200, sha256 d638403f3bef4606cdb323c285101cc2a2cf6146b128e6f40c81d3e64666140a (byte-identical on the panel's independent refetch at 2026-11-28T21:10:34Z).

Code of record: https://github.com/DerryAlex/circulant_synth commit 73ff05008ae1d9445a69bc792653726cdccdca5b, results/size/Whirlwind_M1.txt (169 in-place ops), reproduced as how-we-built-it/repo_M1_169.slp.

Bar used for this cell: 169. This package's object has 158 two-input XOR gates.
