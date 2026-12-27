# Prior-art check for Finnis-Sinclair iron Fe_74

Checked 19 Dec 2026 (about 16:20-16:40 UTC). No source found lists a Finnis-Sinclair Fe_74 structure (1986 modified Fe
parameters) below -266.6987191961 eV.

- Live Cambridge Cluster Database FS_Fe table (sha256 0f1edac7...79e6, re-fetched 2026-12-19T16:36:11Z): N = 74 is
  -266.6987191961 eV, Cs.
- V3R1T4S pull request #365, "[claim] ccd-finnis-sinclair-mo-fe-clusters: 11 Finnis-Sinclair Mo and Fe putative global
  minima (Mo_75, Mo_90, Fe_86, Fe_87, Fe_90, Fe_91, Fe_92, Fe_96, Fe_97, Fe_98, Fe_100) and 196-cluster audit (p1)",
  opened 2026-10-17T23:01:48Z, open when checked. It claims no Fe_74 improvement. Its p1 audit states that every posted
  CCD Fe point file lowers by at most 1.0e-10 eV on polishing, consistent with our polish of posted Fe_74 (drop 3.9e-11 eV).
  A GitHub search of V3R1T4S issues and pull requests for "finnis" and for "sinclair" (2026-12-19) returns only PR #365,
  and the newest pull request is #1512, so no later Finnis-Sinclair claim exists.
- Y. Yang, X. Xu, C. He, Y. Wang, Y. Wen, "Cluster-based niching differential evolution algorithm for optimizing the
  structure of Fe clusters", Comput. Mater. Sci. 149 (2018) 416-423. Table 2 (FS Fe, 1986 modified parameters):
  Fe_74 = -266.6987 eV (Cs), the CCD value. (The same table gives Fe_75 = -270.7753 eV, below the CCD value, so that
  size is prior art; Fe_74 is not improved there.)
- Y. Yang et al., "Structural Determination and Hierarchical Evolution of Transition Metal Clusters Based on an Improved
  Self-Adaptive Differential Evolution with Neighborhood Search Algorithm", J. Chem. Inf. Model. 63 (2023) 6727,
  doi:10.1021/acs.jcim.3c01331. Supporting information Table S6 (Fe, N = 3..200): Fe_74 = -266.6987 eV (Cs), matching the
  CCD table.
- T.-D. Liu, T.-E. Fan, J.-W. Zheng, G.-F. Shao, Q. Sun, Y.-H. Wen, "Structural optimization of Fe nanoclusters based on
  multi-populations differential evolution algorithm", J. Nanopart. Res. 18 (2016) 77, doi:10.1007/s11051-016-3361-x.
  The abstract says: "Two lower-energy structures of Fe_n clusters (N = 83 and 84) have been discovered." The full text
  is paywalled and was not seen, so an unreported Fe_74 improvement inside it cannot be fully excluded; nothing in the
  abstract or in the later Yang et al. tables points to one.
- arXiv:1708.00096 (force-biased Monte Carlo study of Fe, Ni and Cu clusters with the Finnis-Sinclair potential for Fe):
  N = 5 to 60 only; it does not cover N = 74.
- V3R1T4S repository at commit f74d96a: no accepted result under known-knowns for this target.

Limits: best-effort search of these sources, not an exhaustive literature crawl; unpublished results cannot be ruled out.
