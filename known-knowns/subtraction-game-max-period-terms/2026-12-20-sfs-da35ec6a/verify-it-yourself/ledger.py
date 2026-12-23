"""Read the two measured interval logs in order. Check each record against its computed block."""
from pathlib import Path
from datetime import datetime, timezone
from hashlib import sha256
from math import isfinite
import re

from records import N, ENGINES, frequencies, require


def regular(path):
    path = Path(path)
    require(path.is_file() and not path.is_symlink() and
            all(not p.is_symlink() for p in path.parents), 'ordinary local file required: '+str(path))
    size = path.stat().st_size
    require(0 < size <= 1_000_000, 'file size')
    return path


def logged(blocks):
    trace = {}
    for name in ENGINES:
        folder = Path('how-we-built-it')/'timing'
        rows = regular(folder/(name+'.tsv')).read_text('ascii').splitlines()
        require(len(rows)==len(blocks[name]), 'progress length')
        previous = None
        hashes = []
        for line,b in zip(rows,blocks[name]):
            utc,n,lo,hi,h1,h2,h3,cost = line.split('\t')
            stamp = datetime.fromisoformat(utc)
            require(stamp.tzinfo==timezone.utc and (previous is None or stamp>=previous), 'timestamps')
            previous = stamp
            require(isfinite(float(cost)) and float(cost)>0, 'elapsed time')
            require((n,lo,hi)==(str(N),str(b.lo),str(b.hi)), 'progress endpoints')
            summary = (f'{N} {b.lo} {b.hi} {b.hi-b.lo} {max(b.counts)} '
                       f'{b.leaders[0]} {len(b.leaders)}\n' + frequencies(b.counts))
            require(sha256(summary.encode('ascii')).hexdigest()==h1, 'progress summary')
            require(re.fullmatch('[a-f0-9]{64}',h2) and b.digest==h3, 'progress output digests')
            hashes.append(h2)
        trace[name] = hashes
    require(trace['window']==trace['replay'], 'progress stream digests differ')
    return trace['window']


def single_stream():
    p = regular('how-we-built-it/timing/stream.sha256')
    raw = p.read_bytes()
    require(re.fullmatch(b'[0-9a-f]{64}\n',raw), 'whole stream digest')
    return raw[:64].decode('ascii')
