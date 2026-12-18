"""600s run on:
1. hurinkedata57: The one that remained OPEN from the 1-2 points run (currently tied with PR #868 at 916, LB: 758).
2. hurinkedata26: The open instance with the largest gap to PR #868 (PR: 937, 60s: 987, Gap: +50 / +5.34%, LB: 868).
Runs in parallel with 3 workers each, seed 1, no warm start.
"""
import os, sys, json, time, subprocess, threading, csv, resource

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)

PR868_DIR = os.path.abspath('../2026-11-15-pr868-filter')
PY = 'WORKSPACE/.venv-optiwindnet/bin/python'
SOLVE_PY = os.path.join(PR868_DIR, 'attempts/cpsat/code/solve.py')
DATA_INST = os.path.join(PR868_DIR, 'data/inst')

INSTANCES = [
    {"cell": "hurinkedata57", "file": "Hurinkedata57.fjs", "pr868": 916, "prev_mk": 916, "prev_gap": 0, "prev_source": "300s (TIE)"},
    {"cell": "hurinkedata26", "file": "Hurinkedata26.fjs", "pr868": 937, "prev_mk": 987, "prev_gap": 50, "prev_source": "60s (GAP +50)"},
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
        mk600 = data.get('checker', {}).get('makespan')
        bd600 = data.get('bound')
        valid = data.get('checker', {}).get('valid')
        status = data.get('status')
        sec = data.get('seconds')
        
        prev_mk = item['prev_mk']
        pr868 = item['pr868']
        
        diff_vs_prev = (mk600 - prev_mk) if (mk600 is not None and prev_mk is not None) else 'n/a'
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
            'prev_score': prev_mk,
            'prev_source': item['prev_source'],
            'makespan_600s': mk600,
            'bound_600s': bd600,
            'progress': diff_vs_prev,
            '600s_vs_PR868': gap_vs_pr,
            'outcome': outcome,
            'status_600s': status,
            'valid': valid,
            'seconds': sec
        })
    
    lines = [
        '# 600s Run Results: hurinkedata57 & hurinkedata26',
        '',
        f'Finished: {len(results)} of {len(INSTANCES)}. Settings: 600 s, 3 workers, seed 1, no warm start.',
        '',
        '| cell | PR #868 | prev score (source) | 600s makespan | 600s bound | progress | 600s vs PR868 | outcome | valid | seconds |',
        '|---|---|---|---|---|---|---|---|---|---|'
    ]
    for r in results:
        p_str = f"{r['progress']}" if r['progress'] != 'n/a' and r['progress'] <= 0 else f"+{r['progress']}"
        lines.append(f"| {r['cell']} | {r['PR868']} | {r['prev_score']} ({r['prev_source']}) | {r['makespan_600s']} | {r['bound_600s']} | {p_str} | {r['600s_vs_PR868']} | {r['outcome']} | {r['valid']} | {r['seconds']} |")
        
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
