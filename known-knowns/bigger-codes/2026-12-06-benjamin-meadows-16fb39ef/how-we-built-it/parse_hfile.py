import sys,os,re

def parse(path,n):
 vals=[]
 for line in open(path):
  line=line.strip()
  if not line or line.startswith('$') or line.startswith('#'):continue
  # line-oriented files have one hex mask per line; concatenated files are not handled here
  vals.append(int(line,16))
 return vals

def bits(x,n):return ''.join('1' if x>>i&1 else '0' for i in range(n))
if __name__=='__main__':
 path,n,w,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
 vals=parse(path,n)
 assert all(x.bit_count()==w for x in vals),(path,set(x.bit_count() for x in vals))
 assert len(vals)==len(set(vals))
 with open(out,'w') as f:
  f.write(f'# decoded hex code from {os.path.basename(path)}\n')
  for x in vals:f.write(bits(x,n)+'\n')
 print(out,len(vals))
