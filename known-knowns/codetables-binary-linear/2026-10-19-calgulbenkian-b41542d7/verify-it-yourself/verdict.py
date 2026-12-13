"""Verdict helper for the run_checks.sh script of this claim folder. Standard library only.
Usage: python3 verdict.py MODE RESULT_FILE
MODE is one of: lp, negative.
RESULT_FILE holds the output of the checker; its last line is a JSON object.
The script reads INDEX.csv (claimed value) and the-record-we-beat/ (live bounds, neighbour cells) relative to the
folder that contains this verify-it-yourself directory. Prints a line starting with PASS or FAIL."""
import sys, json, csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def last_json(path):
    lines = [l for l in open(path).read().strip().splitlines() if l.strip()]
    return json.loads(lines[-1])


def index_row():
    with open(os.path.join(ROOT, 'INDEX.csv')) as f:
        return list(csv.DictReader(f))[0]


def live():
    return json.load(open(os.path.join(ROOT, 'the-record-we-beat', 'live_bounds.json')))


def rows(name):
    with open(os.path.join(ROOT, 'the-record-we-beat', name)) as f:
        return list(csv.DictReader(f))


def main(mode, rf):
    try:
        r = last_json(rf)
    except Exception as e:
        print('FAIL (checker output unreadable: %s)' % e)
        return 1
    if mode == 'negative':
        print('PASS (negative control rejected)' if r.get('VALID') is False or r.get('consistent') is False
              or r.get('rank_k') is False else 'FAIL (negative control NOT rejected)')
        return 0 if (r.get('VALID') is False or r.get('consistent') is False or r.get('rank_k') is False) else 1
    if mode != 'lp':
        print('FAIL (unknown mode %s)' % mode)
        return 1
    idx = index_row()
    claimed = int(idx['value'])
    lv = live()
    ok = True
    msgs = []
    if mode == 'lp':
        D = lv['upper']
        ok = r['VALID'] and r['D'] == D and claimed == D - 1
        msgs.append('certificate excludes d >= D = live upper bound %d; new upper bound %d' % (D, claimed))
        imp = min(int(nb['upper']) + int(nb['offset']) for nb in rows('neighbours.csv'))
        notimp = imp >= D
        ok = ok and notimp
        msgs.append('best upper bound implied by the four live neighbours = %d (>= D: %s, so not implied)' % (imp, notimp))
    print(('PASS' if ok else 'FAIL') + ' ' + '; '.join(msgs))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1], sys.argv[2]))
