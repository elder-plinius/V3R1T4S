# Reproduce (fresh shell, python3 only)
cd claim
sha256sum object/maj13_size40.ckt   # expect 66b3b545bb8b2798756a9ef4a815e5073f938859fe1e53a1955f5204b64e5ada
python3 check_maj13.py object/maj13_size40.ckt   # expect: gates 40 mismatches 0 inputs_checked 8192 / PASS
python3 check_maj13.py published/maj13_size46.ckt   # calibration on a published file: gates 46, PASS
python3 tools/floor.py   # trivial-edit floor from published circuits: expect FLOOR 42
