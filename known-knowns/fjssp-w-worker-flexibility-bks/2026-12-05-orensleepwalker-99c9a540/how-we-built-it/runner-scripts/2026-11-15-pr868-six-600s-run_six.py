"""600s run with WARM START on:
- 5 trailing instances:
  1. hurinksdata2 (PR: 870, warm start: 873, gap: +3)
  2. hurinksdata57 (PR: 1000, warm start: 1005, gap: +5)
  3. hurinkedata59 (PR: 889, warm start: 895, gap: +6)
  4. chambersbarnes10 (PR: 855, warm start: 861, gap: +6)
  5. hurinksdata25 (PR: 861, warm start: 879, gap: +18)
- 1 chosen tie at random:
  6. chambersbarnes3 (PR: 857, warm start: 857, gap: 0 / TIE)

Runs 2 instances in parallel with 3 workers each, seed 1.
"""
import os, sys, json, time, subprocess, threading, csv, resource

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)

PR868_DIR = os.path.abspath('../2026-11-15-pr868-filter')
ALLOPEN_DIR = os.path.abspath('../2026-11-15-pr868-allopen-300s')
PY = 'WORKSPACE/.venv-optiwindnet/bin/python'
SOLVE_PY = os.path.join(PR868_DIR, 'attempts/cpsat/code/solve.py')
DATA_INST = os.path.join(PR868_DIR, 'data/inst')
HINTS_DIR = os.path.join(ALLOPEN_DIR, 'out')

INSTANCES = [
    {"cell": "hurinksdata2", "file": "Hurinksdata2.fjs", "hint": "Hurinksdata2.json", "pr868": 870, "warm_start_mk": 873, "gap": 3},
    {"cell": "hurinksdata57", "file": "Hurinksdata57.fjs", "hint": "Hurinksdata57.json", "pr868": 1000, "warm_start_mk": 1005, "gap": 5},
    {"cell": "hurinkedata59", "file": "Hurinkedata59.fjs", "hint": "Hurinkedata59.json", "pr868": 889, "warm_start_mk": 895, "gap": 6},
    {"cell": "chambersbarnes10", "file": "ChambersBarnes10.fjs", "hint": "ChambersBarnes10.json", "pr868": 855, "warm_start_mk": 861, "gap": 6},
    {"cell": "hurinksdata25", "file": "Hurinksdata25.fjs", "hint": "Hurinksdata25.json", "pr868": 861, "warm_start_mk": 879, "gap": 18},
    {"cell": "chambersbarnes3", "file": "ChambersBarnes3.fjs", "hint": "ChambersBarnes3.json", "pr868": 857, "warm_start_mk": 857, "gap": 0},
]

SECS = 600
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
        hint_path = os.path.join(HINTS_DIR, item['hint'])
        
        if os.path.exists(out_file):
            continue
            
        cmd = [
            PY, '-I', SOLVE_PY,
            os.path.join(DATA_INST, item['file']),
            str(SECS), str(WORKERS), str(SEED), tmp_file, hint_path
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
        mk600 = data.get('checker', {}).get('makespan')
        bd600 = data.get('bound')
        valid = data.get('checker', {}).get('valid')
        status = data.get('status')
        sec = data.get('seconds')
        
        warm_mk = item['warm_start_mk']
        pr868 = item['pr868']
        
        diff_vs_warm = (mk600 - warm_mk) if (mk600 is not None and warm_mk is not None) else 'n/a'
        gap_vs_pr = (mk600 - pr868) if (mk600 is not None and pr868 is not None) else 'n/a'
        
        if mk600 is not None and pr868 is not None:
            if mk600 < pr868:
                outcome = f"BEATS_PR868 (-{pr868 - mk600})"
            elif bd600 is not None and bd600 >= pr868:
                outcome = f"CLOSED (Optimal @ {mk600})"
            elif mk600 == pr868:
                outcome = "TIE (0)"
            else:
                outcome = f"TRAILING (+{mk600 - pr868})"
        else:
            outcome = status

        results.append({
            'cell': item['cell'],
            'instance': item['file'],
            'PR868': pr868,
            'warm_start_score': warm_mk,
            'warm_gap': item['gap'],
            'makespan_600s': mk600,
            'bound_600s': bd600,
            'progress': diff_vs_warm,
            '600s_vs_PR868': gap_vs_pr,
            'outcome': outcome,
            'status_600s': status,
            'valid': valid,
            'seconds': sec
        })
    
    lines = [
        '# 600s Run Results on 5 Trailing + 1 Random Tie (chambersbarnes3)',
        '',
        f'Finished: {len(results)} of {len(INSTANCES)}. Settings: 600 s, 3 workers, seed 1, warm start from 300s solutions.',
        '',
        '| cell | PR #868 | warm score | initial gap | 600s makespan | 600s bound | progress | 600s vs PR868 | outcome | valid | seconds |',
        '|---|---|---|---|---|---|---|---|---|---|---|'
    ]
    for r in results:
        p_str = f"{r['progress']}" if r['progress'] != 'n/a' and r['progress'] <= 0 else f"+{r['progress']}"
        lines.append(f"| {r['cell']} | {r['PR868']} | {r['warm_start_score']} | +{r['warm_gap']} | {r['makespan_600s']} | {r['bound_600s']} | {p_str} | {r['600s_vs_PR868']} | {r['outcome']} | {r['valid']} | {r['seconds']} |")
        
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
