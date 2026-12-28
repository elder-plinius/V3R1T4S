from pathlib import Path
from hashlib import sha256
import gzip,json
rows=Path('reads.log').read_text().splitlines()
assert len(rows)%4==0
seen=set()
for i in range(0,len(rows),4):
    stamp,path,op=rows[i].split()
    code,url,n,_=rows[i+1].split()
    end,q,cl=rows[i+2].split()
    digest,r=rows[i+3].split()
    assert path==q==r and op=='start' and cl=='end' and stamp<=end and code=='200'
    assert url not in seen
    seen.add(url)
    data=Path(path).read_bytes() if Path(path).exists() else gzip.open(path+'.gz').read()
    assert len(data)==int(n) and sha256(data).hexdigest()==digest
    if path.endswith('Tree.json') or path=='tree.json':
        tree=json.loads(data)
        assert not tree['truncated']
        print(path,tree['sha'],len(tree['tree']))
    if path.endswith('Releases.json') or path=='release.json':
        assert json.loads(data)==[]
print(len(seen),'unique HTTP 200 receipts verified')
