"""PR #868 filter run (exploratory; not a claim run). For each of the 91 rows claimed in PR #868, run our frozen CP-SAT
model for 60 s (3 workers, seed 1, no warm start), two instances at a time, each inside a 3 GB memory fence.
Each row is labelled by comparing with PR #868's value V:
  BEATS_PR868  our checker-valid makespan < V
  CLOSED       solver lower bound >= V: no schedule below V exists, the row cannot be beaten
  OPEN         neither: worth a longer run later
Resumable: rows whose out/<file>.json exists are not rerun. Usage (from this folder):
  python3 -I run_filter.py            -> runs, then writes RESULTS.md and results.csv
  python3 -I run_filter.py --report   -> only rewrites RESULTS.md and results.csv"""
import csv, json, os, subprocess, sys, time, threading, collections
os.chdir(os.path.dirname(os.path.abspath(__file__)))
PY = 'WORKSPACE/.venv-optiwindnet/bin/python'
SECS, WORKERS, SEED, PAR = 60, 3, 1, 2
rows = list(csv.DictReader(open('data/pr868_INDEX.csv')))
for r in rows: r['fjs'] = os.path.basename(r['file']).replace('.json', '.fjs')
rows.sort(key=lambda r: (os.path.getsize('data/inst/' + r['fjs']), r['fjs']))
lock = threading.Lock(); queue = list(rows)
# v2 (2026-11-15, Andy): the v1 run failed on every row because systemd-run --user needs a user D-Bus session, which a
# sandboxed terminal may not have. Now the fence is tested once at start; without it, each solver gets a 4 GB
# address-space cap (RLIMIT_AS) instead (measured peak on the largest instance: 214 MB). The run stops after 3
# consecutive rows without output instead of failing all 91.
import resource
FENCE = subprocess.run(['systemd-run', '--user', '--scope', '-q', 'true'], capture_output=True).returncode == 0 if __import__('shutil').which('systemd-run') else False
def _cap(): resource.setrlimit(resource.RLIMIT_AS, (4 * 1024 ** 3, 4 * 1024 ** 3))
fails = [0]; stop = threading.Event()

def worker():
    while not stop.is_set():
        with lock:
            if not queue: return
            r = queue.pop(0)
        out = f"out/{r['fjs'][:-4]}.json"
        if os.path.exists(out): continue
        tmp = out + '.part'
        base = [PY, '-I', 'attempts/cpsat/code/solve.py', 'data/inst/' + r['fjs'], str(SECS), str(WORKERS), str(SEED), tmp]
        cmd = (['systemd-run', '--user', '--scope', '-q', '-p', 'MemoryMax=3G', '-p', 'MemorySwapMax=0'] + base) if FENCE else base
        try:
            p = subprocess.run(cmd, capture_output=True, text=True, env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'),
                               preexec_fn=None if FENCE else _cap)
        except OSError as ex:
            p = subprocess.CompletedProcess(cmd, 127, '', 'launch failed: %r' % (ex,))
        with open(f"out/{r['fjs'][:-4]}.log", 'w') as fh: fh.write(p.stdout + '\n--- stderr\n' + p.stderr[-3000:])
        if os.path.exists(tmp):
            os.replace(tmp, out)
            with lock: fails[0] = 0
        else:
            json.dump({'instance': r['fjs'][:-4], 'status': 'NO_OUTPUT', 'returncode': p.returncode}, open(out, 'w'))
            with lock:
                fails[0] += 1
                if fails[0] >= 3:
                    stop.set(); print('STOPPED: 3 consecutive rows without output; see out/*.log', flush=True)

def report():
    res = []
    for r in rows:
        out = f"out/{r['fjs'][:-4]}.json"
        if not os.path.exists(out): continue
        d = json.load(open(out)); V = int(r['value'])
        ok = d.get('checker', {}).get('valid'); mk = d.get('checker', {}).get('makespan'); bd = d.get('bound')
        if ok and mk is not None and mk < V: lab = 'BEATS_PR868'
        elif bd is not None and bd >= V: lab = 'CLOSED'
        elif d.get('status') == 'NO_OUTPUT': lab = 'ERROR'
        else: lab = 'OPEN'
        if d.get('makespan') is not None and ok is False: lab = 'CHECKER_INVALID'
        res.append(dict(cell=r['cell'], file=r['fjs'], pr868_value=V, table_ub=r['table_value'], status=d.get('status'),
                        our_makespan=mk, our_bound=bd, checker_valid=ok, label=lab, seconds=d.get('seconds')))
    with open('results.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(res[0]) if res else ['cell']); w.writeheader(); w.writerows(res)
    c = collections.Counter(x['label'] for x in res)
    L = ['# PR #868 filter run: results', '', f'Rows finished: {len(res)} of {len(rows)}. Settings: {SECS} s, {WORKERS} workers, seed {SEED}, no warm start.', '',
         '| label | rows |', '|---|---|'] + [f'| {k} | {c[k]} |' for k in ('BEATS_PR868', 'OPEN', 'CLOSED', 'CHECKER_INVALID', 'ERROR')] + ['',
         '| cell | PR #868 value | our makespan | our lower bound | status | label |', '|---|---|---|---|---|---|']
    order = {'BEATS_PR868': 0, 'OPEN': 1, 'CHECKER_INVALID': 2, 'ERROR': 3, 'CLOSED': 4}
    for x in sorted(res, key=lambda x: (order[x['label']], x['cell'])):
        L.append(f"| {x['cell']} | {x['pr868_value']} | {x['our_makespan']} | {x['our_bound']} | {x['status']} | {x['label']} |")
    open('RESULTS.md', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L[:12]))

if __name__ == '__main__':
    if '--report' not in sys.argv:
        open('run.pid', 'w').write(f'pid {os.getpid()} pgid {os.getpgid(0)} started {time.strftime("%Y-%m-%d %H:%M:%S")} memory_fence {"systemd 3G" if FENCE else "RLIMIT_AS 4G"}\n')
        ts = [threading.Thread(target=worker) for _ in range(PAR)]
        for t in ts: t.start()
        for t in ts: t.join()
    report()
