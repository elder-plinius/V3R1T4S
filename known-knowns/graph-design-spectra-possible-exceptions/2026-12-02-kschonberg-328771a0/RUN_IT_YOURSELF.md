Run from the package directory:

    sh verify-it-yourself/run_checks.sh

Expected last line: PASS. Standard-library Python3, assertions enabled. Work files are reconstructed in a fresh temporary directory under the command working directory and removed afterward. Verification is fully offline.

For a source-only rebuild, copy how-we-built-it/code/ into a new directory as code/. Run python3 code/h_skeleton.py --seconds 540 until its checkpoint says complete; then python3 code/l_complete.py --seconds 540 until complete; then python3 code/build_state_proof.py --seconds 540 until complete. Preserve all checkpoints and apply a serial one-CPU,512MiB wall-limited runner. The rebuilt concatenated CNF/LRAT/semantic-tree logical hashes must equal object/proof/proof-manifest.json; gzip chunk boundaries can differ after interruptions. Original candidate checkpoint times are provenance, not deterministic logical content.


Additional original fresh-context mathematical checkers are preserved unchanged under panel/reproduce-code/, panel/criterion-code/ and panel/novelty-code/. The default offline check above is already complete. An independent reproduction can also run:

    python3 panel/reproduce-code/verify_independent.py object --work fresh-reproduction-work

To reproduce the criterion context's original path layout, use a new scratch directory containing a copy of object/ named claim/, and these original code files under the sibling panel/criterion-code/. Then use the commands in the unedited criterion report. These original programs write their own working/checkpoint files beside their code, so use that scratch copy and appropriate resource limits. No fetched source body, original local log or private checkpoint is included.
