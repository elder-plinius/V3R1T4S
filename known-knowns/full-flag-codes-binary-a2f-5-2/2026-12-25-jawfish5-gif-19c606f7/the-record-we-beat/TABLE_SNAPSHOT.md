# Record snapshot: A^f_2(6, 6)

This package compares only one cell: the best published lower bound for A^f_2(6, 6), the largest set of full flags of F_2^6 with pairwise injection (Grassmann) distance at least 6. Partial win p1 of full-flag-codes-binary-a2f-5-2 asks for at least 225.

## Fetches (plain requests, one each)

| when (UTC) | URL | HTTP | sha256 of the bytes fetched |
|---|---|---|---|
| 2026-12-25T14:04:38Z | https://arxiv.org/pdf/2005.04768 | 200 | 2e6685095b055d53b25b1bafc6862fd6904d6b91cbd7b3af9d0064c176bd8d6c |
| 2026-12-25T14:04:37Z | https://arxiv.org/pdf/2112.11766 | 200 | e5e7d26241752625825f9a5441fa1b8bfc8b65fd1832b887f2222fd7b502a069 |

The UTC times are the Date response headers of each fetch.

## Selected response headers

https://arxiv.org/pdf/2005.04768

    HTTP/2 200
    content-type: application/pdf
    last-modified: Mon, 23 Jan 2023 04:59:53 GMT
    content-disposition: inline; filename="2005.04768v3.pdf"

https://arxiv.org/pdf/2112.11766

    HTTP/2 200
    content-type: application/pdf
    last-modified: Tue, 22 Dec 2026 06:29:02 GMT
    content-disposition: inline; filename="2112.11766v4.pdf"

## Extracted cells

- S. Kurz, Bounds for flag codes, arXiv:2005.04768v3 (Des. Codes Cryptogr. 89 (2021) 2759-2785). Section 4: an ILP with a prescribed Singer group "admits a solution of cardinality 224", so "224 <= A^f_2(6, 6) <= 651"; the upper bound is later improved to 567. Summary: "The inequalities 224 <= A^f_2(6, 6) <= 567".
- S. Kurz, Constructions and bounds for subspace codes, arXiv:2112.11766v4, dated 21.12.2026. Section 9.2, Table 9.2 lists the upper bound 567 for n = 6, d = 6 (tables taken from the bounds paper). The section asks, as a research problem, to "Find improved lower and upper bounds for A^f_q(n, d)." It does not raise the lower bound 224.
- Published lower bound compared against: 224. This package: 378.

## V3R1T4S repository check (2026-12-25)

- elder-plinius/V3R1T4S, last push 2026-12-18T13:00:06Z: no known-knowns folder for full-flag-codes-binary-a2f-5-2.
- All 1,444 open and closed pull requests were listed; none concerns this problem.

## Literature sweep of 2025-2026 flag-code papers (contributor text, unverified)

Four papers whose publisher pages did not load directly were checked through their abstracts, introductions, section outlines and conclusions (ScienceDirect pages via a scraping service; the University of Alicante repository copies of the two Springer papers), plus arXiv:

1. R. Kumar and S. K. Singh, Generalized orbital construction of optimum distance flag codes, Finite Fields Appl. 118 (2027) 102933, doi 10.1016/j.ffa.2026.102933. Constructs optimum-distance flag codes (maximum possible flag distance) of a particular type vector by lifting orbit subspace codes of maximum distance; the cardinalities are the maximum allowed for optimum-distance codes, of spread size. For full flags of F_q^6 the maximum distance is floor(6^2/4) = 9, not 6. No bound on A^f_2(6, 6) is discussed.
2. J. Jia and Y. Chang, Cardinality-consistent flag codes with larger cardinality, Finite Fields Appl. 110 (2026) 102750, doi 10.1016/j.ffa.2025.102750. Constructs optimum-distance flag codes of the (generalized) full admissible type (1,...,k,n-k,...,n-1) with cardinality sum_{i=1}^{s-1} q^{ik+h} + 1, cardinality-consistent codes of distances D(t,n) - 2l from partial spreads and sunflowers, and cyclic flag codes from subspace polynomials. "Larger cardinality" is relative to earlier cardinality-consistent constructions. The abstract, introduction, section outlines and conclusions do not mention A^f_2(6, 6) or the value 224; the full text is paywalled and was not read line by line. The same authors' later preprint arXiv:2601.08144 (Cardinality-consistent flag codes with longer type vectors) cites this paper and ends by saying that full flag codes with increased cardinality remain future research.
3. C. Alonso-Gonzalez and M. A. Navarro-Perez, Distance distribution of cyclic orbit flag codes, Des. Codes Cryptogr. 93 (2025) 4433-4459, doi 10.1007/s10623-025-01680-2 (repository copy read in full). Characterizes optimal full-length cyclic orbit flag codes (best distance for the largest orbit) and computes their distance distributions, also for unions of orbits. Examples use q = 2, n = 5 and F_2^7. It cites Kurz's bounds paper but reports no value of A^f_2(6, 6); the conclusions list lower distances as future work.
4. C. Alonso-Gonzalez and M. A. Navarro-Perez, Motzkin Paths Associated with Flag Codes, Math. Comput. Sci. 20 (2026) 13, doi 10.1007/s11786-026-00630-y (repository copy read in full). Defines the set of Motzkin paths associated with a flag code, a combinatorial invariant used to characterize optimum-distance and consistent flag codes and to count the distance vectors possible for a prescribed minimum distance. No code sizes for A^f_2(6, 6).

None of the four proves or constructs A^f_2(6, 6) >= 378, or any value above 224. As far as this sweep and Kurz's survey of 21 Dec 2026 show, 224 is still the best published lower bound for A^f_2(6, 6).

The pages themselves are not included (third-party content). Anyone can re-fetch the URLs above.
