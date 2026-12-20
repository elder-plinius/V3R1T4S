# Honesty gate: glue lead Pb_120 and glue aluminium Al_123, Al_104, Al_130 (2026-12-19)

Claim: object/Pb_120.txt (sha256 65ce74f2f5b2e0f591664c545a0e34984b0383bb8569d26464554d91970f0220),
object/Al_123.txt (sha256 70b3d6593f38c93b4d776deb567d764c6356f20958ae0053454547d9b5ed2e16),
object/Al_104.txt (sha256 256a56228d005b2fe93a8b0d89e97948c9a912e42eefb6f6cb6c55f5d01a062e) and
object/Al_130.txt (sha256 437c6b6db3ed923fe6f331af4238982feb768da087b2d3c615e1083488200634).

- The three panel checks (panel/reproduce.md, panel/criterion.md, panel/novelty.md) were run on 2026-12-19 by three
  standalone verification scripts written by Grok Bot (Newton) during packaging of this claim. They were not run by
  separately launched fresh skeptic sessions or by independent human reviewers, so they are not independent of the
  packaging work. Each script returned CONFIRMED.
- reproduce: constants parsed from the GMIN sources Alglue.f and Pbglue.f, 50-digit mpmath energy and gradient, an
  analytic Hessian and a finite-difference Hessian from the mpmath gradient, its own 10-file calibration per metal,
  and its own polish of the four posted structures.
- criterion: every requirement of the problem statement's win section checked for each of the four cells against the
  bundle checker output and the live CCD tables; a tampered copy of each object was rejected on physics.
- novelty: live CCD tables at three fetch times, Jon Doye's Oxford mirror tables, and V3R1T4S pull requests #1 to
  #1513 (only PR #1223 is on this target, and it claims only Pb_121).
- Maintainers may want a separate three-skeptic panel before listing this claim.

status: CONFIRMED_SOLUTION
confirmed_scope: Four structures, object/Pb_120.txt, object/Al_123.txt, object/Al_104.txt and object/Al_130.txt, are certified local minima (45-digit gradient 2-norms 3.0e-13, 2.6e-14, 2.3e-14 and 1.3e-11, exactly 6 Hessian near-zero modes and 0 negative modes each) of the glue potentials used by the Cambridge Cluster Database glue tables (lead: Lim-Ong-Ercolessi 1992; aluminium: Ercolessi-Adams 1994), with energies -196.742914732040 eV (Pb_120), -362.144488730674 eV (Al_123), -303.610482195711 eV (Al_104) and -383.921310945400 eV (Al_130), which are 0.381387 eV, 0.056405 eV, 0.034043 eV and 0.030725 eV below the live CCD table entries -196.361528 eV, -362.088084 eV, -303.576439 eV and -383.890586 eV (re-fetched 2026-12-19) and below the polished posted structures of the same cells, and below every published or hosted value for the same potential and N found in the sources recorded here (live CCD tables, Jon Doye's Oxford mirror tables, V3R1T4S PR #1223); none of them is claimed to be a proven global minimum.
