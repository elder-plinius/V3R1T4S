# Record beaten — Whirlwind M0 XOR count

Primary status page (bank status_source):
- URL: https://tosc.iacr.org/index.php/ToSC/article/view/13012
- Panel NOVELTY fetch (one plain request, no retry): 2026-11-28T20:55:04Z, HTTP 200, redirected to /ToSC/en/article/view/13012, sha256 8e93946d7c7e337513d5dfc9388ad0f8dc728e42718590c1297814db3533ad81.
- Extracted cell (abstract, quoted by NOVELTY): "For Whirlwind M0, we obtain two implementations with 159 XOR counts (8% better than Yuan et al. at FSE 2025) and depth 17".
- Paper: Buji Xu and Xiaoming Sun, "Utilizing Circulant Structure to Optimize the Implementations of Linear Layers", IACR Transactions on Symmetric Cryptology 2026(2), DOI 10.46586/tosc.an2i89ylpgf9.

Earlier scout fetch of the same URL (for the run's data/ snapshot; not reused as the panel comparison): 2026-11-28T20:23:30Z, HTTP 200, sha256 4dc2ce0701c72ece99c16794854a97254dfe3658cb4344fcbe59d7da00431687. The HTML differed (dynamic page); the extracted 159 figure did not.

Supporting sources fetched in the same scout (one request each, User-Agent "V3R1T4S-run (research; contact via repo)"):
- arXiv PDF https://arxiv.org/pdf/2511.18226 at 2026-11-28T20:23:31Z, HTTP 200, sha256 85951f3006725dc6b1ee91396bf1ee755bb9ff45f25d7f4e7816c3fe16f76a4a. Table 4 s-XOR "Ours": Whirlwind M0 159*, M1 169*; earlier columns 183/183/173 for M0.
- ePrint 2026/2520 https://eprint.iacr.org/2026/2520 at 2026-11-28T20:23:31Z, HTTP 200, sha256 37ef33b361529635d6f3b7476d5bb4b8a82db766ee322f90a61abb1247e473b3. Abstract: "a 172-step g-XOR implementation for Whirlwind M0 and a 170-step implementation for Whirlwind M1".
- NIST circuit-complexity list https://csrc.nist.gov/Projects/circuit-complexity/list-of-circuits at 2026-11-28T20:23:32Z, HTTP 200, sha256 0d0d1674febf926903886c81e6b7b70ea545b5ab8c500deb908f3ef0cf028364. WhirlwindM0: external 183, repo 185.
- Reference matrix https://raw.githubusercontent.com/rub-hgi/shorter_linear_slps_for_mds_matrices/master/matrices_bp_format/Whirlwind_M0.txt at 2026-11-28T20:23:30Z, HTTP 200, sha256 4c62fb3f3f27cc3c385545c5cc50a991ba46b226169437280eea0ba143187718 (byte-identical on the panel's independent refetch at 2026-11-28T20:55:05Z).

Code of record: https://github.com/DerryAlex/circulant_synth commit 73ff05008ae1d9445a69bc792653726cdccdca5b, results/size/Whirlwind_M0.txt (159 in-place ops).

Bar used for this cell: 159. This package's object has 153 two-input XOR gates.
