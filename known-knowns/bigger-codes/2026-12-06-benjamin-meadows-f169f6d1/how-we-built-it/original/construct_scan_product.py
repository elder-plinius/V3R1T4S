import sys,os
sys.path.insert(0,'/work/research/bt011/repo')
# import scan helper definitions without running comparison
exec(open('/work/tools/scan_alllib_products.py').read().split('# compare all d4 targets')[0])

def construct(n,w,out):
 val,det=scan_target(n,w)
 if val<0:raise ValueError('no scan product')
 n1,n2,eps,details=det
 words=[];reports=[]
 for row in details:
  w1,w2,val0,(v1,v2,k1,k2,s1,s2)=row
  c1=classes_for(n1,w1,v1);c2=classes_for(n2,w2,v2);cnt=0
  for k in range(min(len(c1),len(c2))):
   for u in c1[k]:
    for z in c2[k]:
     words.append(u|(z<<n1));cnt+=1
  reports.append((w1,w2,v1,v2,cnt))
 assert len(words)==len(set(words)),'duplicate'
 with open(out,'w') as f:
  f.write(f'# scan_alllib product n={n} w={w} split={n1}+{n2} eps={eps} size={len(words)}\n')
  for r in reports:f.write('# term %s\n'%(r,))
  for x in words:f.write(''.join('1' if x>>i&1 else '0' for i in range(n))+'\n')
 print(out,len(words),reports,flush=True)
 return len(words)
if __name__=='__main__':construct(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3])
