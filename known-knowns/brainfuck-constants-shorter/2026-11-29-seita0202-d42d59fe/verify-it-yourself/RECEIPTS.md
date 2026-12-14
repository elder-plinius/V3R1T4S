# Verification receipts

Run UTC: `2026-11-29T15:20:29Z`
Command (from package root): `sh verify-it-yourself/run_checks.sh`

```text
== 1. object byte-exactness and alphabet
bytes: 18
alphabet: valid (+-<>[] only, 18 instructions)
== 2. interpreter check + agreement with object/expected.txt and object/metadata.json
PASS len=18 value=181 steps=6795 ptr=22 minptr=0 maxptr=23 mincell=0 maxcell=214
checker output matches expected.txt and metadata.json on all fields
== 3. corruption self-test (the checker must reject a mutated object)
corrupted object -> FAIL underflow at step 1: cell 0 would go below 0 (wrapping relied on)
corruption correctly rejected
PASS
```

Exit status: `0`.
