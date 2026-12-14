# Verification receipts

Run UTC: `2026-11-29T12:17:26Z`
Command (from package root): `sh verify-it-yourself/run_checks.sh`

```text
== 1. object byte-exactness and alphabet
bytes: 19
alphabet: valid (+-<>[] only, 19 instructions)
== 2. interpreter check + agreement with object/expected.txt and object/metadata.json
PASS len=19 value=238 steps=906 ptr=4 minptr=0 maxptr=4 mincell=0 maxcell=238
checker output matches expected.txt and metadata.json on all fields
== 3. corruption self-test (the checker must reject a mutated object)
corrupted object -> FAIL underflow at step 1: cell 0 would go below 0 (wrapping relied on)
corruption correctly rejected
PASS
```

Exit status: `0`.
