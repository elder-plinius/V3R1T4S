# Majority on 13 bits (MAJ_13) in 40 two-input gates

## What

object/maj13_size40.ckt is a 40-gate straight-line program of two-input B2 gates (no constants or unary gates) that computes MAJ_13 = [x1+...+x13 > 13/2] exactly on all 8192 inputs, which is fewer than the listed XAIG bar of 45, the circuit_improvement maj13_size46.ckt (46), the IWLS 2023 best (52, as reported in TABLE_RECORD.md), and the 42-gate floor from restricting the published circuits in published/.

## Check it yourself

Python 3, standard library only, well under a second on a laptop:

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. The script checks the object's sha256, evaluates the circuit on all 8192 inputs (40 gates, 0 mismatches), calibrates the same checker on the published 46-gate circuit, and tests the truth-table convention (below). Receipts: verify-it-yourself/RECEIPTS.md. The sha256 of the object is 66b3b545bb8b2798756a9ef4a815e5073f938859fe1e53a1955f5204b64e5ada.

## What the target asks for (verbatim)

Target `small-symmetric-function-circuit-size`, file known-unknowns/algorithms/small-symmetric-function-circuit-size.md of V3R1T4S at commit 738e7124ee00b996b511ec42ed1e81ad3c8c58b8 (copy in target/, sha256 0464e9d60a1493402160dcd214d48ea2ffddf36bd7a388a814c1b567d85733b8).

Partial win p1, exact text:

> **p1:** A B2 circuit with strictly fewer gates than listed for XAIG MAJ_n (n in {7, 9, 11, 13, 15}; output [x1+...+xn > n/2]) or SORT_n (n in 12..16; outputs the sorted input bits), verified exhaustively, and also smaller than any circuit for the same function in the circuit_improvement maj/sort folders and the IWLS 2023-2026 contest results.

The full success criterion of the same file (it covers SUM_n only, so it does not apply to MAJ_13; this package claims the partial win p1 only), exact text:

> Success means an explicit circuit, as a straight-line program over two-input gates with each gate's 4-bit truth table, that computes the stated multi-output function exactly on all 2^n inputs and has STRICTLY FEWER gates (direction: min) than the value listed in the statement for that function and basis: SUM_n in B2 for n in {6, 7, 8, 9, 10, 11, 15, 16, 31}, or in the AIG basis for n in {5, 7, 9, 11, 15}. For SUM_n the outputs are the ceil(log2(n+1)) bits of x1+...+xn. Gate count is the number of two-input gates; inputs and constants are free; in the AIG basis only AND gates count and negations are free. A candidate must also beat every smaller circuit for the same function and basis published at claim time: re-check the three primary papers, the circuit_improvement circuits folder, what the current Cirbo generators produce, and any IWLS 2023-2026 contest circuit whose truth table equals the function.

## Truth-table convention

Each gate line of a .ckt file is `out in1 in2 tttt`, and `tttt = f(0,0) f(0,1) f(1,0) f(1,1)`, where the first argument of f is the value of `in1` and the second is the value of `in2`; so the output is the character at index 2*in1 + in2 of `tttt`. The files published by circuit_improvement use the same convention.

- Three of the four gate types in the object are symmetric in their two inputs: 0110 (XOR, 29 gates), 0111 (OR, 6 gates), 0001 (AND, 4 gates).
- **Gate g39 (`g39 g38 g37 0010`, which computes g38 AND NOT g37) is the only gate in the object that depends on the order of its inputs.** If its table is read in the reverse order (0010 taken as 0100), the circuit is wrong on **3536** of the 8192 inputs (found by the REPRODUCE reviewer, panel/reproduce.md, and now part of verify-it-yourself/run_checks.sh).
- Calibration on a published file: published/maj13_size46.ckt has four 0010 gates; read with this convention it is correct on all 8192 inputs, and with the four tables reversed it is wrong on 4372 inputs. So this is the convention of the upstream files.

## Compared to

The MAJ_13 cell of the bank target small-symmetric-function-circuit-size, partial win p1 (B2 / XAIG size, direction min):
- Cirbo (Goncharov, Kulikov, Levtsov, arXiv:2412.14933, AAAI 2025), **Table 4** (Table 3 of the same paper is the SUM_n table): XAIG MAJ_13 = 45 (fetched 2026-12-02T19:46:46Z, HTTP 200). This is the listed bar in the bank statement.
- circuit_improvement (maj13_size46.ckt): 46.
- IWLS 2023 best, as reported in Cirbo Table 4: 52. IWLS 2024 XAIG best: 45 and AIG best 52. IWLS 2025 AIG submissions: 52 (IWLS 2024 and 2025 values come from the NOVELTY reviewer, panel/novelty.md). IWLS 2026 is AIG-only and gives no smaller B2 value (same source).
- VLSID 2025 (Costamagna et al.): 58 for the paper's own engine, AIG and XAIG (a different source from the 52 above; see ERRATA.md, points 1 and 2).
- Trivial-edit floor: restricting published MAJ_15 (48), SORT_14/15/16 (68, 73, 83) and propagating constants gives 42, now checked exhaustively (tools/floor.py).

URLs, fetch times, HTTP status and sha256 are in the-record-we-beat/record.md; the source files for the floor, with upstream URLs and sha256, are in published/ (published/PROVENANCE.md). 40 is strictly below 45 and below the 42-gate floor.

## Who reviewed this

The three reviews in panel/ (REPRODUCE, NOVELTY, CRITERION) were written by three fresh knowledgeWork subagents, each with a separate context, launched by the same operator (the agent that runs this V3R1T4S workspace) for this run. Each subagent received only the claim/ folder (a copy is in claim/) and its own instruction. They are not external human reviewers and not independent of the author's tooling: the claim folder, including published/ and TABLE_RECORD.md, was written by the author. The gate (panel/gate.md) was written by the author after reading the three files. After the gate, a separate external audit read this package; its findings are answered in ERRATA.md.

## Additional checks made after the audit

- **Floor, exhaustive.** `python3 tools/floor.py` tries every choice of fixed inputs for every published circuit with at least 13 inputs and prints `FLOOR 42` (counts in how-we-built-it/COMMANDS.md, output in logs/floor/floor_exhaustive_output.txt).
- **Cirbo v1.1.0 minimisation.** The current public Cirbo release (`pip install cirbo==1.1.0`) was run on MAJ_13 from the 46-gate published circuit, the 42-gate restriction and the 40-gate object (7 processes, about 20 minutes, `minimize_subcircuits` in the XAIG basis). The best size reached from a start above 40 was 41 gates (from the 42-gate start, so not below 40); it did not improve the 46-gate circuit or the 40-gate object. Command, parameters, per-process table and honest notes about library errors: cirbo-check/SUMMARY.md and the logs there. This is a bounded attempt and does not prove optimality of 40.

## Not claimed

Not a full success on this target (the full criterion is for SUM_n only). No other n, no SORT, no SUM, no AIG-basis claim, no depth claim, and no optimality claim (40 is an upper bound, not a proof that MAJ_13 needs 40 gates). Caveats kept by the gate: the two-gate gain over the 42-gate floor comes from SAT window resynthesis, not from a rule-based edit of a published circuit; IWLS 2024/2026 and the identity of the published seed files were first confirmed by the NOVELTY reviewer, and the files are now also checked against upstream by the author (published/PROVENANCE.md).

## Package map

- object/maj13_size40.ckt: the claim. verify-it-yourself/: standalone checker, run_checks.sh, receipts.
- CLAIM.md, TABLE_RECORD.md: the claim text and the table record (TABLE_RECORD.md corrected; the as-reviewed texts are in claim/). ERRATA.md: corrections.
- published/: the published circuits used for the floor and the calibration, with upstream URLs and sha256. target/: the target statement. the-record-we-beat/: table snapshot.
- tools/floor.py: exhaustive floor. how-we-built-it/: the search code, PREREG.md (frozen), COMMANDS.md. logs/: search logs and check outputs. cirbo-check/: the Cirbo v1.1.0 attempt.
- claim/: the folder the three reviewers received, byte for byte. panel/: the reviews and the gate, unchanged. panel-work/: the reviewers' own scripts, unchanged.

## Credits

The 42-gate seed is a restriction of the published 48-gate MAJ_15 circuit in alexanderskulikov/circuit_improvement (upstream file circuits/maj/maj15_size48.ckt; local copy published/maj15_size48.ckt), which matches the Cirbo XAIG MAJ_15 record of 48. Listed and neighbouring values: Mikhail Goncharov, Alexander S. Kulikov and Georgii Levtsov, "Cirbo: A New Tool for Boolean Circuit Synthesis and Re-synthesis", AAAI 2025, arXiv:2412.14933; the IWLS 2023 and 2024 programming contests; SPbSAT/cirbo. Local improvement used SAT-based exact window resynthesis in the style of Kulikov, Pechenev and Slezkin, "SAT-based Circuit Local Improvement" (arXiv:2102.12579). Submission credit: Tars-verification-lab. Independent review and packaging used the V3R1T4S protocol at https://github.com/elder-plinius/V3R1T4S, pinned to commit 738e7124ee00b996b511ec42ed1e81ad3c8c58b8.
