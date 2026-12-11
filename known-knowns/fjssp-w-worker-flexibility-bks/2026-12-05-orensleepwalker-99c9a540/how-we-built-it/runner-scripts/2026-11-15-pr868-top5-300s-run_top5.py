"""300s run on the 5 non-optimal instances that beat PR #868 in the 60s filter run.
Tests if giving 300s improves makespan beyond the 60s score.
Runs 2 instances in parallel with 3 workers each, seed 1, no warm start.
"""
import os, sys, json, time, subprocess, threading, csv, resource

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)

PR868_DIR = os.path.abspath('../2026-11-15-pr868-filter')
PY = 'WORKSPACE/.venv-optiwindnet/bin/python'
SOLVE_PY = os.path.join(PR868_DIR, 'attempts/cpsat/code/solve.py')
DATA_INST = os.path.join(PR868_DIR, 'data/inst')

INSTANCES = [
    {"cell": "hurinkrdata8", "file": "Hurinkrdata8.fjs", "pr868": 438, "mk60": 437, "bd60": 349},
    {"cell": "hurinkrdata2", "file": "Hurinkrdata2.fjs", "pr868": 640, "mk60": 638, "bd60": 635},
    {"cell": "chambersbarnes5", "file": "ChambersBarnes5.fjs", "pr868": 789, "mk60": 783, "bd60": 714},
    {"cell": "chambersbarnes12", "file": "ChambersBarnes12.fjs", "pr868": 853, "mk60": 837, "bd60": 788},
    {"cell": "hurinkvdata51", "file": "Hurinkvdata51.fjs", "pr868": 5406, "mk60": 5383, "bd60": 3157},
]

SECS = 300
WORKERS = 3
SEED = 1
PARALLEL = 2

lock = threading.Lock()
queue = list(INSTANCES)

def limit_memory():
    # 4GB virtual memory limit
    max_mem = 4 * 1024 * 1024 * 1024
    resource.setrlimit(resource.RLIMIT_AS, (max_mem, max_mem))

def worker():
    while True:
        with lock:
            if not queue:
                return
            item = queue.pop(0)
        
        inst_name = item['file'].replace('.fjs', '')
        out_file = f"out/{inst_name}.json"
        log_file = f"out/{inst_name}.log"
        tmp_file = out_file + ".part"
        
        if os.path.exists(out_file):
            continue
            
        cmd = [
            PY, '-I', SOLVE_PY,
            os.path.join(DATA_INST, item['file']),
            str(SECS), str(WORKERS), str(SEED), tmp_file
        ]
        
        p = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            preexec_fn=limit_memory,
            env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
        )
        
        with open(log_file, 'w') as fh:
            fh.write(p.stdout + '\n--- stderr\n' + p.stderr[-3000:])
            
        if os.path.exists(tmp_file):
            os.replace(tmp_file, out_file)
        else:
            json.dump({'instance': inst_name, 'status': 'NO_OUTPUT', 'returncode': p.returncode}, open(out_file, 'w'))

def report():
    results = []
    for item in INSTANCES:
        inst_name = item['file'].replace('.fjs', '')
        out_file = f"out/{inst_name}.json"
        if not os.path.exists(out_file):
            continue
        data = json.load(open(out_file))
        mk300 = data.get('checker', {}).get('makespan')
        bd300 = data.get('bound')
        valid = data.get('checker', {}).get('valid')
        status = data.get('status')
        sec = data.get('seconds')
        
        mk60 = item['mk60']
        pr868 = item['pr868']
        
        diff_vs_60 = (mk300 - mk60) if (mk300 is not None and mk60 is not None) else 'n/a'
        diff_vs_868 = (mk300 - pr868) if (mk300 is not None and pr868 is not None) else 'n/a'
        
        results.append({
            'cell': item['cell'],
            'instance': item['file'],
            'PR868': pr868,
            'makespan_60s': mk60,
            'makespan_300s': mk300,
            'bound_300s': bd300,
            'diff_vs_60s': diff_vs_60,
            'diff_vs_PR868': diff_vs_868,
            'status_300s': status,
            'valid': valid,
            'seconds': sec
        })
    
    lines = [
        '# 300s Run Results on Top 5 Non-Optimal Rows Beating PR #868',
        '',
        f'Finished: {len(results)} of {len(INSTANCES)}. Settings: 300 s, 3 workers, seed 1, no warm start.',
        '',
        '| cell | PR #868 | 60s makespan | 300s makespan | 300s bound | diff vs 60s | diff vs PR868 | status | valid |',
        '|---|---|---|---|---|---|---|---|---|'
    ]
    for r in results:
        lines.append(f"| {r['cell']} | {r['PR868']} | {r['makespan_60s']} | {r['makespan_300s']} | {r['bound_300s']} | {r['diff_vs_60s']} | {r['diff_vs_PR868']} | {r['status_300s']} | {r['valid']} |")
        
    with open('RESULTS.md', 'w') as fh:
        fh.write('\n'.join(lines) + '\n')
    print('\n'.join(lines))

if __name__ == '__main__':
    if '--report' not in sys.argv:
        open('run.pid', 'w').write(f'pid {os.getpid()} pgid {os.getpgid(0)} started {time.strftime("%Y-%m-%d %H:%M:%S")}\n')
        threads = [threading.Thread(target=worker) for _ in range(PARALLEL)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
    report()
