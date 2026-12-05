"""300s run on the 12 smallest gap instances to beat PR #868.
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
    {"cell": "hurinkrdata53", "file": "Hurinkrdata53.fjs", "pr868": 5410, "best_prev": 5411, "gap": 1},
    {"cell": "hurinkvdata4", "file": "Hurinkvdata4.fjs", "pr868": 546, "best_prev": 549, "gap": 3},
    {"cell": "hurinkedata49", "file": "Hurinkedata49.fjs", "pr868": 5956, "best_prev": 5959, "gap": 3},
    {"cell": "chambersbarnes7", "file": "ChambersBarnes7.fjs", "pr868": 840, "best_prev": 844, "gap": 4},
    {"cell": "hurinkedata2", "file": "Hurinkedata2.fjs", "pr868": 812, "best_prev": 816, "gap": 4},
    {"cell": "chambersbarnes9", "file": "ChambersBarnes9.fjs", "pr868": 860, "best_prev": 862, "gap": 2},
    {"cell": "hurinkedata12", "file": "Hurinkedata12.fjs", "pr868": 851, "best_prev": 856, "gap": 5},
    {"cell": "hurinkrdata60", "file": "Hurinkrdata60.fjs", "pr868": 692, "best_prev": 697, "gap": 5},
    {"cell": "hurinkrdata64", "file": "Hurinkrdata64.fjs", "pr868": 590, "best_prev": 595, "gap": 5},
    {"cell": "chambersbarnes1", "file": "ChambersBarnes1.fjs", "pr868": 863, "best_prev": 869, "gap": 6},
    {"cell": "hurinkedata62", "file": "Hurinkedata62.fjs", "pr868": 897, "best_prev": 903, "gap": 6},
    {"cell": "hurinksdata53", "file": "Hurinksdata53.fjs", "pr868": 7337, "best_prev": 7344, "gap": 7},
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
        '# 300s Run Results on 12 Smallest Gap Instances',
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
