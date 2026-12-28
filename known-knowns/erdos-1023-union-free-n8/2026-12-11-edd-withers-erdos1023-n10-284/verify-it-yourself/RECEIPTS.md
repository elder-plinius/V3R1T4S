# Verification Receipts

- **Object file:** `object/union_free_n10_284.txt`
- **Object SHA-256:** `07100a5e98aff8335453cf6e7bdbd6b82cbc4fbeb2f2b9f548f03082451d44bf`
- **Primary verifier:** `verify-it-yourself/verify.py` (pure-Python frozenset verifier; brute-force self-tests `a(1..3) = 1, 2, 4` + 4 negative controls; checks distinctness, non-emptiness, universe `{1..10}`, union-freeness, and cardinality `284`).
- **Secondary independent verifier (run during discovery & Skeptic 1):** standalone 10-bit integer bitmask verifier + exhaustive subset enumeration (`0` violations across all 284 sets; `8/8` tampered witnesses rejected).
