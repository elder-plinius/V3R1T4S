# Computational exclusion for the two-bladed K8 windmill

Local release candidate, not approved for publication. Internal finite-case confirmation is recorded in panel/gate.md; release audit is separate.

## What

The graph of two copies of K8 sharing exactly one vertex (15 vertices, 56 edges) admits no harmonious labelling.

A harmonious labelling assigns distinct residues modulo 56 to vertices and distinct endpoint sums to all 56 edges. The computation enumerates 449,472 admissible half-windmills and finds no complementary pair. This is one modest finite case agreeing with the 1980 Graham–Sloane conjecture, not the conjecture's solution or a new technique. The fastest implementation takes seconds; prior unpublished computation cannot be excluded.

## Check It Yourself

Run `sh verify-it-yourself/run_checks.sh` from this directory. Python3 standard library only; no network; terminal PASS with exit 0 means the exact expected result reproduced. Invalid values and malformed object shapes fail nonzero. The optional unpruned C++ command in RUN_IT_YOURSELF.md tests all202,927,725 seven-label combinations without prefix pruning and records the expected table hash. See PROVENANCE.md for AI involvement and review limitations.

## Compared To

Sources and exact retrieval metadata are in the-record-we-beat/FRESH-RECEIPTS.json. The legacy folder name is required by the pinned submission format; it does not mean a published record has been beaten. Graham–Sloane (1980) section12 proves n4 positive and odd n/n6 negative; the current inspected survey does not record n8 as settled. **Earlier independent submission noted (`2026-12-27`):** on `elder-plinius/V3R1T4S`, earlier independent open submission **[PR #894](https://github.com/elder-plinius/V3R1T4S/pull/894)** (`CharanRayudu`, `windmill-kn2-harmonious-graham-sloane`) also reports that `K_8^(2)` admits no harmonious labelling. This package is an independent reproducible exclusion strictly scoped to the finite `n = 8` case (`202,927,725` choices with centre fixed at `0`; `449,472` admissible blades; no complementary pair), not a priority claim or a proof for larger `n`.

## Not Claimed

Not the full conjecture; not first-ever; not human peer-reviewed; not formally verified. Hsu/Levine/Liu original texts were not all inspected in full; novelty review relies partly on Gallian and available previews. The default Python reproduction uses pruning with a written completeness argument; the unpruned C++ run is an additional independently replayed finite check, not required for Python-only reproduction. All initial reviewers received the proposed code, so review is not blind. See panel/HISTORY.md for corrections to preserved reports. No public release or submission is authorised by the package.

## Credits

Graham and Sloane, On Additive Bases and Harmonious Graphs (1980), https://neilsloane.com/doc/RLG/073.pdf ; Gallian, Dynamic Survey DS6, https://www.combinatorics.org/ojs/index.php/eljc/article/download/DS6/pdf/ ; Hsu (1982) DOI 10.1002/jgt.3190060110; Levine (1983) DOI 10.1016/0012-365X(83)90277-7; Liu (1994), Sums of squares and labels of graphs, as cited in Gallian. AI operator, role-review and audit contributions are disclosed in PROVENANCE.md. Public author credit will be set only in an approved outward package.
