from pathlib import Path
import csv, json, hashlib
d=Path('claim')
for name in ['array.txt','CA_2169_3_140_9.txt','ca_table.csv','bergeron.csv','numaro.json','derived-3-9.csv']:
    b=(d/name).read_bytes()
    print(name,len(b),hashlib.sha256(b).hexdigest())
def load(name):
    with (d/name).open(newline='') as f:
        return list(csv.DictReader(f))
def dim(x):
    return tuple(int(x[a]) for a in ('t','v','k'))
def match(x):
    t,v,k=dim(x)
    return (t,v)==(3,9) and k>=102
table=load('ca_table.csv')
print('table rows',len(table),'tiers',sorted(set(x['tier'] for x in table)))
same=[x for x in table if match(x)]
for tier in sorted(set(x['tier'] for x in table)):
    z=[x for x in same if x['tier']==tier]
    print(tier,len(z),sorted((int(x['N']),int(x['k'])) for x in z)[:3])
ranked=[x for x in same if x['tier'] in ('CITED','VERIFIED')]
for label,entries in [('stair',ranked),('snapshot',[x for x in ranked if x['snapshot_id']=='colbourn-2024-11-ug'])]:
    smallest=min(int(x['N']) for x in entries)
    print(label,len(entries),smallest,[(x['k'],x['tier'],x['array_sha256']) for x in entries if int(x['N'])==smallest])
print('adjacent <=101',sorted([(int(x['k']),int(x['N']),x['tier']) for x in table if dim(x)[:2]==(3,9) and int(x['k'])<102],reverse=True)[:6])
print('p1',[(x['k'],x['tier']) for x in table if dim(x)[:2]==(3,9) and int(x['N'])==2168])
for name in ('bergeron.csv','numaro.json','derived-3-9.csv'):
    items=load(name) if name.endswith('csv') else json.loads((d/name).read_text())
    print(name,len(items),'widest',max([int(x['k']) for x in items if dim(x)[:2]==(3,9)],default=None),'min qualifying',min([int(x.get('N',x.get('N_new'))) for x in items if match(x)],default=None))
# Stronger arrays can be restricted to a least frequent pattern of t-3 fixed columns.
# Keep enough free columns and coarsen alphabets by surjection.
extra=[]
for x in table:
    t,v,k=dim(x)
    if t>=3 and v>=9 and k-(t-3)>=102 and (t,v)!=(3,9):
        extra.append((int(x['N'])//(v**(t-3)),t,v,k,x['tier']))
print('cross parameters',len(extra),sorted(extra)[:5])
