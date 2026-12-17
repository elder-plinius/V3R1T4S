# Run it yourself

The self-check below is standard library only: Python 3.8+ (any OS), POSIX sh and
sha256sum. The attack/verification code in how-we-built-it/ additionally needs the
pinned dependency listed in how-we-built-it/requirements.txt (highspy==1.16.0).

## One command

From this folder:

    sh verify-it-yourself/run_checks.sh

Expected last line: `ALL CHECKS PASS`. Roughly 10 seconds single core on a laptop. The script:

1. verifies every file of the package against SHA256SUMS;
2. runs verify-it-yourself/check_from_definition.py, a checker written from the
   definition of an orientable sequence (Definition 1.2 of arXiv:2507.02526) alone:
   for each of the 9 records it rebuilds all cyclic length-n windows with explicit
   modular indexing, checks that they are pairwise distinct, that no window equals the
   reversal of any window (palindromes included), and that the period lies strictly
   inside (best_known, upper_bound]; then it runs a positive control (the published
   OS_4(3) of period 20 must pass), a negative control (a de Bruijn OS_4(4) sequence
   must be rejected) and one single-letter-mutation negative control per record
   (each must be rejected). Exit status 0 and last line PASS only if everything holds.

## Manual checks

To verify a single record by hand (here the (4,4) record, the 3rd line of the object):

    python -c "import json; r=json.loads(open('object/kary_records.jsonl').readlines()[2]); s=r['sequence']; n=r['n']; p=len(s); w={tuple(s[(i+j)%p] for j in range(n)) for i in range(p)}; print(len(w)==p and all(t[::-1] not in w for t in w))"

(prints True; the line index is 0-based and the object is sorted by (k, n): line 0 is
(3,6), line 1 is (3,8), line 2 is (4,4), and so on).

To re-run the two dual checkers that verified the claim, on any record's sequence:

    python claim/orientable_checker.py SEQUENCE n expected_period k   # the bank's method, verbatim
    python claim/verify2.py SEQUENCE n expected_period                # an independent, provably equivalent formulation

Both print VALID and exit 0 on success, or a reason and exit 1. Example with the
published OS_4(3) of period 20 (the positive control, from the text of arXiv:2507.02526):

    python claim/orientable_checker.py 00112012230130231233 3 20 4
