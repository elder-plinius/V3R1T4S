# Reproduction skeptic

context: Fresh delegated skeptic session
checked_utc: 2026-12-09T10:41:56Z
scope: Certificate validity and identity with published search output; the two-hour search was not rerun.

The [source PR #64](https://github.com/DenysPiven/constant-weight-codes/pull/64) object at commit
`bf0d6d42a1816782440e17c4fe700d8af533f4a3` is byte-identical (`cmp`
exit 0) to `reproduction/a27-6-9/outputs/best.txt` on the fork's
`improvement-search-sources` branch at commit
`9eb36984e7826764e6522aaa8b2a3cf0e8de0317`. Both SHA-256 hashes are
`8e827c7d9deafb0c9e90e5227ca654a0a2c5373c3d803a858a1d9a8a96631b5e`.

I wrote and ran `independent_verify.py` from the definition. It confirmed
8,326 distinct 27-bit words, each of weight 9, and 299,736 distinct
seven-subsets (36 per word). If two words shared seven positions, their
distance would be at most four, so seven-subset uniqueness proves every
pair has distance at least six. Its output was:

```text
PASS: 8326 distinct words; 299736 seven-subsets unique
```

Commands:

```sh
git -C source-a27 show FETCH_HEAD:codes/d6/a27.6.9.8326.txt | sha256sum
sha256sum source-a27/reproduction/a27-6-9/outputs/best.txt
git -C source-a27 show FETCH_HEAD:codes/d6/a27.6.9.8326.txt | cmp - source-a27/reproduction/a27-6-9/outputs/best.txt
python3 runs/2026-12-09-transfer-a27-6-9/independent_verify.py source-a27/reproduction/a27-6-9/outputs/best.txt
```

pass: true
