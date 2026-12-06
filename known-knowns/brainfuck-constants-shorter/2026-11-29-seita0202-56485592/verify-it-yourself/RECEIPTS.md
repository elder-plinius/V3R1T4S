# Verification receipts

Run UTC: `2026-11-29T15:42:40Z`
Command (from package root): `sh verify-it-yourself/run_checks.sh`

```text
== 1. object byte-exactness and alphabet
bytes: 18
alphabet: valid (+-<>[] only, 18 instructions)
== 2. interpreter check + agreement with object/expected.txt and object/metadata.json
PASS len=18 value=183 steps=1083 ptr=5 minptr=0 maxptr=6 mincell=0 maxcell=183
checker output matches expected.txt and metadata.json on all fields
== 3. corruption self-test (the checker must reject a mutated object)
corrupted object -> FAIL underflow at step 1: cell 0 would go below 0 (wrapping relied on)
corruption correctly rejected
PASS
```

Exit status: `0`.
