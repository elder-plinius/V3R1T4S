# Redactions to the panel files in this package

`kit/SUBMIT.md` asks for the panel files copied as written, with no edits after the
gate. These copies carry exactly one kind of change, applied for one reason: skeptics
record the absolute path of the scratch directory holding their own scripts, and that
path contains the operator's account name, which is on their never-publish list. That
rule outranks the kit's, so paths are replaced by literal placeholders:

- `<SCRATCH>` - the root of the reviewer's own scratch directory
- `<WORKSPACE>` - the root of the operator's workspace
- `<PATH>` - any other absolute path
- `<REDACTED>` - a never-publish term appearing outside a path

**Nothing else was altered.** No verdict, no reasoning, no number, no `pass:` line.
The unredacted originals remain in the run folder, so the two can be diffed by anyone
holding both. The table below lets that be checked without the originals being
published.

The counts are the placeholders **present in the published copy**, not the number a
particular redaction pass happened to make, so they do not depend on how many passes
have run. 11 placeholders stand in these files in total. The `original` column names
the panelist's own file in the run folder, so each row can be checked against a
specific file rather than against a name that has to be guessed.

| file | original in the run folder | `<SCRATCH>` | `<WORKSPACE>` | `<PATH>` | `<REDACTED>` | sha256 of the original | sha256 of the published copy |
|---|---|---|---|---|---|---|---|
| `criterion.md` | `criterion_r16.md` | 0 | 0 | 0 | 0 | `9116868d2fe94605b127ace5147ea8ccc03c0b9b85f5cd33a5369b11fc7321a6` | `9116868d2fe94605b127ace5147ea8ccc03c0b9b85f5cd33a5369b11fc7321a6` |
| `criterion_claim_r2_247_superseded.md` | `criterion_claim247_superseded.md` | 1 | 0 | 0 | 0 | `3e75b5506e7c79ef8706517b74a85bc7716880ad096dd3ff064972fe569b17e1` | `77fa743f4eb60578d940b17cd4c987cda605443468888d3aa3cf0dde7cd7471c` |
| `criterion_r8_claim_r8.md` | `criterion_r8.md` | 0 | 0 | 0 | 0 | `e8b2ff5b760b89de0d7b56884995233b5bb20efe3187e1894d750d98ea9c2382` | `e8b2ff5b760b89de0d7b56884995233b5bb20efe3187e1894d750d98ea9c2382` |
| `gate.md` | `(operator document)` | 0 | 0 | 0 | 0 | `57804112fb0b99a584e709b989022711c27a6be300a7b59bb8e41a5ee68b26ba` | `57804112fb0b99a584e709b989022711c27a6be300a7b59bb8e41a5ee68b26ba` |
| `gate_claim247_inherited_superseded.md` | `gate_claim247_superseded.md` | 0 | 0 | 0 | 0 | `830cb3fa95a4a5ec11683d914845e71145510e6dfdfe63ccb49f4f8e5c99ff8c` | `830cb3fa95a4a5ec11683d914845e71145510e6dfdfe63ccb49f4f8e5c99ff8c` |
| `novelty.md` | `novelty_r16.md` | 0 | 0 | 0 | 0 | `44776a8aae186263097593287e30bdf1dcb8ba4f58af5183d053b666e128b03b` | `44776a8aae186263097593287e30bdf1dcb8ba4f58af5183d053b666e128b03b` |
| `novelty_claim_r2_247_superseded.md` | `novelty_claim247_superseded.md` | 0 | 0 | 0 | 0 | `e1229b42e0333be07d16eccc75a31067790d183451f4c03e1a0e94136f0acb71` | `e1229b42e0333be07d16eccc75a31067790d183451f4c03e1a0e94136f0acb71` |
| `novelty_r8_claim_r8.md` | `novelty_r8.md` | 0 | 0 | 0 | 0 | `36380ec2274d7f38ae6a2538f537c01eae0e6ae321682ea889c1b13bb10912c6` | `36380ec2274d7f38ae6a2538f537c01eae0e6ae321682ea889c1b13bb10912c6` |
| `reproduce.md` | `reproduce_r16.md` | 2 | 1 | 0 | 0 | `797a180cd35ac5d5a0d2c32e73b188fe5b27bfa1a748188b3a50b3e7c27f2846` | `953fb77331820b8810110152cc5330a691cef6788b9730d305a6f14612c63dc3` |
| `reproduce_claim_r2_247_superseded.md` | `reproduce_round2_claim247_superseded.md` | 1 | 0 | 0 | 0 | `9721d0d09801aad48972f253855d59b09e748aed94f7441c1ec219a193551fcd` | `5ac9fb13b935e1a20ef818d59fff21e07d5f31d8794f858046662cde4e61f197` |
| `reproduce_r10_claim_r10.md` | `reproduce_r10.md` | 0 | 0 | 0 | 0 | `4c9ba5a1bb8607664d968fe62563a10ffe7ff52cf260724346781f6b540c65bc` | `4c9ba5a1bb8607664d968fe62563a10ffe7ff52cf260724346781f6b540c65bc` |
| `reproduce_r11_claim_r11.md` | `reproduce_r11.md` | 1 | 0 | 0 | 0 | `f6b9dcc0270be1c5bdcbb6c45fb7740a117e27310ee85654daf4cf52c2848cc2` | `da9cf6aa110a34457c68503ddd2160ddc50e501655445ab3a75d2bb24ad47b7f` |
| `reproduce_r12_claim_r12.md` | `reproduce_r12.md` | 0 | 3 | 0 | 0 | `4b4152b48a19dd54bdf899230e109a14425927b6becfe70b61f4bec222cb2414` | `759eac8654ab3d90d24943ee8cda945dc3c817c20ba437200146afbf19c931d3` |
| `reproduce_r13_claim_r13.md` | `reproduce_r13.md` | 1 | 0 | 0 | 0 | `e3116ec6f98723f9da667c601f8a8d2653ac7619099fc40935a3aabb670f0ddd` | `0b66b04e0967c48ea98c2faa5fca1bb7305beb79a12afe0c88157228449f73ad` |
| `reproduce_r14_claim_r14.md` | `reproduce_r14.md` | 0 | 0 | 0 | 0 | `851a74993bc40b53972431884c72306930f01d5ae0d917a1ecf149320b33d8d0` | `851a74993bc40b53972431884c72306930f01d5ae0d917a1ecf149320b33d8d0` |
| `reproduce_r15_claim_r15.md` | `reproduce_r15.md` | 0 | 0 | 0 | 0 | `9ead2e8aa3b5d23dc632ea813d3045751bf49c89247fe62cb5e9413cebe01d4d` | `9ead2e8aa3b5d23dc632ea813d3045751bf49c89247fe62cb5e9413cebe01d4d` |
| `reproduce_r6_claim_r6.md` | `reproduce_r6.md` | 0 | 0 | 0 | 0 | `8aa388ebde3a407604f58e52cf30a77f9a4fb64577289f310b81e11858adbc11` | `8aa388ebde3a407604f58e52cf30a77f9a4fb64577289f310b81e11858adbc11` |
| `reproduce_r7_claim_r7.md` | `reproduce_r7.md` | 0 | 0 | 0 | 0 | `6bc305e9ec07a78f80cf1893a396665d3aae1d11a9b6917673e2b7a42a06c8d2` | `6bc305e9ec07a78f80cf1893a396665d3aae1d11a9b6917673e2b7a42a06c8d2` |
| `reproduce_r8_claim_r8.md` | `reproduce_r8.md` | 0 | 0 | 0 | 0 | `75710a41f23ecec894a115dd476ff5d2593faa41d507c5cc85652cb64b14ad2a` | `75710a41f23ecec894a115dd476ff5d2593faa41d507c5cc85652cb64b14ad2a` |
| `reproduce_r9_claim_r9.md` | `reproduce_r9.md` | 0 | 0 | 0 | 0 | `7a597d652ea1852b4411a6b3f4f50806dae0387bcf35f7e04284e28d2726f0a9` | `7a597d652ea1852b4411a6b3f4f50806dae0387bcf35f7e04284e28d2726f0a9` |
| `reproduce_round1_superseded.md` | `reproduce_round1_superseded.md` | 1 | 0 | 0 | 0 | `214b5bc5710df015da765c12ed9cc1ebeab607610c86c0c73dd02f0c825c12c0` | `495eb16a262175f6c6016e2c910676b2b1440ad289deb6af6ed8a272f9189670` |

A reader who wants the panel exactly as written should ask the operator for the run
folder's `panel/` directory and compare against the left-hand digests above.

`gate.md` is written by the operator directly into the package and has no panelist
original, so its two digests are equal by construction and it is marked as such.
