"""Read or produce canonical interval records. No reference to a saved answer."""
from array import array
from collections import Counter
from hashlib import sha256
from pathlib import Path
from dataclasses import dataclass
import re
import sys

N = 29
FULL = 2 ** (N-1)
STEP = 524288
COLUMNS = 16
ENGINES = ('window', 'replay')


def require(value, reason):
    if not value:
        raise ValueError(reason)


def number(t):
    require(t.isascii() and t.isdigit() and t == str(int(t)), 'expected unsigned decimal')
    return int(t)


def game(n, index):
    require(1 <= n <= N and 0 <= index < 2 ** (n-1), 'index bounds')
    selected = []
    for d in range(1,n):
        index, use = divmod(index, 2)
        if use:
            selected.append(d)
    return tuple(selected+[n])


def intervals():
    for first in range(0, FULL, STEP):
        yield first, first+STEP


def label_hash(n, lo, hi, raw):
    return sha256(f'{n} {lo} {hi}\n'.encode('ascii') + raw).hexdigest()


@dataclass
class Block:
    width: int
    lo: int
    hi: int
    counts: Counter
    leaders: list
    digest: str

    def validate(self):
        require(1 <= self.width <= N and 0 <= self.lo < self.hi <= 2**(self.width-1), 'interval')
        require(self.counts and min(self.counts)>0 and min(self.counts.values())>0, 'empty bin')
        require(sum(self.counts.values())==self.hi-self.lo, 'interval total')
        require(self.leaders==sorted(set(self.leaders)), 'repeated or disordered winners')
        require(all(self.lo <= k < self.hi for k in self.leaders), 'local witness bounds')
        require(len(self.leaders)==self.counts[max(self.counts)], 'block multiplicity')
        require(re.fullmatch('[0-9a-f]{64}',self.digest), 'label digest')

    def encode(self):
        self.validate()
        head = f'B {self.width} {self.lo} {self.hi} {self.hi-self.lo} {max(self.counts)} '
        head += f'{len(self.leaders)} {len(self.counts)} {self.digest}\n'
        top = 'W ' + ' '.join(map(str,self.leaders)) + '\n'
        return (head + top + frequencies(self.counts)).encode('ascii')


def frequencies(counts):
    return ''.join(f'{key} {counts[key]}\n' for key in sorted(counts))


def read_values(blob):
    vals = array('I')
    require(vals.itemsize == 4, 'need 32-bit unsigned words')
    vals.frombytes(blob)
    if sys.byteorder != 'little':
        vals.byteswap()
    return vals


def measured(n, lo, hi, labels, summary):
    require(len(labels)==4*(hi-lo), 'label file length')
    vals = read_values(labels)
    bins = Counter(vals)
    peak = max(bins)
    leaders = [lo+i for i,value in enumerate(vals) if value==peak]
    block = Block(n,lo,hi,bins,leaders,label_hash(n,lo,hi,labels))
    block.validate()
    head = f'{n} {lo} {hi} {hi-lo} {peak} {leaders[0]} {len(leaders)}\n'
    require(summary==(head+frequencies(bins)).encode('ascii'), 'reported bins vs labelled outputs')
    return block,vals


def decode_shard(raw):
    require(0<len(raw)<1000000, 'shard size')
    rows = iter(raw.decode('ascii').splitlines())
    result = []
    for text in rows:
        header = text.split()
        require(len(header)==9 and header[0]=='B', 'missing block header')
        n,lo,hi,pop,peak,mult,nb = map(number,header[1:8])
        require(n==N and pop==STEP and hi-lo==STEP and 0<nb<=STEP, 'block length')
        top = next(rows).split()
        require(top[0]=='W' and len(top)==mult+1, 'leader list')
        counts = Counter()
        for _ in range(nb):
            key,value = map(number,next(rows).split())
            require(key not in counts and key>0 and value>0, 'invalid histogram')
            counts[key] = value
        b = Block(n,lo,hi,counts,list(map(number,top[1:])),header[8])
        b.validate()
        require(peak==max(counts),'local peak')
        result.append(b)
    require(len(result)==COLUMNS, 'wrong blocks per shard')
    require(b''.join(b.encode() for b in result)==raw, 'noncanonical shard')
    return result


def shard_names():
    return [f'{k:02d}.txt' for k in range(FULL//(STEP*COLUMNS))]


def load(folder):
    require(folder.is_dir() and not folder.is_symlink(), 'missing records directory')
    require(sorted(e.name for e in folder.iterdir())==shard_names(), 'changed shard list')
    result = []
    for name in shard_names():
        p = folder/name
        require(p.is_file() and not p.is_symlink(), 'missing shard')
        result.extend(decode_shard(p.read_bytes()))
    require([(b.lo,b.hi) for b in result]==list(intervals()), 'gaps, repeats or wrong order')
    return result


def save(folder, blocks):
    require([(b.lo,b.hi) for b in blocks]==list(intervals()), 'incomplete sweep')
    folder.mkdir(parents=True)
    for i,name in enumerate(shard_names()):
        raw = b''.join(b.encode() for b in blocks[i*COLUMNS:(i+1)*COLUMNS])
        require(len(raw)<1000000, 'shard too large')
        (folder/name).write_bytes(raw)
    require(load(folder)==blocks, 'readback')


def combine(n, blocks):
    total = Counter()
    winners = []
    cursor = 0
    for b in blocks:
        b.validate()
        require(b.width==n and b.lo==cursor, 'coverage')
        cursor=b.hi
        before = max(total, default=0)
        peak = max(b.counts)
        if peak>before:
            winners.clear()
        if peak>=before:
            winners.extend(b.leaders)
        total.update(b.counts)
    require(cursor==2**(n-1) and sum(total.values())==cursor, 'population')
    require(len(winners)==total[max(total)] and winners==sorted(set(winners)), 'global witnesses')
    return total,winners


def object_text(n, counts, winners):
    require(counts and min(counts)>0 and min(counts.values())>0, 'empty global bin')
    require(sum(counts.values())==2**(n-1), 'object total')
    require(winners==sorted(set(winners)) and len(winners)==counts[max(counts)], 'object ties')
    fields = ['sequence A389690',f'n {n}',f'value {max(counts)}',f'sets {2**(n-1)}']
    for m in winners:
        fields.append('maximising '+' '.join(map(str,game(n,m))))
    fields.append(f'histogram {len(counts)}')
    return ('\n'.join(fields)+'\n'+frequencies(counts)).encode('ascii')
