"""Serial execution with checkpoints tied to binary and parser digests."""
from pathlib import Path
import argparse, datetime as dt, hashlib, json, os, random, shlex, subprocess, sys, time
from aggregate import read_chunk, combine, moves, as_text
from reference import exact

def now():
    return dt.datetime.now(dt.timezone.utc)

def safety():
    if Path('../../PAUSE').exists():
        raise SystemExit('PAUSE')
    seconds = (until - now()).total_seconds()
    if seconds <= 1:
        raise SystemExit('budget exhausted')
    return min(120, seconds)

def invoke(n, lo, hi, filename):
    safety()
    if not filename.exists():
        command = [str(program), str(n), str(lo), str(hi)]
        start = time.monotonic()
        with subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                              text=True) as process:
            with (dest/'processes.txt').open('a') as log:
                print(now().isoformat(), process.pid, program.name, n, lo, hi, file=log)
            try:
                stdout, stderr = process.communicate(timeout=safety())
            except (subprocess.TimeoutExpired, SystemExit):
                process.kill()
                process.communicate()
                raise
            if process.returncode or stderr.strip():
                raise RuntimeError(f"engine {process.returncode} {stderr[:500]}")
        result = read_chunk(stdout,n,lo,hi)
        tmp = filename.with_suffix('.part')
        tmp.write_text(stdout)
        tmp.replace(filename)
        if hi-lo > 1:
            print(now().isoformat(), n, lo, hi, f"{time.monotonic()-start:.4f}s",flush=True)
        return result
    return read_chunk(filename.read_text(),n,lo,hi)

def row(n):
    stop = 1 << (n-1)
    size = 1 << args.bits
    parts = dest / f"row-{n:02d}"
    parts.mkdir(exist_ok=True)
    def stream():
        for i in range(0,stop,size):
            j = min(i+size,stop)
            yield invoke(n,i,j,parts/f"{i}-{j}.txt")
    best, mask, counts = combine(stream(),n)
    start, period = exact(moves(n,mask))
    if period != best:
        raise ValueError("witness failed")
    if n <= 26 and best != previous[n]:
        raise ValueError(f"earlier row {n} differs: {best} vs {previous[n]}")
    output = as_text(n,best,mask,counts)
    if n in (23,26):
        saved = Path(f'data/A389690_{n}.txt').read_text().splitlines()
        line = next(i for i,row in enumerate(saved) if row.startswith('histogram '))
        if saved[line:] != output.splitlines()[5:]:
            raise ValueError(f"historical histogram changed: {n}")
    (dest / f"n{n:02d}.txt").write_text(output)
    print(f"row {n}: sets={stop} periods={len(counts)} maximum={best} lowerMask={mask} multiplicity={counts[best]} onset={start}",flush=True)

def sample():
    cases = random.Random(38969027).sample(range(1<<26),400)
    controls = dest/'sample'
    controls.mkdir(exist_ok=True)
    with (dest/'controls.tsv').open('w') as f:
        for mask in cases:
            _,_,_,period,wit,_=invoke(27,mask,mask+1,controls/f"{mask}.txt")
            onset, ref = exact(moves(27,mask))
            if wit!=mask or period!=ref:
                raise ValueError(f"sample mismatch {mask}")
            print(mask,onset,period,sep='\t',file=f)
    print('400 predetermined mask checks passed',flush=True)

if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument('binary',type=Path)
    parser.add_argument('out',type=Path)
    parser.add_argument('until',type=dt.datetime.fromisoformat)
    parser.add_argument('--bits',type=int,default=18)
    parser.add_argument('--start',type=int,default=1)
    parser.add_argument('--stop',type=int,default=27)
    parser.add_argument('--skip-sample',action='store_true')
    args=parser.parse_args()
    if not (1<=args.start<=args.stop<=27 and 1<=args.bits<=26):
        parser.error('invalid range')
    program=args.binary.resolve(strict=True)
    until=args.until
    dest=args.out
    dest.mkdir(exist_ok=True,parents=True)
    spec=dict(binary=hashlib.sha256(program.read_bytes()).hexdigest(), bits=args.bits,
              harness=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              parser=hashlib.sha256(Path('aggregate.py').read_bytes()).hexdigest(),
              evaluator=hashlib.sha256(Path('reference.py').read_bytes()).hexdigest())
    config=dest/'config.json'
    if config.exists() and json.loads(config.read_text())!=spec:
        raise SystemExit("binary, splits or harness changed; use a fresh output folder")
    config.write_text(json.dumps(spec,sort_keys=True)+'\n')
    with (dest/'processes.txt').open('a') as log:
        print(now().isoformat(),"driver", os.getpid(),shlex.join(sys.argv), file=log)
    previous=dict(tuple(map(int,r.split())) for r in Path('data/b389690.txt').read_text().splitlines() if r and r[0].isdigit())
    previous.update({23:3570,24:3680,25:4104,26:10400})
    print(now().isoformat(), "driver pid", os.getpid(), spec,flush=True)
    if not args.skip_sample:
        sample()
    for n in range(args.start,args.stop+1):
        row(n)
    print(now().isoformat(),"driver finished")
