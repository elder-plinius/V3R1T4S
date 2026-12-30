"""Overnight run 2026-12-27 (Boss: "keep running the reviewers on the 3 dominating sets in 45 minute rounds. In parallel, as much as
you can - keep running solvers, with ad24cb38c3 being the first one"; "keep pounding it until you win or until you lose (or until you
prove optimal)"; "Nothing gets closed ... nothing leaves D1"; "You have until 8:00, hardcap"). HARD CAP 08:00 Israel = 06:00Z:
every process is stopped at the cap, mid-round or not. 6 cores: 3 reviewers x 1, ad24 solver 3 (Charlie's RBAC worker), railway
solvers 1 each as cores free up (order f891f51339, 6ad341a037, 7e0aa11845), each switching to the method NOT tried yesterday first.
No board changes, no Telegram. usage: python3 ovn.py"""
import os, time, threading, subprocess, re, lzma, json, signal, calendar
os.chdir('WORKSPACE')
D = 'scans/2026-12-27-andy-overnight'; os.makedirs(D + '/rows', exist_ok=True)
PY = '.venv-research/bin/python'; CHK = 'scans/2026-12-22-andy-check-ilp-rail/code/chk.sh'
CAP = calendar.timegm(time.strptime('2026-12-27 06:00:00', '%Y-%m-%d %H:%M:%S'))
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

RB = 'runs/2026-12-24-1830-maxsat-prbac4'
RAILI = 'runs/2026-12-22-2006-maxsat-railway5/claim/data/inst'
def rail_inst(h10): return f'{RAILI}/' + [f for f in os.listdir(RAILI) if f.startswith(h10)][0]
NR = 'scans/2026-12-26-andy-night/rows'
def run(cmd, timeout):
    """runs cmd in its own process group; kills the whole group at the timeout or the cap"""
    t = max(1, min(timeout, left()))
    p = subprocess.Popen(['bash', '-c', cmd], start_new_session=True)
    try: p.wait(timeout=t)
    except subprocess.TimeoutExpired:
        try: os.killpg(p.pid, signal.SIGTERM); time.sleep(5); os.killpg(p.pid, signal.SIGKILL)
        except ProcessLookupError: pass
        p.wait()
# ---- core pool
FREE = [6]; CV = threading.Condition()
def take(n):
    with CV:
        while FREE[0] < n and left() > 600: CV.wait(30)
        if FREE[0] < n: return False
        FREE[0] -= n; return True
def give(n):
    with CV: FREE[0] += n; CV.notify_all()
STATE = {}
def save():
    with LK: json.dump(STATE, open(D + '/state.json', 'w'), indent=1)
# ---- reviewers
REV = [('04d42d7d0d997b5350cd991734a9c6c3', 32906267), ('0803cb5e95b150932996026b3d39d6a7', 200081281), ('3d12ebd88525ddae7249edf6cc4cfdb0', 23937195)]
def reviewer(h, ours):
    h10 = h[:10]; O = f'{D}/rows/{h10}'; os.makedirs(O, exist_ok=True)
    cur = f'{O}/best.sol'; to_v(f'{NR}/{h10}/x5.sol', cur); b = tool_score(cur, h)
    st = STATE[h10] = dict(kind='reviewer', start=b, best=b, rounds=0, status='running'); save()
    ev(f'reviewer mwds {h10}: start from {b} (ours {ours})'); k = 0
    while True:
        secs = int(min(2700, left() - 120))
        if secs < 300: st['status'] = f'stopped by the cap; still improving, best {b}'; break
        k += 1; out = f'{O}/r{k}.sol'
        ev(f'reviewer mwds {h10}: round {k} ({secs // 60} min) from {b}')
        run(f'nice -n 10 {TOOL} ls {MWBIN}/{h}.bin {cur} {secs} {300 + k} {out} > {O}/r{k}.log 2>&1', secs + 300)
        c = tool_score(out, h) if os.path.exists(out) else None
        st['rounds'] = k
        if c is not None and c < b:
            ev(f'reviewer mwds {h10}: round {k}: {b} -> {c}, still improving (ours {ours})'); b = c; to_v(out, cur); st['best'] = b; save()
        else:
            if secs < 2700: st['status'] = f'short last round ({secs // 60} min, cut by the cap) brought no gain; best {b}'; ev(f'reviewer mwds {h10}: {st["status"]}'); break
            st['status'] = f'FINAL number to beat {b}'; ev(f'reviewer mwds {h10}: round {k}: no improvement ({c}); FINAL number to beat {b} (ours {ours})'); break
    save(); give(1)
# ---- solvers
def rbac_ad24():
    h = 'ad24cb38c36e7567b627f4f06fb7b6fd'; inst = f'{RB}/claim/data/inst/{h}.wcnf.xz'; target = 157828
    O = f'{D}/rows/ad24cb38c3'; os.makedirs(O, exist_ok=True); best_f = f'{O}/best.sol'
    to_v(f'{NR}/ad24cb38c3/solver2/best.sol', best_f); best = chk(best_f, inst, 'wad24')
    st = STATE['ad24cb38c3'] = dict(kind='solver rbac', target=target, start=best, best=best, steps=0, status='running'); save()
    ev(f'solver rbac ad24cb38c3: start from {best}, target strictly below {target}; 15-min steps cycling the worker modes until a win or the cap')
    k = 0; fast = 0
    while True:
        secs = int(min(900, left() - 120))
        if secs < 180: st['status'] = f'stopped by the cap, best {best} vs target {target}: not won'; break
        k += 1; m = ['phase1_exactK', 'phase3_swap', 'phase2_le', 'phase3_swap'][k % 4]
        seed = f'{O}/seed{k}.xz'; to_vxz(best_f, seed); out = f'{O}/s{k}.sol'; t1 = time.time()
        run(f'ulimit -v 7000000; nice -n 5 {PY} -I scans/2026-12-24-andy-c417/code/prbac_cpsat_worker.py {inst} {seed} {m} 1 {best} {secs} 3 {400 + k} {out} > {O}/s{k}.log 2>&1', secs + 600)
        fast = fast + 1 if (time.time() - t1 < 60 and not os.path.exists(out)) else 0
        if os.path.exists(seed): os.remove(seed)
        c = chk(out, inst, 'wad24') if os.path.exists(out) else None
        if c is not None and c < best: best = c; to_v(out, best_f)
        st['steps'] = k; st['best'] = best; save()
        ev(f'solver rbac ad24cb38c3 step {k} ({m}, {secs // 60} min): {c}; best {best} vs target {target}')
        if fast >= 2: st['status'] = 'worker failed at once twice; stopped'; ev('solver rbac ad24cb38c3: ' + st['status']); break
        if best < target:
            cc = chk(best_f, inst, 'wad24'); st['status'] = f'WON at {best} (check {cc}); stays in D1'
            ev(f'solver rbac ad24cb38c3: WON at {best}, strictly below the number to beat {target} (full-file check: {"VALID " + str(cc) if cc else "FAILED"}); row stays in D1'); break
    save(); give(3)
RAIL = [dict(h10='f891f51339', target=3628936, first='wls'), dict(h10='6ad341a037', target=2014534, first='cpsat'), dict(h10='7e0aa11845', target=1050362, first='cpsat')]
def rail(s):
    h10 = s['h10']; inst = rail_inst(h10); O = f'{D}/rows/{h10}'; os.makedirs(O, exist_ok=True); best_f = f'{O}/best.sol'
    to_v(f'{NR}/{h10}/solver/best.sol', best_f); best = chk(best_f, inst, h10); tgt = s['target']
    st = STATE[h10] = dict(kind='solver railway', target=tgt, start=best, best=best, steps=0, status='running'); save()
    meth = [s['first'], 'wls' if s['first'] == 'cpsat' else 'cpsat']
    ev(f'solver railway {h10}: start from {best}, target strictly below {tgt}; alternating {meth[0]} / {meth[1]} (method not tried yesterday first), 30-min steps, 1 core')
    k = 0; bad = {'cpsat': 0, 'wls': 0}
    while True:
        secs = int(min(1800, left() - 120))
        if secs < 300: st['status'] = f'stopped by the cap, best {best} vs target {tgt}: not won'; break
        k += 1; m = meth[(k - 1) % 2]
        if bad[m] >= 2: m = meth[k % 2]
        if bad[m] >= 2: st['status'] = 'both methods failed twice; stopped'; ev(f'solver railway {h10}: ' + st['status']); break
        out = f'{O}/s{k}.sol'; t1 = time.time()
        if m == 'cpsat':
            outf = out + '.xz'; run(f'ulimit -v 5000000; nice -n 5 {PY} -I scans/2026-12-25-andy-day/code/wcnf_hint.py {inst} {best_f} {secs} 1 {500 + k} {outf} > {O}/s{k}.log 2>&1', secs + 600)
        else:
            outf = out; seedf = f'{O}/seed{k}'; to_plain(best_f, seedf)
            run(f'ulimit -v 5000000; nice -n 5 scans/2026-12-22-charlie-728-p1rail/tools/mwis_wls {inst} {seedf} {secs} 1 {out} > {O}/s{k}.log 2>&1', secs + 600)
            if os.path.exists(seedf): os.remove(seedf)
        c = chk(outf, inst, h10) if os.path.exists(outf) else None
        if c is None and time.time() - t1 < secs / 2: bad[m] += 1
        bound = None
        if m == 'cpsat' and os.path.exists(f'{O}/s{k}.log'):
            mm = re.findall(r'bound (\d+)', open(f'{O}/s{k}.log').read()); bound = int(mm[-1]) if mm else None
        if c is not None and c < best: best = c; to_v(outf, best_f)
        st['steps'] = k; st['best'] = best; save()
        ev(f'solver railway {h10} step {k} ({m}, {secs // 60} min): {c}{"" if bound is None else f", proven bound {bound}"}; best {best} vs target {tgt}')
        if best < tgt:
            cc = chk(best_f, inst, h10); st['status'] = f'WON at {best} (check {cc}); stays in D1'
            ev(f'solver railway {h10}: WON at {best}, strictly below the number to beat {tgt} (full-file check: {"VALID " + str(cc) if cc else "FAILED"}); row stays in D1'); break
        if bound is not None and bound >= tgt:
            st['status'] = f'LOST: proven bound {bound} >= target {tgt}'; ev(f'solver railway {h10}: LOST, proven no cost below {bound}'); break
    save(); give(1)
def solvers():
    if take(3): rbac_ad24_t = threading.Thread(target=rbac_ad24); rbac_ad24_t.start(); TS.append(rbac_ad24_t)
    for s in RAIL:
        if not take(1): ev(f'solver railway {s["h10"]}: no free core before the cap; never started'); STATE[s['h10']] = dict(status='never started'); save(); continue
        t = threading.Thread(target=rail, args=(s,)); t.start(); TS.append(t)
TS = []
ev('overnight run start: hard cap 06:00Z (08:00 Israel)')
for h, o in REV:
    take(1); t = threading.Thread(target=reviewer, args=(h, o)); t.start(); TS.append(t); time.sleep(2)
sv = threading.Thread(target=solvers); sv.start(); sv.join()
for t in TS: t.join()
save(); ev('overnight run finished; summary in ' + D + '/state.json')
