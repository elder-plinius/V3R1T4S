"""Refine the split-shell screen and reuse valid label vectors at nearby sizes."""
import tighten
from split import *
if __name__=='__main__':
    t,m,its,file=sys.argv[1:]
    tighten.find=lambda tag,M:search(tag,M,int(os.environ.get('MODE','2')))
    r=tighten.tighten(t,int(m))
    if r:
        print(t,r['exclude']-1,len(r['terms']),flush=True)
        Path(file).write_text(json.dumps({t:r})+'\n')
