"""Download one instance: python3 fetch.py HASH OUT.wcnf.xz SOURCE      (Python standard library only)
SOURCE 'gbd' = https://benchmark-database.de/file/HASH?context=wcnf ; SOURCE '<year>.zip' = that archive of the MaxSAT Evaluation
benchmark collection, Zenodo record 21283148, from which only the one member is read (HTTP byte ranges, not the whole archive)."""
import io, sys, urllib.request, zipfile
UA = {'User-Agent': 'python-urllib'}
def get(url, **h): return urllib.request.urlopen(urllib.request.Request(url, headers=dict(UA, **h)), timeout=600)
class Remote(io.RawIOBase):
    def __init__(self, url):
        self.url, self.pos = url, 0
        r = get(url, Range='bytes=0-0'); assert r.status == 206; self.size = int(r.headers['Content-Range'].split('/')[1])
    def seekable(self): return True
    def readable(self): return True
    def tell(self): return self.pos
    def seek(self, o, w=0): self.pos = o if w == 0 else self.pos + o if w == 1 else self.size + o; return self.pos
    def readinto(self, buf):
        if self.pos >= self.size: return 0
        b = get(self.url, Range='bytes=%d-%d' % (self.pos, min(self.pos + len(buf), self.size) - 1)).read()
        buf[:len(b)] = b; self.pos += len(b); return len(b)
h, out, src = sys.argv[1:4]
if src == 'gbd':
    with get('https://benchmark-database.de/file/%s?context=wcnf' % h) as r, open(out, 'wb') as f:
        while b := r.read(1 << 20): f.write(b)
else:
    z = zipfile.ZipFile(io.BufferedReader(Remote('https://zenodo.org/records/21283148/files/%s?download=1' % src), 1 << 20))
    m = [n for n in z.namelist() if h in n]; assert len(m) == 1, m
    open(out, 'wb').write(z.read(m[0]))
