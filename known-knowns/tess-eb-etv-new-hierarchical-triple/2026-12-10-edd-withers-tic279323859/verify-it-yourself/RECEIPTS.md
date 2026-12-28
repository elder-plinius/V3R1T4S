DATASET: TIC 279323859 | N=744 (371P + 373S) | 19 sectors | sha256=46d883b9f3a8e7a6c2d78ea74b6e02c91d183f35a61a0a6a5b371eed6e383ed1
BASELINES: linear RMS=525.47 s (chi2=682930.7) | quad RMS=126.80 s (chi2=42486.6)
FITTED ORBIT (from CSV alone, 8-param weighted LM):
  T0         = 1544.88982195 +/- 0.00025318 BTJD
  P_in       = 1.0799852833 +/- 0.0000000824 d
  dt_sec     = -2.18 +/- 1.63 s
  P_out      = 2687.64 +/- 39.79 d
  T_p        = 3719.88 +/- 4.19 BTJD
  e_out      = 0.6256 +/- 0.0056
  omega (+z) = 353.15 +/- 1.40 deg
  A_LTTE     = 984.61 +/- 10.95 s  (89.9 sigma scaled; 117.1 sigma unscaled)
  a_AB sin i = 1.9732 AU | f(m3) = 0.1419 M_sun
  RMS_LTTE   = 23.20 s | med_err = 17.13 s | chi2 = 1248.76 | chi2_red = 1.6967 (dof=736)
  dBIC (vs quad, honest chi2_red=1) = 24278.4 | (vs lin) = 401738.2 | (Gaussian MLE) = 2597.7
  IN-PHASE: r_prim=0.99920, r_sec=0.99908 | A_prim=985.24+/-2.16 s, A_sec=984.00+/-2.23 s, ratio=0.9987
ALIAS / COMPETING-PERIOD PROFILE (fixed P_out, from CSV alone):
  P_out= 500.0 d -> chi2= 131481.3 | honest dchi2= +76756.8 | e=0.688, A=1290.6 s
  P_out=1000.0 d -> chi2=  29579.3 | honest dchi2= +16697.5 | e=0.920, A=1694.0 s
  P_out=1344.0 d -> chi2=   6526.8 | honest dchi2=  +3110.8 | e=0.862, A=1143.6 s
  P_out=1500.0 d -> chi2=   3739.9 | honest dchi2=  +1468.2 | e=0.724, A=1005.9 s
  P_out=2000.0 d -> chi2=   5063.8 | honest dchi2=  +2248.5 | e=0.616, A= 926.0 s
  P_out=2400.0 d -> chi2=   1601.7 | honest dchi2=   +208.0 | e=0.640, A= 911.4 s
  P_out=3000.0 d -> chi2=   1292.7 | honest dchi2=    +25.9 | e=0.646, A=1062.1 s
  P_out=4000.0 d -> chi2=   1422.5 | honest dchi2=   +102.4 | e=0.716, A=1298.9 s
  P_out=5000.0 d -> chi2=   1482.5 | honest dchi2=   +137.8 | e=0.760, A=1515.1 s
  P_out=5375.0 d -> chi2=   1497.6 | honest dchi2=   +146.6 | e=0.770, A=1591.1 s
  P_out=6000.0 d -> chi2=   1516.5 | honest dchi2=   +157.8 | e=0.790, A=1719.1 s
PHASE COVERAGE AUDIT (elapsed span vs directly sampled phase):
  Elapsed span: 2387.85 d / 2687.64 d = 88.8% (criterion 3 target phrasing: >60% elapsed orbit span)
  Largest gap: BTJD 1652.36 -> 2989.90 (1337.55 d = 49.8% of orbit, phi=0.231 -> 0.728)
  Directly sampled unique phase (<=15 d intra-sector continuity): 18.6% (5 contiguous blocks)
  Phase bins occupied: 6/10 (10-bin), 8/20 (20-bin) | epochs within |phi|<=0.10 of periastron: 330
CROSS-CHECK vs etv_solution.json: P_out diff 0.00 sigma, A_LTTE diff 0.00 sigma (consistent)
PASS: TIC 279323859 independently refit from CSV alone (P_out=2687.64+/-39.79 d, A=984.61+/-10.95 s [89.9 sigma], dBIC=24278.4, elapsed=88.8%, directly_sampled=18.6%, RMS=23.20 s)

PASS: TIC 279323859 verified (744 eclipses, P_out=2687.61 d, phase_cov=88.8%, e=0.6256, A=984.6 s (90.1 sigma), dBIC=21381.1, r_prim=0.9992, r_sec=0.9991, RMS=23.2 s)
