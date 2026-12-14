"""Check one classic TTP schedule against a record (V3R1T4S, 2026-12-02). Python 3 standard library; needs ttp_check.py (same folder).
Usage: python3 verify.py <instance.xml> <solution.xml> <record>      record = min(Best UB, Best UB literature) of the instance's board row
Checks (ttp_check.py): classic compact double round robin (every team plays once per slot, every ordered pair once), CA3 and SE1 as given in
the instance file (classic: at most 3 consecutive home or away games, no immediate rematch), travel with each team starting and ending at home.
Prints the travel and PASS if the schedule is valid and its travel is strictly below the record, else FAIL (exit 1)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import ttp_check as C
def main(ip, sp, rec):
    I = C.load(ip); v, tr = C.check(I, C.games_of(sp)); rec = int(rec)
    print('  %s: %s, travel %d, record %d' % (os.path.basename(sp), 'valid' if not v else 'INVALID (' + '; '.join(v[:3]) + ')', tr, rec))
    ok = not v and tr < rec; print('PASS' if ok else 'FAIL'); return 0 if ok else 1
if __name__ == '__main__':
    if len(sys.argv) != 4: sys.exit(__doc__)
    try: sys.exit(main(*sys.argv[1:]))
    except Exception as ex: print('  error: %s' % ex); print('FAIL'); sys.exit(1)
