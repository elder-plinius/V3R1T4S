"""Cross-check the particular table icon without Pillow or any segmentation code."""
import sys,struct,zlib,hashlib,json,re
from pathlib import Path

def u32(s):return int.from_bytes(s,'big')
def png(data):
    assert data[:8]==b'\x89PNG\r\n\x1a\n';ptr=8;stream=b'';pal=[]
    while ptr<len(data):
        n=u32(data[ptr:ptr+4]);typ=data[ptr+4:ptr+8];s=data[ptr+8:ptr+8+n];ptr+=n+12
        assert zlib.crc32(typ+s)==u32(data[ptr-4:ptr])
        if typ==b'IHDR':w,h,b,kind,c,f,i=struct.unpack('>IIBBBBB',s);assert (c,f,i)==(0,0,0) and 0<w*h<1000000
        if typ==b'PLTE':pal=[tuple(s[k:k+3]) for k in range(0,len(s),3)]
        if typ==b'IDAT':stream+=s
        if typ==b'IEND':break
    assert ptr==len(data);raw=zlib.decompress(stream);ch={2:3,3:1,6:4}[kind];stride=(w*b*ch+7)//8;step=(b*ch+7)//8
    assert len(raw)==(stride+1)*h;prev=[0]*stride;rows=[]
    for y in range(h):
        k=y*(stride+1);ft=raw[k];row=[]
        for x,v in enumerate(raw[k+1:k+1+stride]):
            a=row[x-step] if x>=step else 0;up=prev[x];ul=prev[x-step] if x>=step else 0
            p=a+up-ul;paeth=min((a,up,ul),key=lambda t:abs(p-t));row.append((v+[0,a,up,(a+up)//2,paeth][ft])%256)
        if kind==3:out=[pal[(row[x*b//8]>>(8-b-(x*b)%8))%2**b] for x in range(w)]
        else:assert b==8;out=[tuple(row[x:x+3]) for x in range(0,len(row),step)]
        rows.append(out);prev=row
    return rows

def check(d):
    url='https://sicherman.net/7ominodd/';chart=(d/'hep.html').read_text();pointer=(d/'hex.html').read_text();assert '../7ominodd/' in pointer
    s=re.search(r'<H2><A NAME="bir">Birotary</A></H2>(.*?)<H2>',chart,re.S)[1];print(s.strip())
    assert re.findall(r'<H3>([^<]+)</H3>\s*<IMG SRC="(.*?)">',s)==[('Unsolved','7ounsz.png'),('Impossible','7oimpz.png'),('Holeless Variants','7oddz-h.png')]
    img=(d/'7ounsz.png').read_bytes();rows=png(img);print('chart',len(rows[0]),len(rows),hashlib.sha256(img).hexdigest())
    green=(204,255,102);black=(0,0,0);white=(255,255,255);x0=682;y0=1
    crop=[[rows[y0+8*j+4][x0+8*i+4] for i in range(3)] for j in range(4)]
    mask='/'.join(''.join('#' if c==green else '.' if c==white else '?' for c in r) for r in crop)
    assert mask=='#../###/.#./##.'
    def inside(x,y):return 0<=x<3 and 0<=y<4 and crop[y][x]==green
    # Render the local filled cells with one-pixel external outline, including concave grid corners.
    colors={};checks=0
    for i in range(-1,26):
        for j in range(-1,34):
            actual=rows[y0+j][x0+i];colors[actual]=colors.get(actual,0)+1
            if i%8==0 and j%8==0:continue
            states={inside((i-u)//8,(j-v)//8) for u in [0,1] for v in [0,1]}
            expected=black if len(states)>1 else green if True in states else white
            assert actual==expected,(i,j,actual,expected);checks+=1
    print('Unsolved',mask,'at',x0,y0,'nonvertex samples including border',checks,colors)
    return mask

expected={'hex.html': '9e6fab807ab740e58ad40f125401d7025afa9376fb98376249b9a18fff19fef3', 'hep.html': 'bc40f18105b2c7009359d099045a6e34f3af8ca9fc77ce03c243623e64a3c65c', '7ounsz.png': '4546bef67c66d4194969dcd5584e1edc8d53ed98080ac6e6d710e23abed510b9'}
if __name__=='__main__':
    if not __debug__ or len(sys.argv)!=2:raise SystemExit('use python3 snapshot.py DIRECTORY without -O')
    d=Path(sys.argv[1])
    for name,value in expected.items():
        p=d/name
        if p.stat().st_size>1000000 or hashlib.sha256(p.read_bytes()).hexdigest()!=value:raise SystemExit('not the same snapshot: '+name)
    check(d);print('PASS')
