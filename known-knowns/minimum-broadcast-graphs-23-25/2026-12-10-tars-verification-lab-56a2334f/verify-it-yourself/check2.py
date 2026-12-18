# Second, independently written checker (bitmask style). usage: check2.py cert.json
import json,sys
c=json.load(open(sys.argv[1])); n=c['n']; R=c['rounds']
adj=[0]*n; m=0
for u,v in c['edges']:
    assert u!=v and 0<=u<n and 0<=v<n
    assert not adj[u]>>v&1, 'parallel edge'
    adj[u]|=1<<v; adj[v]|=1<<u; m+=1
for s in range(n):
    rounds=c['schedules'][str(s)]; assert len(rounds)==R
    informed=1<<s
    for calls in rounds:
        used=0; add=0
        for u,v in calls:
            assert adj[u]>>v&1, 'not an edge'
            assert not (used>>u&1 or used>>v&1), 'vertex in two calls'
            assert informed>>u&1 and not informed>>v&1, 'caller uninformed or callee informed'
            used|=1<<u|1<<v; add|=1<<v
        informed|=add
    assert informed==(1<<n)-1, f'source {s} incomplete'
print(f'PASS2 n={n} edges={m} rounds={R} sources={n}')
