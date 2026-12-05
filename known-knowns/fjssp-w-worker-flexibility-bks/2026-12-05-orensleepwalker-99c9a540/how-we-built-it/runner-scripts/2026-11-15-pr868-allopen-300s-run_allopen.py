"""300s run on ALL 23 remaining OPEN instances from PR #868.
Runs 2 instances in parallel with 3 workers each, seed 1.
For instances that have an existing solution, passes it as a warm start.
"""
import os, sys, json, time, subprocess, threading, csv, resource

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)

PR868_DIR = os.path.abspath('../2026-11-15-pr868-filter')
PY = 'WORKSPACE/.venv-optiwindnet/bin/python'
SOLVE_PY = os.path.join(PR868_DIR, 'attempts/cpsat/code/solve.py')
DATA_INST = os.path.join(PR868_DIR, 'data/inst')

INSTANCES = [
    {"cell": "chambersbarnes6", "file": "ChambersBarnes6.fjs", "pr868": 863, "best_prev": 863, "hint": "../2026-11-15-pr868-brink2-600s/out/ChambersBarnes6.json"},
    {"cell": "hurinkedata62", "file": "Hurinkedata62.fjs", "pr868": 897, "best_prev": 897, "hint": "../2026-11-15-pr868-seedchange-600s/out/Hurinkedata62.json"},
    {"cell": "hurinksdata56", "file": "Hurinksdata56.fjs", "pr868": 7895, "best_prev": 7895, "hint": "../2026-11-15-pr868-seedchange-600s/out/Hurinksdata56.json"},
    {"cell": "hurinksdata62", "file": "Hurinksdata62.fjs", "pr868": 939, "best_prev": 939, "hint": "../2026-11-15-pr868-brink2-600s/out/Hurinksdata62.json"},
    {"cell": "hurinkedata60", "file": "Hurinkedata60.fjs", "pr868": 917, "best_prev": 929, "hint": "../2026-11-15-pr868-lowest10-300s/out/Hurinkedata60.json"},
    {"cell": "chambersbarnes10", "file": "ChambersBarnes10.fjs", "pr868": 855, "best_prev": 870, "hint": "../2026-11-15-pr868-filter/out/ChambersBarnes10.json"},
    {"cell": "hurinkedata50", "file": "Hurinkedata50.fjs", "pr868": 6067, "best_prev": 6082, "hint": "../2026-11-15-pr868-filter/out/Hurinkedata50.json"},
    {"cell": "hurinksdata2", "file": "Hurinksdata2.fjs", "pr868": 870, "best_prev": 885, "hint": "../2026-11-15-pr868-filter/out/Hurinksdata2.json"},
    {"cell": "hurinksdata28", "file": "Hurinksdata28.fjs", "pr868": 908, "best_prev": 923, "hint": "../2026-11-15-pr868-filter/out/Hurinksdata28.json"},
    {"cell": "hurinkedata66", "file": "Hurinkedata66.fjs", "pr868": 864, "best_prev": 880, "hint": "../2026-11-15-pr868-filter/out/Hurinkedata66.json"},
    {"cell": "hurinkedata17", "file": "Hurinkedata17.fjs", "pr868": 1071, "best_prev": 1089, "hint": "../2026-11-15-pr868-filter/out/Hurinkedata17.json"},
    {"cell": "hurinkvdata50", "file": "Hurinkvdata50.fjs", "pr868": 5608, "best_prev": 5630, "hint": "../2026-11-15-pr868-filter/out/Hurinkvdata50.json"},
    {"cell": "chambersbarnes13", "file": "ChambersBarnes13.fjs", "pr868": 864, "best_prev": 887, "hint": "../2026-11-15-pr868-filter/out/ChambersBarnes13.json"},
    {"cell": "hurinkrdata59", "file": "Hurinkrdata59.fjs", "pr868": 664, "best_prev": 690, "hint": "../2026-11-15-pr868-filter/out/Hurinkrdata59.json"},
    {"cell": "hurinksdata27", "file": "Hurinksdata27.fjs", "pr868": 904, "best_prev": 931, "hint": "../2026-11-15-pr868-filter/out/Hurinksdata27.json"},
    {"cell": "chambersbarnes2", "file": "ChambersBarnes2.fjs", "pr868": 852, "best_prev": 881, "hint": "../2026-11-15-pr868-filter/out/ChambersBarnes2.json"},
    {"cell": "hurinksdata59", "file": "Hurinksdata59.fjs", "pr868": 954, "best_prev": 983, "hint": "../2026-11-15-pr868-filter/out/Hurinksdata59.json"},
    {"cell": "hurinksdata57", "file": "Hurinksdata57.fjs", "pr868": 1000, "best_prev": 1032, "hint": "../2026-11-15-pr868-filter/out/Hurinksdata57.json"},
    {"cell": "chambersbarnes3", "file": "ChambersBarnes3.fjs", "pr868": 857, "best_prev": 891, "hint": "../2026-11-15-pr868-filter/out/ChambersBarnes3.json"},
    {"cell": "chambersbarnes11", "file": "ChambersBarnes11.fjs", "pr868": 846, "best_prev": 883, "hint": "../2026-11-15-pr868-filter/out/ChambersBarnes11.json"},
    {"cell": "hurinkedata59", "file": "Hurinkedata59.fjs", "pr868": 889, "best_prev": 929, "hint": "../2026-11-15-pr868-filter/out/Hurinkedata59.json"},
    {"cell": "hurinksdata25", "file": "Hurinksdata25.fjs", "pr868": 861, "best_prev": 903, "hint": "../2026-11-15-pr868-filter/out/Hurinksdata25.json"},
    {"cell": "chambersbarnes14", "file": "ChambersBarnes14.fjs", "pr868": 848, "best_prev": 892, "hint": "../2026-11-15-pr868-filter/out/ChambersBarnes14.json"},
]

SECS = 300
WORKERS = 3
SEED = 1
PARALLEL = 2

lock = threading.Lock()
queue = list(INSTANCES)

def limit_memory():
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
        hint_path = os.path.abspath(item['hint']) if item.get('hint') else None
        if hint_path and os.path.exists(hint_path):
            cmd.append(hint_path)
            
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
        '# 300s Run Results on ALL 23 Remaining Open Instances',
        '',
        f'Finished: {len(results)} of {len(INSTANCES)}. Settings: 300 s, 3 workers, seed 1, warm start where available.',
        '',
        '| cell | PR #868 | prev score | 300s makespan | 300s bound | progress | 300s vs PR868 | outcome | valid | seconds |',
        '|---|---|---|---|---|---|---|---|---|---|'
    ]
    for r in results:
        p_str = f"{r['progress']}" if r['progress'] != 'n/a' and r['progress'] <= 0 else f"+{r['progress']}"
        lines.append(f"| {r['cell']} | {r['PR868']} | {r['prev_score']} | {r['makespan_300s']} | {r['bound_300s']} | {p_str} | {r['300s_vs_PR868']} | {r['outcome']} | {r['valid']} | {r['seconds']} |")
        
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
