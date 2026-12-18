"""450s run with WARM START on the 3 instances:
- hurinkedata62 (warm started from 60s solution: 903, PR #868: 897, gap: +6)
- chambersbarnes1 (warm started from 60s solution: 869, PR #868: 863, gap: +6)
- chambersbarnes9 (warm started from 60s solution: 862, PR #868: 860, gap: +2)

Runs 2 instances in parallel with 3 workers each, seed 1.
"""
import os, sys, json, time, subprocess, threading, csv, resource

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)

PR868_DIR = os.path.abspath('../2026-11-15-pr868-filter')
PY = 'WORKSPACE/.venv-optiwindnet/bin/python'
SOLVE_PY = os.path.join(PR868_DIR, 'attempts/cpsat/code/solve.py')
DATA_INST = os.path.join(PR868_DIR, 'data/inst')
HINTS_DIR = os.path.join(PR868_DIR, 'out')

INSTANCES = [
    {"cell": "chambersbarnes9", "file": "ChambersBarnes9.fjs", "hint_file": "ChambersBarnes9.json", "pr868": 860, "warm_start_mk": 862, "gap": 2},
    {"cell": "hurinkedata62", "file": "Hurinkedata62.fjs", "hint_file": "Hurinkedata62.json", "pr868": 897, "warm_start_mk": 903, "gap": 6},
    {"cell": "chambersbarnes1", "file": "ChambersBarnes1.fjs", "hint_file": "ChambersBarnes1.json", "pr868": 863, "warm_start_mk": 869, "gap": 6},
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
        hint_path = os.path.join(HINTS_DIR, item['hint_file'])
        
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
        mk450 = data.get('checker', {}).get('makespan')
        bd450 = data.get('bound')
        valid = data.get('checker', {}).get('valid')
        status = data.get('status')
        sec = data.get('seconds')
        
        warm_mk = item['warm_start_mk']
        pr868 = item['pr868']
        
        diff_vs_warm = (mk450 - warm_mk) if (mk450 is not None and warm_mk is not None) else 'n/a'
        gap_vs_pr = (mk450 - pr868) if (mk450 is not None and pr868 is not None) else 'n/a'
        
        if mk450 is not None and pr868 is not None:
            if mk450 < pr868:
                outcome = f"BEATS_PR868 (-{pr868 - mk450})"
            elif bd450 is not None and bd450 >= pr868:
                outcome = f"CLOSED (Optimal @ {mk450})"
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
            'warm_start_score': warm_mk,
            'warm_gap': item['gap'],
            'makespan_450s': mk450,
            'bound_450s': bd450,
            'progress': diff_vs_warm,
            '450s_vs_PR868': gap_vs_pr,
            'outcome': outcome,
            'status_450s': status,
            'valid': valid,
            'seconds': sec
        })
    
    lines = [
        '# 450s Warm-Start Run Results on 3 Instances',
        '',
        f'Finished: {len(results)} of {len(INSTANCES)}. Settings: 450 s, 3 workers, seed 1, warm start from 60s solution.',
        '',
        '| cell | PR #868 | warm-start score | initial gap | 450s makespan | 450s bound | progress | 450s vs PR868 | outcome | valid | seconds |',
        '|---|---|---|---|---|---|---|---|---|---|---|'
    ]
    for r in results:
        p_str = f"{r['progress']}" if r['progress'] != 'n/a' and r['progress'] <= 0 else f"+{r['progress']}"
        lines.append(f"| {r['cell']} | {r['PR868']} | {r['warm_start_score']} | +{r['warm_gap']} | {r['makespan_450s']} | {r['bound_450s']} | {p_str} | {r['450s_vs_PR868']} | {r['outcome']} | {r['valid']} | {r['seconds']} |")
        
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
