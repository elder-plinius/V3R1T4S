"""Check the row of expected.txt (exactly one, matching INDEX.csv) (Python standard library only). Run from the package folder through run_checks.sh.
Columns: GBD hash, sha256 of the object, sha256 of the instance file, where to get it, our cost, best_known_cost."""
import concurrent.futures as cf, hashlib, os, subprocess, sys, tempfile
D = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(D)
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
import csv
def load():
    """Exactly one data row in INDEX.csv, and expected.txt holds exactly one row: that instance, six columns, the same cost and table value."""
    idx = list(csv.DictReader(open(P + '/INDEX.csv')))
    if len(idx) != 1: return None, 'INDEX.csv must have exactly one data row, found %d' % len(idx)
    rows = [l.split() for l in open(D + '/expected.txt') if l.strip()]
    if len(rows) != 1: return None, 'expected.txt must have exactly one row, found %d' % len(rows)
    r = rows[0]; i = idx[0]
    if len(r) != 6: return None, 'expected.txt row must have 6 columns, found %d' % len(r)
    if (r[0], r[4], r[5]) != (i['cell'], i['value'], i['table_value']): return None, 'expected.txt row does not match INDEX.csv (instance, cost, best_known_cost)'
    return rows, ''
rows, why = load(); NROWS = 1
run = lambda *a: subprocess.run([sys.executable, *a], capture_output=True, text=True)
def check(row, tmp):
    h, osha, isha, src, ours, best = row; f = os.path.join(tmp, h + '.wcnf.xz')
    for _ in range(3):
        r = run(D + '/fetch.py', h, f, src)
        if r.returncode == 0: break
    else: return h, 'download failed: ' + r.stderr.strip()[-200:], False
    if sha(f) != isha: return h, 'instance sha256 mismatch', False
    r = run(D + '/verify.py', f, P + '/object/' + h + '.sol.xz', ours, best); os.remove(f)
    o = r.stdout.split('\n'); return h, ' '.join(o).strip() + ' (best_known_cost ' + best + ')', r.returncode == 0 and 'PASS' in o
def main():
    if rows is None: print(why); print('FAIL'); return 1
    bad = [h for h, osha, *_ in rows if sha(P + '/object/' + h + '.sol.xz') != osha]
    if bad or len(rows) != NROWS: print('object sha256 mismatch:', *bad); print('FAIL'); return 1
    n = min(4, os.cpu_count() or 1); good = 0
    with tempfile.TemporaryDirectory() as tmp, cf.ThreadPoolExecutor(n) as ex:
        for h, msg, ok in ex.map(lambda r: check(r, tmp), rows): print(h + ': ' + msg, flush=True); good += ok
    print('checked', len(rows), 'failed', len(rows) - good); print('PASS' if good == NROWS else 'FAIL'); return good != NROWS
sys.exit(main())
