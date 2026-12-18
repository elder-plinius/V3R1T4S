"""Convert extra semidefinite blocks to integer rows, pass remaining dual to round three."""
from holes import *

class Certify(Holes):
    def emit(self,z,slices):
        m=self.m
        cut=next(i for i,(_,_,_,mode,_,_) in enumerate(slices) if mode[1]<0)
        before=1+len(self.rows)
        end=before+self.size+sum(len(ii) for t,ii,jj,mode,G,B in slices[:cut])
        pos=end
        vals=[]
        for t,ii,jj,mode,G,B in slices[cut:]:
            Z=np.zeros((len(G),len(G)))
            Z[ii,jj]=z[pos:pos+len(ii)]*np.where(ii==jj,1.0,1/np.sqrt(2))
            pos+=len(ii)
            weights,F=np.linalg.eigh(Z,UPLO='U')
            mat=B.tocoo()
            for val,u in zip(weights,F.T):
                if val<=0:continue
                vec=t*u
                scale=1.e15/max(abs(vec))
                V=[round(float(x*scale)) for x in vec]
                tag=['W',-mode[1],V]
                row=defaultdict(int)
                for i,j,h in zip(mat.row,mat.col,mat.data):
                    a,b=divmod(int(i),len(G))
                    row[int(j)]+=int(h)*V[a]*V[b]
                m.extra.append((tag,row))
                self.tags.append(tag)
                self.rows.append({})
                self.weights.append(scale**2)
                vals.append(val)
        assert pos==len(z)
        return Direct.emit(self,np.r_[z[:before],vals,z[before:end]],slices[:cut])
