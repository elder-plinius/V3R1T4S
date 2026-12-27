"""Front position at the sea, the same automatic rule for every image (PREREG.v11.md, rule 3). Lines run along the measured flow direction of summer 2026; front = last ice before 400 m of which 80 % is open water.
usage: seafrontline.py <seafront name> <pairs stem> <km from> <km to>"""
import sys; from pairs7 import *; from scipy.ndimage import map_coordinates; from PIL import Image,ImageDraw
nm,ps=sys.argv[1:3]; k0,k1=map(float,sys.argv[3:5]); o=np.load(f'{R}work/pairs/{ps}.npz',allow_pickle=True); Z=np.load(f'{R}work/seafront_{nm}.npz'); b=Z['bb']; res=float(Z['res']); e=int(Z['epsg']); T=Transformer.from_crs(int(o['epsg']),e,always_xy=True); d=o['dist']/1000; q=(d>=k0)&(d<=k1); s=(o['t']>float((np.datetime64('2026-06-01')-E0)/DAY))&(o['dt']<=30)
vx,vy=np.nanmedian(o['vx'][s][:,q]),np.nanmedian(o['vy'][s][:,q]); x,y=o['x'][q].mean(),o['y'][q].mean(); X0,Y0=T.transform(x,y); X1,Y1=T.transform(x+vx/3,y+vy/3); U=np.array([X1-X0,Y1-Y0]); sp=np.hypot(vx,vy); U/=np.hypot(*U); N=np.array([-U[1],U[0]]); print('speed %.0f m/yr, compass direction %.0f degrees'%(sp,np.degrees(np.arctan2(*U))%360),'centre',round(X0),round(Y0))
n=len(Z['ids']); W=[(Z[f'nir{i}']<.12)&(Z[f'swir16{i}']<.05)&(Z[f'green{i}']<.22)&(Z[f'green{i}']>0) for i in range(n)]
def box(a,x0,y0,x1,y1): return a[int((b[3]-y1)/res):int((b[3]-y0)/res),int((x0-b[0])/res):int((x1-b[0])/res)]
off=np.arange(-8000,8001,200.); L=np.arange(-6000,14001,40.); P0=np.array([X0,Y0]); F=np.full((n,len(off)),np.nan)
for i in range(n):
    print(str(Z['ids'][i])[8:17],'counted as water: ice inland %.3f, land in the south %.3f'%(box(W[i],497000,8924000,505000,8932000).mean(),box(W[i],480000,8914500,495000,8920000).mean()))
    for j,a in enumerate(off):
        p=P0+N*a+np.outer(L,U); r,c=(b[3]-p[:,1])/res-.5,(p[:,0]-b[0])/res-.5; ins=(r>0)&(c>0)&(r<W[i].shape[0]-1)&(c<W[i].shape[1]-1); w=np.where(ins,map_coordinates(W[i].astype('f4'),[r.clip(0,W[i].shape[0]-1),c.clip(0,W[i].shape[1]-1)],order=0),np.nan)
        if not (w[:5]==0).all(): continue          # the line must start on ice
        for k in range(len(L)-10):
            if w[k]==1 and np.nanmean(w[k:k+10])>=.8 and np.isfinite(w[k:k+10]).all(): F[i,j]=L[k]; break
np.savez(f'{R}work/seafrontline_{nm}.npz',F=F,off=off,U=U,P0=P0,ids=Z['ids'])
print('line offset (m)  '+'  '.join(str(v)[8:17] for v in Z['ids'])); [print('%7.0f  '%a+'  '.join('%9.0f'%v for v in F[:,j])) for j,a in enumerate(off) if j%3==0]
for i in range(n-1):
    g=F[-1]-F[i]; k=np.isfinite(g); print(str(Z['ids'][i])[8:17],'->',str(Z['ids'][-1])[8:17],'lines',k.sum(),'median %.0f m, forward more than 40 m: %d, back more than 40 m: %d, largest advance %.0f m; lines that moved forward by over 200 m: %d with median %.0f m'%(np.nanmedian(g),(g>40).sum(),(g<-40).sum(),np.nanmax(g),(g>200).sum(),np.nanmedian(g[g>200]) if (g>200).any() else np.nan) if k.any() else 'none')
P=[]
for i in range(n):
    im=(np.dstack([Z[f'swir16{i}']/.5,Z[f'nir{i}'],Z[f'green{i}']]).clip(0,1)*255).astype('u1'); im=Image.fromarray(im); D=ImageDraw.Draw(im); px=lambda p:((p[0]-b[0])/res,(b[3]-p[1])/res)
    for j,a in enumerate(off):
        if np.isfinite(F[i,j]): u,v=px(P0+N*a+U*F[i,j]); D.ellipse((u-4,v-4,u+4,v+4),fill=(255,255,0))
        if i==n-1 and np.isfinite(F[0,j]): u,v=px(P0+N*a+U*F[0,j]); D.ellipse((u-3,v-3,u+3,v+3),fill=(255,0,0))
    D.line([px(P0),px(P0+U*3000)],fill=(255,0,255),width=3); D.text((6,6),str(Z['ids'][i]),fill=(255,0,0)); P.append(im)
C=Image.new('RGB',(2*P[0].size[0]+6,((n+1)//2)*(P[0].size[1]+6))); [C.paste(p,((k%2)*(P[0].size[0]+6),(k//2)*(P[0].size[1]+6))) for k,p in enumerate(P)]; C.thumbnail((1400,1400)); C.save(f'{R}work/seafrontline_{nm}.png')
