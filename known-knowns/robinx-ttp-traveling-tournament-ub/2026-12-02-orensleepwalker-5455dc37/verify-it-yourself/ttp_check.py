"""Independent TTP checker (Andy, 2026-11-28), written from the bank's criterion and the RobinX instance format; Python standard library only.
Classic TTP (2RR, compact, no mirroring | CA3, SE1 | TR): n teams, 2(n-1) slots; every team plays once per slot; every ordered pair (home, away)
meets exactly once; CA3 (from the file; classic: at most 3 home, resp. away, games in any 4 consecutive slots); SE1 (from the file; classic:
min 1 slot strictly between the two games of a pair, i.e. no immediate rematch); travel: each team starts at home, travels venue to venue,
ends at home; distances taken from the file per ordered pair (team1 -> team2).
Usage: python3 ttp_check.py <instance.xml> <solution.xml>   -> 'valid <travel>' or 'INVALID <reasons>'.
Module: load(instance) -> I; check(I, games) -> (violations list, travel); games = [(home, away, slot)]."""
import sys, xml.etree.ElementTree as ET
def load(path):
    r = ET.parse(path).getroot(); D = {}
    for d in r.iter('distance'): D[(int(d.attrib['team1']), int(d.attrib['team2']))] = int(d.attrib['dist'])
    teams = sorted(int(t.attrib['id']) for t in r.find('Resources/Teams'))
    slots = sorted(int(s.attrib['id']) for s in r.find('Resources/Slots'))
    nrr = int(r.find('Structure/Format/numberRoundRobin').text); comp = r.find('Structure/Format/compactness').text
    mirr = r.find('Structure/Format/gameMode'); ca3 = [c.attrib for c in r.iter('CA3')]; se1 = [c.attrib for c in r.iter('SE1')]
    return dict(D=D, teams=teams, slots=slots, nrr=nrr, comp=comp, mode=None if mirr is None else mirr.text, ca3=ca3, se1=se1)
def games_of(path): return [(int(m.attrib['home']), int(m.attrib['away']), int(m.attrib['slot'])) for m in ET.parse(path).getroot().iter('ScheduledMatch')]
def check(I, G):
    T, S, D = I['teams'], I['slots'], I['D']; n = len(T); bad = []
    if I['nrr'] != 2 or I['comp'] != 'C' or len(S) != 2 * (n - 1): bad.append('not a classic compact 2RR instance')
    venue = {t: [None] * len(S) for t in T}; ha = {t: [None] * len(S) for t in T}; seen = {}
    for h, a, s in G:
        if h not in venue or a not in venue or s not in S or h == a: bad.append('bad game %s' % ((h, a, s),)); continue
        if (h, a) in seen: bad.append('pair %s played twice' % ((h, a),))
        seen[(h, a)] = s
        for t, v, x in ((h, h, 'H'), (a, h, 'A')):
            if venue[t][s] is not None: bad.append('team %d plays twice in slot %d' % (t, s))
            venue[t][s] = v; ha[t][s] = x
    for h in T:
        for a in T:
            if h != a and (h, a) not in seen: bad.append('pair %s missing' % ((h, a),))
    for t in T:
        if None in venue[t]: bad.append('team %d idle' % t)
    for c in I['ca3']:   # classic: teamGroups all teams, mode2 GAMES; count H (or A) games of each team in every window of intp slots
        k, mx, mn, md = int(c['intp']), int(c['max']), int(c['min']), c['mode1']
        assert c['mode2'] == 'GAMES' and c['type'] == 'HARD'
        for t in T:
            for s0 in range(len(S) - k + 1):
                m = sum(1 for s in range(s0, s0 + k) if ha[t][s] == md)
                if m > mx or m < mn: bad.append('CA3 %s team %d slots %d-%d: %d' % (md, t, s0, s0 + k - 1, m))
    for c in I['se1']:
        mn = int(c['min']); assert c['type'] == 'HARD'
        for (h, a), s in seen.items():
            if h < a and (a, h) in seen and abs(s - seen[(a, h)]) - 1 < mn: bad.append('SE1 pair %d-%d slots %d,%d' % (h, a, s, seen[(a, h)]))
    tr = 0
    for t in T:
        seq = [t] + [v for v in venue[t] if v is not None] + [t]
        tr += sum(D[(seq[i], seq[i + 1])] for i in range(len(seq) - 1))
    return bad, tr
if __name__ == '__main__':
    I = load(sys.argv[1]); bad, tr = check(I, games_of(sys.argv[2]))
    print(('valid %d' % tr) if not bad else ('INVALID %d %s' % (tr, '; '.join(bad[:5]))))
