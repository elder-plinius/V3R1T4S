# Own re-implementation (numpy) of the msakai BNN as encoded by encoder.py; no chainer.
import numpy as np, math, zipfile, io
def load_model(npz):
    d=np.load(npz); return d
def keys(d): return d.files
def load_test(zpath, idxs):
    z=zipfile.ZipFile(zpath); name=[n for n in z.namelist() if n.endswith('test.amat')][0]
    out={}
    with z.open(name) as f:
        for i,line in enumerate(io.TextIOWrapper(f)):
            if i in idxs:
                v=np.array(line.split(),dtype=np.float64); out[i]=(np.round(v[:-1]*255).astype(np.uint8), int(v[-1]))
            if i>max(idxs): break
    return out
class Net:
    def __init__(s,d,pre=''):
        g=lambda k: d[pre+k]
        s.mu=g('input_bn/avg_mean').astype(np.float32); s.var=g('input_bn/avg_var').astype(np.float32)
        s.gamma=g('input_bn/gamma').astype(np.float32); s.beta=g('input_bn/beta').astype(np.float32)
        s.eps=np.float32(2e-5)
        s.sigma=np.sqrt(s.var+s.eps)
        s.blocks=[]
        for b in range(3+1):
            k='blocks/%d/'%b
            if pre+k+'lin/W' not in d.files: break
            W=np.sign(g(k+'lin/W')).astype(np.int64); bb=g(k+'lin/b').astype(np.float32)
            mu=g(k+'bn/avg_mean').astype(np.float32); sg=np.sqrt(g(k+'bn/avg_var').astype(np.float32)+s.eps)
            ga=g(k+'bn/gamma').astype(np.float32); be=g(k+'bn/beta').astype(np.float32)
            # block: sum_i W[i] x_i (x in {0,1}) >= C (gamma>=0) or <= C (gamma<0), per encoder.encode_block_1
            C=np.zeros(W.shape[0],dtype=np.int64); pos=ga>=0
            for i in range(W.shape[0]):
                cf=(-be[i]*sg[i]/ga[i]+mu[i]-bb[i]+W[i].sum())/2
                C[i]=math.ceil(cf) if pos[i] else math.floor(cf)
            s.blocks.append((W,C,pos))
        W=np.sign(g('output_lin/W')).astype(np.int64); b=g('output_lin/b').astype(np.float64)
        s.Wo=W; s.bo=b
    def pixel_info(s,img):
        # per pixel: original bit, signed delta or None (generate_maxsat_instances.py logic)
        bits=[];deltas=[]
        for j,p in enumerate(img):
            p=int(p); cf=(-s.beta[j]*s.sigma[j]/s.gamma[j]+s.mu[j])/np.float32(1/255.0)
            if s.gamma[j]>=0:
                C=int(math.ceil(cf)); bit = p>=C
                d=(C-p if C<=255 else None) if p<C else ((C-1)-p if C-1>=0 else None)
            else:
                C=int(math.floor(cf)); bit = p<=C
                d=(C-p if C>=0 else None) if p>C else ((C+1)-p if C+1<=255 else None)
            bits.append(bit); deltas.append(d)
        return np.array(bits,dtype=np.int64), deltas
    def hidden(s,X):  # X: (n,784) 0/1
        h=X
        for W,C,pos in s.blocks:
            a=h @ W.T
            h=np.where(pos, a>=C, a<=C).astype(np.int64)
        return h
    def out_ok(s,h,true):
        # adversarial iff exists c!=true with logit_c >= logit_j for all j (encoder constraint with ceil)
        # logit_i = sum_j 2W[i,j]h_j - sum_j W[i,j] + b_i ; constraint int part >= ceil(real diff)
        A=2*(h @ s.Wo.T)              # integer part (n,10)
        K=-s.Wo.sum(1)+s.bo         # real constant (10,)
        n=A.shape[0]; ok=np.zeros(n,bool); best=np.full(n,-10**9)
        for c in range(10):
            if c==true: continue
            good=np.ones(n,bool); worst=np.full(n,10**9)
            for j in range(10):
                if j==c: continue
                rhs=math.ceil(K[j]-K[c]); diff=A[:,c]-A[:,j]-rhs  # need >=0
                good&=diff>=0; worst=np.minimum(worst,diff)
            ok|=good; best=np.maximum(best,worst)
        return ok,best   # best: max over c of min slack; >=0 means adversarial
