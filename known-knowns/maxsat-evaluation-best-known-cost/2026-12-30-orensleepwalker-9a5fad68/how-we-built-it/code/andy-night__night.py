"""Night run on the D1 rows (Boss, 2026-12-26 ~02:00 Israel; cap 8.5 h from the start).
Built from scans/2026-12-25-andy-day/code/day.py (same reviewer programs, solvers and checks). Boss's rules:
- Reviewers have priority. Order: 04d42d7d0d, 21c1124f8b; then 0803cb5e95, 3d12ebd885, 6ad341a037; then 7d70d6baf8, a8eb6020fc.
- Each row's first round here is 30 min, later rounds 45 min. One round without improvement = final number to beat.
- Never kill or shorten a reviewer round: a round that starts before the cap gets its full length. Nothing new starts after the cap.
- Solvers get cores only when no reviewer is waiting; order by chance of winning or proving optimum, cc67aa32d1 first.
  Solver steps are not shortened either; a step running at the cap finishes; no new step after the cap.
  EvalMaxSAT (cc67aa32d1) runs as one step until the cap.
- No Telegram.
usage: python3 night.py CAP_UTC   (any directory)"""
import os, sys, time, threading, subprocess, re, lzma, json
os.chdir('WORKSPACE')
CAP = time.mktime(time.strptime(sys.argv[1], '%Y-%m-%dT%H:%M:%SZ')) - time.timezone
D = 'scans/2026-12-26-andy-night'; os.makedirs(D + '/rows', exist_ok=True)
DAY = 'scans/2026-12-25-andy-day'
PY = '.venv-research/bin/python'; CHK = 'scans/2026-12-22-andy-check-ilp-rail/code/chk.sh'
CORES = 5
EV = open(D + '/events.txt', 'a'); LK = threading.Lock()
def ev(s):
    with LK: EV.write(time.strftime('[%H:%M:%SZ] ', time.gmtime()) + s + '\n'); EV.flush()
def left(): return CAP - time.time()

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
def to_plain(src, dst): open(dst, 'w').write(' '.join(lits_of(src)) + '\n')
def to_vxz(src, dst):
    with lzma.open(dst, 'wt') as f: f.write('v ' + ' '.join(lits_of(src)) + '\n')
def chk(f, inst, tag):
    v = f + '.chkv'; to_v(f, v)
    o = subprocess.run(['bash', CHK, v, inst, tag], capture_output=True, text=True).stdout.split(); os.remove(v)
    return int(o[o.index('cost') + 1]) if 'VALID' in o and 'True' in o else None
MWBIN = 'runs/2026-12-14-2000-maxsat-mwds4/panel/work-novelty/bin'; TOOL = 'scans/2026-12-23-andy-mwds-plan/code/tool'
def tool_score(f, h32):
    v = f + '.tv'; to_v(f, v)
    o = subprocess.run([TOOL, 'check', f'{MWBIN}/{h32}.bin', v], capture_output=True, text=True); os.remove(v)
    m = re.search(r'cost=(\d+).*violated_hard=(\d+)', o.stdout + o.stderr)
    return int(m.group(1)) if m and m.group(2) == '0' else None

RB = 'runs/2026-12-24-1830-maxsat-prbac4'; RBW = RB + '/panel/work-novelty'
RAILI = 'runs/2026-12-22-2006-maxsat-railway5/claim/data/inst'
def rail_inst(h10): return f'{RAILI}/' + [f for f in os.listdir(RAILI) if f.startswith(h10)][0]
MWI = 'runs/2026-12-14-2000-maxsat-mwds4/claim/data/inst'
def rbac_inst(h32): return f'{RB}/claim/data/inst/{h32}.wcnf.xz'
R0 = DAY + '/rows'
# reviewer rows, in Boss's order; starts are each row's best answer so far
ROWS = [dict(kind='mwds', h='04d42d7d0d997b5350cd991734a9c6c3', start=f'{R0}/04d42d7d0d/e5.sol', ours=32906267, cores=1),
        dict(kind='rbac', h='21c1124f8b7548e27c8e89613cbd25f6', start=f'{R0}/21c1124f8b/e4.sol', ours=160934, cores=2),
        dict(kind='mwds', h='0803cb5e95b150932996026b3d39d6a7', start=f'{R0}/0803cb5e95/e1.sol', ours=200081281, cores=1),
        dict(kind='mwds', h='3d12ebd88525ddae7249edf6cc4cfdb0', start=f'{R0}/3d12ebd885/e1.sol', ours=23937195, cores=1),
        dict(kind='rail', h='6ad341a037', start=f'{R0}/6ad341a037/r4.sol', ours=2014680, cores=1),
        dict(kind='rbac', h='7d70d6baf82af30f64c3b4e46023c644', start=f'{RBW}/beating/2024_300s__NuWLS-c-IBR__7d70d6baf82af30f64c3b4e46023c644.v.xz', ours=121190, cores=2),
        dict(kind='rbac', h='a8eb6020fca93d03b0bf46185f7fd719', start=f'{RBW}/beating/2024_300s__noSAT-MaxSAT-c__a8eb6020fca93d03b0bf46185f7fd719.v.xz', ours=122285, cores=2)]
for r in ROWS:
    r['h10'] = r['h'][:10]
    r['inst'] = {'mwds': lambda: f'{MWI}/{r["h"]}.wcnf.xz', 'rbac': lambda: rbac_inst(r['h']), 'rail': lambda: rail_inst(r['h10'])}[r['kind']]()

# solver queue: rank = priority (lower first). Gaps of the ranked rows place rows that turn final tonight.
PHI = 'runs/2026-12-22-1741-maxsat-phylo/claim/data/inst/cc67aa32d17d554b7f158ef5f49b8ee7.wcnf.xz'
SOL0 = [dict(rank=0, kind='evalmaxsat', h='cc67aa32d17d554b7f158ef5f49b8ee7', inst=PHI, start='runs/2026-12-22-1741-maxsat-phylo/claim/object/cc67aa32d17d554b7f158ef5f49b8ee7.sol.xz', ours=86, target=86, tie=True),
        dict(rank=1, kind='exact', h='f891f51339', inst=rail_inst('f891f51339'), start='scans/2026-12-25-andy-rail-race/f891f51339/best_3628936.sol', ours=3629598, target=3628936),
        dict(rank=2, kind='rbac', h='63331640524b97497b5c0e85cfd457ea', inst=rbac_inst('63331640524b97497b5c0e85cfd457ea'), start=f'{R0}/6333164052/e1_start.sol', ours=349408, target=349408, tie=True),
        dict(rank=3, kind='rail', h='7570163210', inst=rail_inst('7570163210'), start=f'{R0}/7570163210/r6.sol', ours=458709, target=458665),
        dict(rank=4, kind='rail', h='7e0aa11845', inst=rail_inst('7e0aa11845'), start=f'{R0}/7e0aa11845/r4.sol', ours=1050440, target=1050362),
        dict(rank=5, kind='rbac', h='41232e1db6ebae3e7c15d09afc5bffcb', inst=rbac_inst('41232e1db6ebae3e7c15d09afc5bffcb'), start=f'{R0}/41232e1db6/e3.sol', ours=169644, target=169410),
        dict(rank=6, kind='rbac', h='ad24cb38c36e7567b627f4f06fb7b6fd', inst=rbac_inst('ad24cb38c36e7567b627f4f06fb7b6fd'), start=f'{R0}/ad24cb38c3/r4.sol', ours=159034, target=157837),
        dict(rank=7, kind='rbac', h='ec68cca4d4f95527f18cd95ba520460c', inst=rbac_inst('ec68cca4d4f95527f18cd95ba520460c'), start=f'{R0}/ec68cca4d4/r3.sol', ours=96168, target=94551)]
for s in SOL0: s['h10'] = s['h'][:10]
GAP = lambda s: (s['ours'] - s['target']) / s['target']
def rank_new(s):   # place before the first ranked row (3..7) with a larger gap between ours and the number to beat
    g = GAP(s); later = [x['rank'] for x in SOL0 if x['rank'] >= 3 and GAP(x) > g]
    return (min(later) - 0.5) if later else 7.5

CV = threading.Condition(); FREE = [CORES]; WAIT = []   # entries (prio, rank, seq, need); reviewers prio 0, solvers prio 1
SEQ = [0]
def acquire(need, prio, rank=0):
    with CV:
        SEQ[0] += 1; me = (prio, rank, SEQ[0], need); WAIT.append(me)
        while True:
            if left() <= 0: WAIT.remove(me); CV.notify_all(); return False
            WAIT.sort(); first_solver = next((w for w in WAIT if w[0] == 1), None)
            ok = FREE[0] >= need and (prio == 0 or (me == first_solver and not any(w[0] == 0 for w in WAIT)))
            if ok: WAIT.remove(me); FREE[0] -= need; CV.notify_all(); return True
            CV.wait(30)
def release(need):
    with CV: FREE[0] += need; CV.notify_all()

STATE = {}
def run(cmd, timeout):
    try: subprocess.run(['bash', '-c', cmd], capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired: pass
def score(r, f):
    if r['kind'] == 'mwds': return tool_score(f, r['h'])
    return chk(f, r['inst'], r['h10'])

def reviewer(r):
    O = f'{D}/rows/{r["h10"]}'; os.makedirs(O, exist_ok=True)
    st = STATE[r['h10']] = dict(kind=r['kind'], ours=r['ours'], rounds=[], status='waiting')
    if not acquire(r['cores'], 0): st['status'] = 'never started (cap)'; ev(f'{r["kind"]} {r["h10"]}: never started before the cap'); return
    try:
        cur = f'{O}/start.sol'; to_v(r['start'], cur)
        best = score(r, cur); st['start'] = best; st['status'] = 'running'; k = 0
        if best is None: st['status'] = 'start answer not valid'; ev(f'{r["kind"]} {r["h10"]}: start answer not valid; not run'); return
        ev(f'{r["kind"]} {r["h10"]}: reviewer start {best} (ours {r["ours"]})')
        while True:
            if left() <= 0: st['status'] = f'still improving at the cap ({best})'; ev(f'{r["kind"]} {r["h10"]}: cap reached, still improving, last {best}'); break
            k += 1; secs = 1800 if k == 1 else 2700; out = f'{O}/r{k}.sol'; seed = 300 + k
            if r['kind'] == 'rbac': cmd = f'nice -n 10 {PY} -I {RBW}/lns.py {r["inst"]} {cur} {secs} {seed} {out} 4 2 > {O}/r{k}.log 2>&1'
            elif r['kind'] == 'rail': cmd = f'ulimit -v 3000000; nice -n 10 scans/2026-12-24-andy-rail-hot40/code/ils {r["inst"]} {cur} {secs} {seed} {out} > {O}/r{k}.log 2>&1'
            else: cmd = f'nice -n 10 {TOOL} ls {MWBIN}/{r["h"]}.bin {cur} {secs} {seed} {out} > {O}/r{k}.log 2>&1'
            run(cmd, secs + 900)
            c = score(r, out) if os.path.exists(out) else None
            st['rounds'].append((k, secs, best, c))
            if c is None: st['status'] = f'round {k} gave no valid answer; stopped at {best}'; ev(f'{r["kind"]} {r["h10"]}: round {k} gave no valid answer; stopped at {best}'); break
            if c < best:
                ev(f'{r["kind"]} {r["h10"]}: round {k} ({secs // 60} min): {best} -> {c}, still improving'); best = c; cur = out
            else:
                st['status'] = f'levelled off: final number to beat {best}'; st['final'] = best; st['final_file'] = cur
                ev(f'{r["kind"]} {r["h10"]}: round {k} ({secs // 60} min): no improvement ({c}); FINAL number to beat {best} (ours {r["ours"]})')
                s = dict(kind=r['kind'], h=r['h'], h10=r['h10'], inst=r['inst'], start=cur, ours=r['ours'], target=best); s['rank'] = rank_new(s)
                ev(f'solver {r["h10"]}: queued with priority {s["rank"]}'); threading.Thread(target=solver, args=(s,)).start()
                break
    finally: release(r['cores'])

SOLV_CORES = {'rbac': 3, 'rail': 4, 'mwds': 4, 'exact': 4, 'evalmaxsat': 1}
EVM = 'scans/2026-12-03-maxsat-charlie/solvers/EvalMaxSAT/build/main/EvalMaxSAT_bin'
def evalmaxsat(s, O):
    """One step until the cap. Win: cost < target (rechecked). Proven optimum: 's OPTIMUM FOUND' at the target."""
    wc = os.path.join(D, 'tmp', f'{s["h10"]}.wcnf')
    if not os.path.exists(wc): subprocess.run(['bash', '-c', f'xz -dc {s["inst"]} > {wc}'])
    secs = max(1800, int(left()))
    ev(f'solver evalmaxsat {s["h10"]}: start (one step, {secs // 60} min, until the cap), target {s["target"]} (tie: strictly below, or prove optimal)')
    run(f'ulimit -v 9000000; nice -n 5 {EVM} --TCT {secs} {wc} > {O}/s1.log 2>&1', secs + 120)
    txt = open(f'{O}/s1.log').read() if os.path.exists(f'{O}/s1.log') else ''
    os.remove(wc)
    os_ = [int(x) for x in re.findall(r'^o (\d+)', txt, re.M)]; opt = bool(re.search(r'^s OPTIMUM FOUND', txt, re.M))
    vl = [l for l in txt.splitlines() if l.startswith('v ')]
    c = None
    if vl:
        open(f'{O}/s1.sol', 'w').write(vl[-1] + '\n'); c = chk(f'{O}/s1.sol', s['inst'], s['h10'])
    last = os_[-1] if os_ else None
    if c is not None and c < s['target']: st = f'WON at {c} (full-file check VALID), below {s["target"]}'
    elif opt and last == s['target']: st = f'PROVEN OPTIMAL at {last}: the tie cannot be broken'
    elif opt: st = f'optimum {last} reported, check {c}'
    else: st = f'no proof before the cap; last cost {last}, check {c}'
    ev(f'solver {s["h10"]}: {st}'); return st

def solver(s):
    O = f'{D}/rows/{s["h10"]}/solver'; os.makedirs(O, exist_ok=True)
    st = STATE[s['h10'] + ' solver'] = dict(kind=s['kind'], target=s['target'], rank=s['rank'], status='queued')
    need = SOLV_CORES[s['kind']]
    if not acquire(need, 1, s['rank']): st['status'] = 'never started (cap)'; ev(f'solver {s["h10"]}: never started before the cap'); return
    try:
        st['status'] = 'running'
        if s['kind'] == 'evalmaxsat': st['status'] = evalmaxsat(s, O); return
        best_f = f'{O}/best.sol'; to_v(s['start'], best_f); best = s['target']; k = 0; flat = 0
        ev(f'solver {s["kind"]} {s["h10"]}: start, target {s["target"]} (strictly below)')
        while True:
            if left() <= 0: st['status'] = f'cap reached, best {best} vs target {s["target"]}'; ev(f'solver {s["h10"]}: cap reached, best {best} vs target {s["target"]}'); break
            k += 1; secs = 1800 if s['kind'] == 'exact' else 900; out = f'{O}/s{k}.sol'; seedf = f'{O}/seed{k}'
            if s['kind'] == 'exact':
                cmd = f'nice -n 5 {PY} -I {DAY}/code/wcnf_hint.py {s["inst"]} {best_f} {secs} 4 {k} {out}.xz > {O}/s{k}.log 2>&1'; outf = out + '.xz'
            elif s['kind'] == 'rail':
                to_plain(best_f, seedf); T = 'scans/2026-12-22-charlie-728-p1rail/tools'
                cmd = (f'ulimit -v 7000000; nice -n 5 {T}/mwis_wls {s["inst"]} {seedf} {secs} 4 {out}' if k % 2 else f'ulimit -v 8000000; nice -n 5 {PY} -I {T}/mwis_ball_lns.py {s["inst"]} {seedf} {secs} {out}') + f' > {O}/s{k}.log 2>&1'; outf = out
            elif s['kind'] == 'mwds':
                to_plain(best_f, seedf); csr = f'scans/2026-12-25-andy-mwds-race/csr/{s["h10"]}.csr'
                cmd = (f'nice -n 5 scans/2026-12-03-maxsat-charlie/mwds_solver {csr} {secs} 4 {out} 0 7000 {seedf}' if (k % 2 or s['h10'] == '04d42d7d0d')
                       else f'nice -n 5 {PY} -I scans/2026-12-14-charlie-railway-mwds/tools/mwds_lns_v2.py {csr} {seedf} {out} {secs} 0 15 70 1500 7000') + f' > {O}/s{k}.log 2>&1'; outf = out
            else:
                to_vxz(best_f, seedf + '.xz'); m = ['phase1_exactK', 'phase3_swap', 'phase2_le', 'phase3_swap'][k % 4]
                cmd = f'ulimit -v 7000000; nice -n 5 {PY} -I scans/2026-12-24-andy-c417/code/prbac_cpsat_worker.py {s["inst"]} {seedf}.xz {m} 1 {best} {secs} 3 {k} {out} > {O}/s{k}.log 2>&1'; outf = out
            run(cmd, secs + 900)
            for f in (seedf, seedf + '.xz'):
                if os.path.exists(f): os.remove(f)
            c = (tool_score(outf, s['h']) if s['kind'] == 'mwds' else chk(outf, s['inst'], s['h10'])) if os.path.exists(outf) else None
            bound = None
            if s['kind'] == 'exact' and os.path.exists(f'{O}/s{k}.log'):
                mm = re.search(r'bound (\d+)', open(f'{O}/s{k}.log').read()); bound = int(mm.group(1)) if mm else None
            if c is not None and c < best: best = c; to_v(outf, best_f); flat = 0
            else: flat += 1
            ev(f'solver {s["h10"]} step {k} ({secs // 60} min): {c}{"" if bound is None else f", proven bound {bound}"}; best {best} vs target {s["target"]}')
            if best < s['target']:
                cc = chk(best_f, s['inst'], s['h10']) if s['kind'] != 'mwds' else tool_score(best_f, s['h'])
                st['status'] = f'WON: {best} below target {s["target"]} (check {cc})'; st['best'] = best
                ev(f'solver {s["h10"]}: WON at {best}, strictly below the number to beat {s["target"]} (check: {"VALID " + str(cc) if cc else "FAILED"})'); break
            if bound is not None and bound >= s['target']:
                st['status'] = f'LOST: proven bound {bound} >= target {s["target"]}'; ev(f'solver {s["h10"]}: LOST, proven no cost below {bound} >= {s["target"]}'); break
            if flat >= 3: st['status'] = f'LOST: 3 steps without improvement, best {best} vs target {s["target"]}'; ev(f'solver {s["h10"]}: LOST, 3 steps without improvement (best {best}, target {s["target"]})'); break
    finally: release(need)

ev(f'night run start; cap {sys.argv[1]}; {len(ROWS)} reviewer rows, {len(SOL0)} solver rows queued, {CORES} cores')
ts = []
for r in ROWS:
    t = threading.Thread(target=reviewer, args=(r,)); t.start(); ts.append(t); time.sleep(3)
for s in SOL0:
    t = threading.Thread(target=solver, args=(s,)); t.start(); time.sleep(1)
while True:
    time.sleep(60)
    json.dump(STATE, open(D + '/state.json', 'w'), indent=1)
    if all(not t.is_alive() for t in threading.enumerate() if t is not threading.main_thread()): break
json.dump(STATE, open(D + '/state.json', 'w'), indent=1)
ev('night run finished; summary in ' + D + '/state.json')
