# Verification receipts

Run UTC: `2026-11-29T16:29:12Z`
Command (from package root): `sh verify-it-yourself/run_checks.sh`

```text
== 1. object byte-exactness and alphabet
bytes: 18
alphabet: valid (+-<>[] only, 18 instructions)
== 2. interpreter check + agreement with object/expected.txt and object/metadata.json
PASS len=18 value=90 steps=6012 ptr=22 minptr=0 maxptr=23 mincell=0 maxcell=108
checker output matches expected.txt and metadata.json on all fields
== 3. corruption self-test (the checker must reject a mutated object)
corrupted object -> FAIL pointer moved left of cell 0 at step 1
corruption correctly rejected
PASS
```

Exit status: `0`.
