"""Boss (2026-12-28 night): 45-min reviewer rounds until one round does not move the result at all.
First the railway rows 8e1a344085, e261b085f6, f980ce9d08 and 6ad341a037 (one core each); in the remaining capacity the RBAC group-2 rows,
f0ccf4ffbe first, then thickest margin first (Joey runs the thinnest from his clip on the Pi; his three rows are left out here).
Cap (Boss): no round starts at or after 09:20 Israel time; a round that started earlier is allowed to finish. Same reviewer programs as the earlier win-checks:
railway = the version 5 NOVELTY reviewer's ILS (scans/2026-12-24-andy-rail-hot40/code/ils), RBAC = the version 4 NOVELTY reviewer's lns.py (1 CP-SAT worker).
A row that reaches or beats ours keeps running until it is final (Boss, 2026-12-28).
Cores used = the number in code/slots.txt (read before every start, so it can be changed mid-run). Results: rows/<h10>/rN.*, events.txt.
usage: python3 ovn28.py CAP_EPOCH   (the epoch of 09:20 Israel time)"""
import csv, os, re, subprocess, sys, threading, time, lzma
from datetime import datetime
from zoneinfo import ZoneInfo
# (run from the workspace root)
D = 'scans/2026-12-28-andy-overnight'; PY = '.venv-research/bin/python'; CHK = 'scans/2026-12-22-andy-check-ilp-rail/code/chk.sh'
SECS = 2700; CAP = float(sys.argv[1]); MARGIN = 600
EV = open(D + '/events.txt', 'a'); LK = threading.Lock()
def ev(s):
    with LK:
        t = time.time(); EV.write(time.strftime('[%H:%M:%SZ', time.gmtime(t)) + datetime.fromtimestamp(t, ZoneInfo('Asia/Jerusalem')).strftime(' | %H:%M Israel] ') + s + '\n'); EV.flush()
def lits_of(src):
    f = lzma.open(src, 'rt') if src.endswith('.xz') else open(src)
    t = []
    for line in f:
        s = line.split()
        if not s or s[0] in ('c', 's', 'o'): continue
        if s[0] == 'v': s = s[1:]
        if len(s) == 1 and set(s[0]) <= {'0', '1'}: t = [str(i + 1) if ch == '1' else str(-(i + 1)) for i, ch in enumerate(s[0])]
        else: t += s
    return [x for x in t if x != '0']
def to_v(src, dst): open(dst, 'w').write('v ' + ' '.join(lits_of(src)) + '\n')
def chk(f, inst, tag):
    v = f + '.chkv'; to_v(f, v)
    o = subprocess.run(['bash', CHK, v, inst, tag], capture_output=True, text=True).stdout.split(); os.remove(v)
    return int(o[o.index('cost') + 1]) if 'VALID' in o and 'True' in o else None
RAILI = 'runs/2026-12-22-2006-maxsat-railway5/claim/data/inst'; RF = 'runs/2026-12-27-1900-maxsat-railway6/evidence_src/reviewer_final'
RB = 'runs/2026-12-24-1830-maxsat-prbac4'; RBW = RB + '/panel/work-novelty'
RAIL = [('8e1a34408598a551034c64197df6cbba', 73901), ('e261b085f69e740b24ab7cfa112d8443', 152910), ('f980ce9d0885185589a767b556970122', 116343), ('6ad341a03765d944df57fa97b9500846', 2014319)]
RBAC = {  # h10: reviewer's best answer from the v4 panel (from published MSE assignments)
 'f0ccf4ffbe': '2023_300s__NuWLS-c_static', '8f584c205b': '2023_300s__NuWLS-c_static', '3dce69ff05': '2023_300s__NuWLS-c_band', '8512fdbd5d': '2023_300s__NuWLS-c_band',
 '58623ef6eb': '2023_300s__tt-open-wbo-inc-Glucose4_1', '42be37d6ac': '2023_300s__tt-open-wbo-inc-Glucose4_1', '42d9e264ef': '2024_300s__Loandra', 'df26d31e58': '2023_300s__tt-open-wbo-inc-IntelSATSolver',
 'c17483a1d7': 'chain', '5386b73b52': '2023_300s__NuWLS-c_static', '01029824ed': 'chain', '2a583f314a': '2024_300s__SPB-MaxSAT-c', 'dee1c3978e': '2024_300s__noSAT-MaxSAT',
 '31fc407fa2': 'chain', 'c4defc6368': '1707__Aperture-GBG', '33e468973f': '1707__Aperture-GBG', '86537f85a6': '1707__Aperture-GBG', 'c417b6b746': 'extra'}
full = {r['hash'][:10]: r for r in csv.DictReader(open(RB + '/claim/rows.csv'))}
QUEUE = [dict(kind='rail', h=h, ours=o, start=f'{RF}/{h}.sol.xz') for h, o in RAIL] + \
        [dict(kind='rbac', h=full[h]['hash'], ours=int(full[h]['ours']), start=f'{RBW}/out/{p}__{full[h]["hash"]}.lns.v') for h, p in RBAC.items()]
def inst(r): return f'{RAILI}/{r["h"]}.wcnf.xz' if r['kind'] == 'rail' else f'{RB}/claim/data/inst/{r["h"]}.wcnf.xz'
def slots():
    try: return max(0, int(open(D + '/code/slots.txt').read().split()[0]))
    except Exception: return 6
busy = 0; qi = 0; QL = threading.Lock()
def one(r):
    global busy
    h10 = r['h'][:10]; O = f'{D}/rows/{h10}'; os.makedirs(O, exist_ok=True)
    cur = f'{O}/r0.sol'; to_v(r['start'], cur); b = chk(cur, inst(r), h10)
    if b is None: ev(f'{r["kind"]} {h10}: start answer not valid, row not run'); return
    ev(f'{r["kind"]} {h10}: row start, reviewer at {b}, ours {r["ours"]}')
    n = 0; fails = 0
    while True:
        if time.time() >= CAP: ev(f'{r["kind"]} {h10}: 09:20 cap reached: no new round; NOT FINAL, reviewer at {b} (ours {r["ours"]})' + ('; REVIEWER AT OR BELOW OURS' if b <= r['ours'] else '')); return
        n += 1; out = f'{O}/r{n}.sol'; seed = 300 + n
        if r['kind'] == 'rbac': cmd = f'nice -n 10 {PY} -I {RBW}/lns.py {inst(r)} {cur} {SECS} {seed} {out} 4 1 > {O}/r{n}.log 2>&1'
        else: cmd = f'ulimit -v 3000000; nice -n 10 scans/2026-12-24-andy-rail-hot40/code/ils {inst(r)} {cur} {SECS} {seed} {out} > {O}/r{n}.log 2>&1'
        ev(f'{r["kind"]} {h10}: round {n} (45 min, seed {seed}) start from {b}')
        try: subprocess.run(['bash', '-c', cmd], timeout=SECS + 900)
        except subprocess.TimeoutExpired: pass
        c = chk(out, inst(r), h10) if os.path.exists(out) else None
        if c is None:
            fails += 1; ev(f'{r["kind"]} {h10}: round {n} gave no valid answer; stays {b}' + ('; two failures, row stopped' if fails >= 2 else '; retrying with a new seed'))
            if fails >= 2: return
            continue
        # Boss (2026-12-28): reaching or beating ours does NOT stop the row; it runs on to its final number (the number to beat on a reclaim).
        if c < b:
            ev(f'{r["kind"]} {h10}: round {n}: reviewer {b} -> {c} (-{b - c}), ours {r["ours"]}: still moving' + ('; REVIEWER AT OR BELOW OURS (win lost for now), row continues' if c <= r['ours'] else '')); b, cur = c, out; continue
        ev(f'{r["kind"]} {h10}: round {n}: no move ({b}); FINAL NUMBER {b}, ours {r["ours"]} ({r["ours"] - b}): ' + ('WIN HOLDS' if r['ours'] < b else f'WIN LOST; number to beat {b}')); return
def worker(r):
    global busy
    try: one(r)
    except Exception as e: ev(f'{r["kind"]} {r["h"][:10]}: driver error {e!r}')
    finally:
        with QL: busy -= 1
ev(f'overnight run start; cap {datetime.fromtimestamp(CAP, ZoneInfo("Asia/Jerusalem")):%H:%M} Israel; {len(QUEUE)} rows queued; slots {slots()}')
T = []
while True:
    with QL:
        if qi >= len(QUEUE) and busy == 0: break
        can = qi < len(QUEUE) and busy < slots() and time.time() < CAP
        if can: r = QUEUE[qi]; qi += 1; busy += 1
    if can:
        t = threading.Thread(target=worker, args=(r,)); t.start(); T.append(t); time.sleep(2); continue
    if qi < len(QUEUE) and time.time() >= CAP:
        with QL: left = [x['h'][:10] for x in QUEUE[qi:]]; qi = len(QUEUE)
        ev(f'09:20 cap: {len(left)} rows not started: {" ".join(left)}')
    time.sleep(20)
[t.join() for t in T]
ev('overnight run finished')
