"""Check every row of expected.txt, exactly one per INDEX.csv row (Python standard library only). Run from the package folder through run_checks.sh.
Columns: GBD hash, sha256 of the object, sha256 of the instance file, where to get it, our cost, best_known_cost."""
import concurrent.futures as cf, hashlib, os, subprocess, sys, tempfile
D = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(D)
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
import csv
def load():
    """expected.txt must hold exactly one row (6 columns) for each data row of INDEX.csv: same instance, cost and best_known_cost; no duplicates, none missing (review on #1531/#1532).
    Each INDEX.csv row must name object/<cell>.sol.xz and carry the digest of that file, the same one as in expected.txt (review on #1644/#1645/#1647)."""
    idx = list(csv.DictReader(open(P + '/INDEX.csv')))
    if not idx: return None, 'INDEX.csv has no data rows'
    rows = [l.split() for l in open(D + '/expected.txt') if l.strip()]
    if len(rows) != len(idx): return None, 'expected.txt must have exactly %d row(s), one per INDEX.csv row; found %d' % (len(idx), len(rows))
    if any(len(r) != 6 for r in rows): return None, 'every expected.txt row must have 6 columns'
    if len({r[0] for r in rows}) != len(rows): return None, 'expected.txt has a duplicated instance'
    if sorted((r[0], r[4], r[5]) for r in rows) != sorted((i['cell'], i['value'], i['table_value']) for i in idx): return None, 'expected.txt rows do not match INDEX.csv (instance, cost, best_known_cost)'
    want = {r[0]: r[1] for r in rows}
    for i in idx:
        if i['file'] != 'object/' + i['cell'] + '.sol.xz': return None, 'INDEX.csv: file must be object/' + i['cell'] + '.sol.xz, found ' + i['file']
        if i['sha256'] != want[i['cell']] or sha(P + '/' + i['file']) != i['sha256']: return None, 'INDEX.csv: sha256 is not the digest of ' + i['file'] + ' (also required in expected.txt)'
    return rows, ''
rows, why = load(); NROWS = len(rows or [])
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
