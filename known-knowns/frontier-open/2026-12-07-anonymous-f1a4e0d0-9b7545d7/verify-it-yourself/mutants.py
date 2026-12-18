"""PREREG positive-control mutant test.

Builds the five single-line wrong-row mutants of the LP cell bounds named in PREREG.md on temporary
copies of verify-it-yourself/bound.py, runs verify-it-yourself/controls.py against each, and requires
every mutant to make controls.py print FAIL and exit non-zero. The unmutated bound.py must give
CONTROLS: PASS.

usage (from the package folder): python3 verify-it-yourself/mutants.py
"""
import os, sys, shutil, subprocess, tempfile

here = os.path.dirname(os.path.abspath(__file__))
pkg = os.path.dirname(here)
obj_dir = os.path.join(pkg, 'object') if os.path.isdir(os.path.join(pkg, 'object')) else pkg
ctrl_json = os.path.join(obj_dir, 'control_object_9_100.json')
chains_json = os.path.join(obj_dir, 'chains.json')
src = open(os.path.join(here, 'bound.py')).read()

MUTANTS = {
    'M1 C gamma coeff x0.97': (
        "g(j + 1): P1 * MA * C['c'][j] * C['inv_E'][j] * S.DA[j],",
        "g(j + 1): P1 * MA * C['c'][j] * C['inv_E'][j] * S.DA[j] * arb('0.97'),"),
    'M2 C uses g_j instead of g_{j+1}': (
        "g(j + 1): P1 * MA * C['c'][j] * C['inv_E'][j] * S.DA[j],",
        "g(j): P1 * MA * C['c'][j] * C['inv_E'][j] * S.DA[j],"),
    'M3 C drops (z-1)m term': (
        "j + 1: z / S.sA[j + 1] + (z - 1) * S.DA[j],",
        "j + 1: z / S.sA[j + 1],"),
    'M4 B constant without K_Z': (
        "Fr.append((j, 'B', d, D * S.L[j] * C['KZ'][j] * MA / 20))",
        "Fr.append((j, 'B', d, D * S.L[j] * MA / 20))"),
    'M5 B uses g_{j+1} instead of g_j': (
        "d[g(j)] = -D * MA * C['th'][j] * S.DA[j]",
        "d[g(j + 1)] = d.get(g(j + 1), arb(0)) - D * MA * C['th'][j] * S.DA[j]"),
}


def run(checker_dir):
    p = subprocess.run([sys.executable, os.path.join(checker_dir, 'controls.py'),
                        ctrl_json, chains_json, '1', '5'],
                       capture_output=True, text=True)
    lines = [l for l in p.stdout.splitlines() if l.strip()]
    viol = [l.split('VIOLATED')[0].strip() for l in lines if l.rstrip().endswith('VIOLATED')]
    return p.returncode, (lines[-1] if lines else ''), viol


ok = True
rc, last, nfail = run(here)
print('unmutated: exit %d, last line %r' % (rc, last))
ok &= rc == 0 and last == 'CONTROLS: PASS' and not nfail
for name, (a, b) in MUTANTS.items():
    if src.count(a) != 1:
        print('%s: pattern not found exactly once -> FAIL' % name)
        ok = False
        continue
    with tempfile.TemporaryDirectory() as td:
        for f in os.listdir(here):
            if f.endswith('.py'):
                shutil.copy(os.path.join(here, f), td)
        open(os.path.join(td, 'bound.py'), 'w').write(src.replace(a, b))
        rc, last, nfail = run(td)
    caught = rc != 0 and last == 'CONTROLS: FAIL' and len(nfail) > 0
    print('%-36s exit %d, %d VIOLATED rows, last %r -> %s' % (name, rc, len(nfail), last, 'CAUGHT' if caught else 'MISSED'))
    for v in nfail:
        print('      violated:', ' '.join(v.split()))
    ok &= caught
print('MUTANTS: PASS' if ok else 'MUTANTS: FAIL')
sys.exit(0 if ok else 1)
