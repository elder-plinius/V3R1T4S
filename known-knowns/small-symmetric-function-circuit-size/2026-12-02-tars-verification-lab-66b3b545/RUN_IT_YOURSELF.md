# Run it yourself

From this folder, with Python 3 (standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (last line `PASS`):

```
object/maj13_size40.ckt: OK
gates 40 mismatches 0 inputs_checked 8192
PASS
calibration (published/maj13_size46.ckt): gates 46 mismatches 0 inputs_checked 8192 PASS
reversed-table gates 40 mismatches 3536 inputs_checked 8192
PASS
```

run_checks.sh (1) checks the sha256 of the object, (2) evaluates it on all 8192 inputs and requires 40 gates and 0 mismatches, (3) checks the published 46-gate circuit with the same convention (calibration), and (4) reads every table in the reverse order and requires exactly 3536 wrong inputs (convention test, see README). The last line is PASS only if all four hold.

Other checks (all standard library only except the searches):

```sh
python3 verify-it-yourself/check_maj13.py published/maj13_size46.ckt 46   # calibration on a published file
python3 verify-it-yourself/check_maj13.py object/maj13_size40.ckt --reversed-table   # convention test: 3536 wrong inputs
python3 tools/floor.py                                                # exhaustive trivial-edit floor, last line FLOOR 42
```

## Rebuild the object

See how-we-built-it/COMMANDS.md. Summary: start from the published 48-gate MAJ_15 circuit (published/maj15_size48.ckt), fix one input to 0 and one to 1, and propagate; that gives 42 gates (a copy is how-we-built-it/maj13_42_from_restriction.ckt). Then run the SAT window improver (python-sat / Glucose 4) with several random seeds for about 25 minutes. Several seeds reached 40. A rerun may produce a different 40-gate circuit; the claim is the saved file object/maj13_size40.ckt. The Cirbo v1.1.0 attempt is described in cirbo-check/SUMMARY.md.
