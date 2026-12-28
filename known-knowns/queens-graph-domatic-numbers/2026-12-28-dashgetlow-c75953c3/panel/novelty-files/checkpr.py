import gzip,re,json,glob,unicodedata,collections
rows=sum((json.load(gzip.open(p)) for p in sorted(glob.glob('pull*.json.gz'))),[])
print(len(rows), len(set(p['number'] for p in rows)), collections.Counter(p['state'] for p in rows))
for p in sorted(rows,key=lambda p:p['number']):
 x=unicodedata.normalize('NFKC',p['title']+' '+str(p['body'])+' '+p['head']['ref'])
 if re.search(r'queen|domatic|\bidom\b|\bQ_?13\b|fall colo',x,re.I):print(p['number'],p['state'],p['title'][:125])
