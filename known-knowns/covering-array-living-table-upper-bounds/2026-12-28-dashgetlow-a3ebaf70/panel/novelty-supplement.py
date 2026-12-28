from pathlib import Path
import csv,hashlib
here=Path(__file__).parent
root=here.parent
for item in (root/'supplement.sha256').read_text().splitlines():
    sha,path=item.split()
    assert hashlib.sha256((root/path).read_bytes()).hexdigest()==sha
    print(path,'verified')
rows=[]
for line in (root/'supplement'/'colbourn.txt').read_text().splitlines():
    k,n,t=line.split()
    assert t in ('C','e')
    rows.append((int(k),int(n),t))
assert all(k<j and n<=m for (k,n,t),(j,m,u) in zip(rows,rows[1:]))
orig=[(k,n) for k,n,t in rows if t=='C']
for filename in [root/'claim'/'ca_table.csv',here/'novelty-live.csv']:
    with filename.open() as f:
        live=sorted((int(x['k']),int(x['N'])) for x in csv.DictReader(f) if x['snapshot_id']=='colbourn-2024-11-ug' and x['t']=='3' and x['v']=='9')
    print(filename.name,'imported rows',len(live),'matching Colbourn transcription',orig==live)
    assert orig==live
for desc,s in [('all',[(k,n) for k,n,t in rows]),('C',orig),('e',[(k,n) for k,n,t in rows if t=='e'])]:
    candidates=[(k,n) for k,n in s if k>=102]
    minimum=min(n for k,n in candidates)
    print(desc,len(s),'at least 102',len(candidates),'min',minimum,'where',[k for k,n in candidates if n==minimum])
    assert minimum==2169
assert all(min(n for j,n in orig if j>=k)==n0 for k,n0,t in rows)
assert all(min(n for j,n in orig if j>=k)==min(n for j,n,t in rows if j>=k) for k in range(4,10001))
print('all step values agree at widths 4 through 10000')
