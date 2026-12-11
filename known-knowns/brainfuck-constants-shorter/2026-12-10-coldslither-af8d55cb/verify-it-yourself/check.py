#!/usr/bin/env python3
"""Standalone checker for the certificate, written from the Brainfuck definition.

Semantics: 8-bit wrapping cells, tape unbounded to the right, pointer starts at the
origin, moving left of the origin is illegal, a program halts when the instruction
pointer passes the last instruction. The value produced is the cell under the pointer.
Only + - < > [ ] are recognised.
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def run(prog, limit=2_000_000):
    cells = [0] * 4096
    p = 0
    pc = 0
    steps = 0
    n = len(prog)
    while pc < n:
        c = prog[pc]
        if c == '+':
            cells[p] = (cells[p] + 1) & 255
        elif c == '-':
            cells[p] = (cells[p] - 1) & 255
        elif c == '>':
            p += 1
            if p >= len(cells):
                cells.extend([0] * len(cells))
        elif c == '<':
            if p == 0:
                return ('ILLEGAL', None, steps)
            p -= 1
        elif c == '[':
            if cells[p] == 0:
                depth = 1
                pc += 1
                while depth:
                    if prog[pc] == '[':
                        depth += 1
                    elif prog[pc] == ']':
                        depth -= 1
                    pc += 1
                continue
        elif c == ']':
            if cells[p] != 0:
                depth = 1
                pc -= 1
                while depth:
                    if prog[pc] == ']':
                        depth += 1
                    elif prog[pc] == '[':
                        depth -= 1
                    pc -= 1
                pc += 1
                continue
        else:
            return ('INVALID', None, steps)
        pc += 1
        steps += 1
        if steps > limit:
            return ('CAP', None, steps)
    return ('HALT', cells[p], steps)


def main():
    cert = json.load(open(os.path.join(ROOT, 'object', 'certificate.json')))
    bad = []

    # 1. The record's cell values, extracted from the page snapshot.
    with open(os.path.join(ROOT, 'the-record-we-beat', 'cells.tsv')) as f:
        header = f.readline().rstrip('\n').split('\t')
        rec = {int(r[0]): int(r[1]) for r in (line.rstrip('\n').split('\t') for line in f)}

    # 2. Every claimed cell: witness length equals the bar, and it halts with the value.
    checked = 0
    for cell in cert['cells']:
        n, bar, prog = cell['n'], cell['bar'], cell['program']
        if rec.get(n) != bar:
            bad.append('n=%d bar %d does not match record %r' % (n, bar, rec.get(n)))
        if len(prog) != bar:
            bad.append('n=%d witness length %d != bar %d' % (n, len(prog), bar))
        status, value, _ = run(prog)
        if status != 'HALT' or value != n:
            bad.append('n=%d witness gave %s %r' % (n, status, value))
        checked += 1

    # 3. The cap hitters: ten of them, every one recorded as non-halting.
    caps = cert['cap_hitters']
    if len(caps) != 10:
        bad.append('cap_hitters has %d entries, expected 10' % len(caps))
    for c in caps:
        if c['verdict'] != 'LOOP':
            bad.append('cap hitter %r recorded %s, not LOOP' % (c['program'], c['verdict']))

    # 4. Counts must partition the length <= 10 space.
    k = cert['counts']
    total = (k['L10_halts'] + k['L10_cap'] + k['L10_loop_state'] + k['L10_loop_front']
             + k['L10_left_illegal'] + k['L10_left_unavail'])
    if total != k['L10_programs']:
        bad.append('buckets sum to %d, not %d' % (total, k['L10_programs']))

    print('cells checked: %d' % checked)
    print('bars match record: %s' % all(rec.get(c['n']) == c['bar'] for c in cert['cells']))
    print('cap hitters recorded LOOP: %d/%d' % (sum(1 for c in caps if c['verdict'] == 'LOOP'), len(caps)))
    print('bucket partition: %d == %d' % (total, k['L10_programs']))
    for b in bad:
        print('FAIL', b)
    print('CHECK', 'PASS' if not bad else 'FAIL')
    return 0 if not bad else 1


if __name__ == '__main__':
    sys.exit(main())
