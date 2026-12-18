# Receipts (real output, 2026-12-09)

## sh verify-it-yourself/run_checks.sh (no archive)
```
integrity: all files match SHA256SUMS
table row -294.896: bar -295.0765000, E - bar = -3.4847501
table row -296.677327164: bar -296.6776257, E - bar = -1.8836244
table row -294.6224149903317: bar -294.6227136, E - bar = -3.9385366
table row -278.5075: bar -278.5357500, E - bar = -20.0255001
table row -274.157: bar -274.1905000, E - bar = -24.3707501
literature -298.0692: bar -298.2312500, E - bar = -0.3300001
manifest E = -298.56125011189005
margin check passed
note: V3R1T4S_MPS_TAR not set, so the 0.36 GB state was not re-evaluated (integrity and margin checks only)
PASS
```

## full check with V3R1T4S_MPS_TAR and V3R1T4S_PYTHON (block2 0.5.4), 2026-12-09T08:37:54Z to 08:39:53Z
```
integrity: all files match SHA256SUMS
table row -294.896: bar -295.0765000, E - bar = -3.4847501
table row -296.677327164: bar -296.6776257, E - bar = -1.8836244
table row -294.6224149903317: bar -294.6227136, E - bar = -3.9385366
table row -278.5075: bar -278.5357500, E - bar = -20.0255001
table row -274.157: bar -274.1905000, E - bar = -24.3707501
literature -298.0692: bar -298.2312500, E - bar = -0.3300001
manifest E = -298.56125011189005
margin check passed
archive sha256 matches
MPS CLEAN_M800 n_sites 144 bond dim 800 order diag
N (norm) 0.9999999999999507
E_A -298.56125011189005
E_C -298.5612501118903 C-A -2.2737367544323206e-13
E_D -298.56125011189005 D-A 0.0
CHECK: AGREE E = -298.56125011189005
table row -294.896: bar -295.0765000, E - bar = -3.4847501
table row -296.677327164: bar -296.6776257, E - bar = -1.8836244
table row -294.6224149903317: bar -294.6227136, E - bar = -3.9385366
table row -278.5075: bar -278.5357500, E - bar = -20.0255001
table row -274.157: bar -274.1905000, E - bar = -24.3707501
literature -298.0692: bar -298.2312500, E - bar = -0.3300001
manifest E = -298.56125011189005
re-evaluated E = -298.56125011189005 matches the manifest
margin check passed
full check: state re-evaluated
PASS
```
