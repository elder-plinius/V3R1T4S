"""300s run on all 10 TIED rows from PR #868 filter.
In the 60s run, each of these tied PR #868's value, and none reached their lower bound.
A 1-point reduction turns them into confirmed wins against PR #868.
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
    {"cell": "hurinkvdata6", "file": "Hurinkvdata6.fjs", "pr868": 456, "mk60": 456, "bd60": 332},
    {"cell": "hurinkvdata8", "file": "Hurinkvdata8.fjs", "pr868": 437, "mk60": 437, "bd60": 355},
    {"cell": "fattahi19", "file": "Fattahi19.fjs", "pr868": 994, "mk60": 994, "bd60": 703},
    {"cell": "hurinksdata64", "file": "Hurinksdata64.fjs", "pr868": 842, "mk60": 842, "bd60": 828},
    {"cell": "hurinksdata22", "file": "Hurinksdata22.fjs", "pr868": 793, "mk60": 793, "bd60": 658},
    {"cell": "hurinkedata58", "file": "Hurinkedata58.fjs", "pr868": 810, "mk60": 810, "bd60": 706},
    {"cell": "hurinkedata63", "file": "Hurinkedata63.fjs", "pr868": 364, "mk60": 364, "bd60": 320},
    {"cell": "hurinkedata65", "file": "Hurinkedata65.fjs", "pr868": 875, "mk60": 875, "bd60": 806},
    {"cell": "hurinkrdata54", "file": "Hurinkrdata54.fjs", "pr868": 5859, "mk60": 5859, "bd60": 5384},
    {"cell": "behnkegeiger5", "file": "Behnke5.fjs", "pr868": 84, "mk60": 84, "bd60": 65},
]

SECS = 300
WORKERS = 3
SEED = 1
PARALLEL = 2

lock = threading.Lock()
queue = list(INSTANCES)

def limit_memory():
    # 4GB virtual memory limit per solver process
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
        
        diff_vs_pr = (mk300 - pr868) if (mk300 is not None and pr868 is not None) else 'n/a'
        
        if mk300 is not None and pr868 is not None:
            if mk300 < pr868:
                outcome = f"BEATS_PR868 (-{pr868 - mk300})"
            elif bd300 is not None and bd300 >= pr868:
                outcome = f"CLOSED (Optimal @ {mk300})"
            elif mk300 == pr868:
                outcome = "TIE (0)"
            else:
                outcome = f"TRAILING (+{mk300 - pr868})"
        else:
            outcome = status

        results.append({
            'cell': item['cell'],
            'instance': item['file'],
            'PR868': pr868,
            'makespan_60s': mk60,
            'makespan_300s': mk300,
            'bound_300s': bd300,
            'diff_vs_pr': diff_vs_pr,
            'outcome': outcome,
            'status_300s': status,
            'valid': valid,
            'seconds': sec
        })
    
    lines = [
        '# 300s Run Results on All 10 Tied Rows (PR #868 Filter)',
        '',
        f'Finished: {len(results)} of {len(INSTANCES)}. Settings: 300 s, 3 workers, seed 1, no warm start.',
        '',
        '| cell | PR #868 | 60s score | 300s makespan | 300s bound | 300s vs PR868 | outcome | valid | seconds |',
        '|---|---|---|---|---|---|---|---|---|'
    ]
    for r in results:
        lines.append(f"| {r['cell']} | {r['PR868']} | {r['makespan_60s']} | {r['makespan_300s']} | {r['bound_300s']} | {r['diff_vs_pr']} | {r['outcome']} | {r['valid']} | {r['seconds']} |")
        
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
