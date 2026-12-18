"""450s run on Option A (the 4 largest current gaps to beat PR #868).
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
    {"cell": "hurinkedata25", "file": "Hurinkedata25.fjs", "pr868": 819, "prev_mk": 902, "prev_time": "60s", "prev_gap": 83},
    {"cell": "hurinkrdata49", "file": "Hurinkrdata49.fjs", "pr868": 4840, "prev_mk": 4922, "prev_time": "60s", "prev_gap": 82},
    {"cell": "hurinksdata51", "file": "Hurinksdata51.fjs", "pr868": 7043, "prev_mk": 7113, "prev_time": "300s", "prev_gap": 70},
    {"cell": "hurinkvdata56", "file": "Hurinkvdata56.fjs", "pr868": 4223, "prev_mk": 4291, "prev_time": "60s", "prev_gap": 68},
]

SECS = 450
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
        mk450 = data.get('checker', {}).get('makespan')
        bd450 = data.get('bound')
        valid = data.get('checker', {}).get('valid')
        status = data.get('status')
        sec = data.get('seconds')
        
        prev_mk = item['prev_mk']
        pr868 = item['pr868']
        
        diff_vs_prev = (mk450 - prev_mk) if (mk450 is not None and prev_mk is not None) else 'n/a'
        gap_vs_pr = (mk450 - pr868) if (mk450 is not None and pr868 is not None) else 'n/a'
        
        if mk450 is not None and pr868 is not None:
            if mk450 < pr868:
                outcome = f"BEATS_PR868 (-{pr868 - mk450})"
            elif mk450 == pr868:
                outcome = "TIE (0)"
            else:
                outcome = f"TRAILING (+{mk450 - pr868})"
        else:
            outcome = status

        results.append({
            'cell': item['cell'],
            'instance': item['file'],
            'PR868': pr868,
            'prev_time': item['prev_time'],
            'prev_mk': prev_mk,
            'prev_gap': item['prev_gap'],
            'makespan_450s': mk450,
            'bound_450s': bd450,
            'diff_vs_prev': diff_vs_prev,
            'gap_450s': gap_vs_pr,
            'outcome': outcome,
            'status_450s': status,
            'valid': valid,
            'seconds': sec
        })
    
    lines = [
        '# 450s Run Results on Top 4 Largest Gaps (Option A)',
        '',
        f'Finished: {len(results)} of {len(INSTANCES)}. Settings: 450 s, 3 workers, seed 1, no warm start.',
        '',
        '| cell | PR #868 | prev score (time) | prev gap | 450s makespan | 450s bound | progress | 450s vs PR868 | outcome | valid |',
        '|---|---|---|---|---|---|---|---|---|---|'
    ]
    for r in results:
        p_vs_prev = f"{r['diff_vs_prev']}" if r['diff_vs_prev'] != 'n/a' and r['diff_vs_prev'] <= 0 else f"+{r['diff_vs_prev']}"
        lines.append(f"| {r['cell']} | {r['PR868']} | {r['prev_mk']} ({r['prev_time']}) | +{r['prev_gap']} | {r['makespan_450s']} | {r['bound_450s']} | {p_vs_prev} | {r['gap_450s']} | {r['outcome']} | {r['valid']} |")
        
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
