"""300s run on the 10 lowest gap instances remaining among OPEN rows.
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
    {"cell": "hurinkrdata66", "file": "Hurinkrdata66.fjs", "pr868": 701, "best_prev": 708, "gap": 7},
    {"cell": "chambersbarnes8", "file": "ChambersBarnes8.fjs", "pr868": 875, "best_prev": 884, "gap": 9},
    {"cell": "hurinksdata24", "file": "Hurinksdata24.fjs", "pr868": 1000, "best_prev": 1009, "gap": 9},
    {"cell": "hurinkvdata7", "file": "Hurinkvdata7.fjs", "pr868": 480, "best_prev": 489, "gap": 9},
    {"cell": "hurinkrdata51", "file": "Hurinkrdata51.fjs", "pr868": 5408, "best_prev": 5418, "gap": 10},
    {"cell": "chambersbarnes6", "file": "ChambersBarnes6.fjs", "pr868": 863, "best_prev": 875, "gap": 12},
    {"cell": "hurinkedata10", "file": "Hurinkedata10.fjs", "pr868": 738, "best_prev": 750, "gap": 12},
    {"cell": "hurinksdata60", "file": "Hurinksdata60.fjs", "pr868": 935, "best_prev": 947, "gap": 12},
    {"cell": "hurinksdata62", "file": "Hurinksdata62.fjs", "pr868": 939, "best_prev": 951, "gap": 12},
    {"cell": "hurinkedata60", "file": "Hurinkedata60.fjs", "pr868": 917, "best_prev": 930, "gap": 13},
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
        
        prev_mk = item['best_prev']
        pr868 = item['pr868']
        
        diff_vs_prev = (mk300 - prev_mk) if (mk300 is not None and prev_mk is not None) else 'n/a'
        gap_vs_pr = (mk300 - pr868) if (mk300 is not None and pr868 is not None) else 'n/a'
        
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
            'prev_score': prev_mk,
            'prev_gap': item['gap'],
            'makespan_300s': mk300,
            'bound_300s': bd300,
            'progress': diff_vs_prev,
            '300s_vs_PR868': gap_vs_pr,
            'outcome': outcome,
            'status_300s': status,
            'valid': valid,
            'seconds': sec
        })
    
    lines = [
        '# 300s Run Results on 10 Lowest Gap Instances',
        '',
        f'Finished: {len(results)} of {len(INSTANCES)}. Settings: 300 s, 3 workers, seed 1, no warm start.',
        '',
        '| cell | PR #868 | prev score | prev gap | 300s makespan | 300s bound | progress | 300s vs PR868 | outcome | valid | seconds |',
        '|---|---|---|---|---|---|---|---|---|---|---|'
    ]
    for r in results:
        p_str = f"{r['progress']}" if r['progress'] != 'n/a' and r['progress'] <= 0 else f"+{r['progress']}"
        lines.append(f"| {r['cell']} | {r['PR868']} | {r['prev_score']} | +{r['prev_gap']} | {r['makespan_300s']} | {r['bound_300s']} | {p_str} | {r['300s_vs_PR868']} | {r['outcome']} | {r['valid']} | {r['seconds']} |")
        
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
