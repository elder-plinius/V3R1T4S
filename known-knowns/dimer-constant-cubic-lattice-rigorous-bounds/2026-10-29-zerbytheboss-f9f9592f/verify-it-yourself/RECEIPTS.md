# Receipts: Standalone Exact-Arithmetic Verification Output

Command:
```sh
sh verify-it-yourself/run_checks.sh
```

Output (8-core Apple Silicon macOS, peak RSS 345.8 MB, wall time 23.67 s):
```
[Z^4 (2,2,2)] Verified ALL 5 sectors (256/256 states) in 0.03s:
  Sector 0 (dim= 1): max_ratio=272/1 -> lambda_4 <= 0.35036263 (ceil 0.350363)
  Sector 1 (dim= 8): max_ratio=1856/1 -> lambda_4 <= 0.47038618 (ceil 0.470387)
  Sector 2 (dim=28): max_ratio=6752/1 -> lambda_4 <= 0.55109963 (ceil 0.551100)
  Sector 3 (dim=56): max_ratio=12288/1 -> lambda_4 <= 0.58852365 (ceil 0.588524)
  Sector 4 (dim=70): max_ratio=19137337248/1361010 -> lambda_4 <= 0.59694809 (ceil 0.596949)
  Sector 4 certificate exact match: True; negative controls PASS
[3D Monomer-Dimer h_3 (4,4)] Verified all 805 orbits (65536/65536 states) in 0.31s:
  max_ratio=815979811484404520/2809221419935 -> h_3 <= 0.786202345163 (ceil 0.7862023452)
  exact match: True; negative controls PASS
[3D (5,5) Dimers] Verified ALL 13 sectors (33,554,432/33,554,432 states, spotcheck=True) in 23.19s:
  Sector  0 (orbits=    1, p0  ): max_ratio=7623/1 -> lambda_3 <= 0.17877851 (ceil 0.178779)
  Sector  1 (orbits=    1, p0  ): max_ratio=137223/1 -> lambda_3 <= 0.23658725 (ceil 0.236588)
  Sector  2 (orbits=    4, p0  ): max_ratio=1337879/1 -> lambda_3 <= 0.28213192 (ceil 0.282132)
  Sector  3 (orbits=   24, p0  ): max_ratio=9359487/1 -> lambda_3 <= 0.32103802 (ceil 0.321039)
  Sector  4 (orbits=  102, p0  ): max_ratio=47964249/1 -> lambda_3 <= 0.35371933 (ceil 0.353720)
  Sector  5 (orbits=  388, p0  ): max_ratio=192664567/1 -> lambda_3 <= 0.38152922 (ceil 0.381530)
  Sector  6 (orbits= 1252, p0  ): max_ratio=643620075/1 -> lambda_3 <= 0.40565238 (ceil 0.405653)
  Sector  7 (orbits= 3320, p0  ): max_ratio=1874270907/1 -> lambda_3 <= 0.42702971 (ceil 0.427030)
  Sector  8 (orbits= 7374, p0  ): max_ratio=3704478199/1 -> lambda_3 <= 0.44065616 (ceil 0.440657)
  Sector  9 (orbits=13868, p0  ): max_ratio=6513052215/1 -> lambda_3 <= 0.45194148 (ceil 0.451942)
  Sector 10 (orbits=22108, p1  ): max_ratio=4610782777511728/1000049 -> lambda_3 <= 0.44503229 (ceil 0.445033)
  Sector 11 (orbits=30064, p1  ): max_ratio=5638407468885284/929058 -> lambda_3 <= 0.45052903 (ceil 0.450530)
  Sector 12 (orbits=35070, cert): max_ratio=9197967247948570/1407434 -> lambda_3 <= 0.45200960 (ceil 0.452010)
  Sector 12 certificate exact match: True (orbit 53); negative controls PASS
ALL CERTIFICATES VERIFIED IN EXACT ARITHMETIC (23.62s): PASS
PASS
```

## Regression Receipt (`c_bound_num = "1"` with refreshed `SHA256SUMS`)
Mutating only `c_bound_num` to `"1"` in a temporary copy of `object/dimer_3d_5_5_certificate.json` and regenerating `SHA256SUMS` produces exit code `1` and terminal `FAIL`:
```
VERIFICATION FAILED: 3D (5,5) Sector 12 Collatz-Wielandt inequality FAILED (35070 orbits failed, first_fail=0): recomputed max ratio 9197967247948570/1407434 > claimed 1/1407434
FAIL
```
