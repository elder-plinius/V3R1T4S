import sys
# usage shorten_code.py input nold output coord bitval ; removes coord, keeps words with given bit there
inp,nold,out,coord,val=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]),int(sys.argv[5])
res=[]
for line in open(inp):
 s=line.strip()
 if not s or s[0]=='#':continue
 if len(s)!=nold:continue
 if int(s[coord])==val:res.append(s[:coord]+s[coord+1:])
print(out,len(res),'distinct',len(set(res)))
with open(out,'w') as f:
 for s in sorted(set(res)):f.write(s+'\n')
