"""Regenerate all nimber periods in the target row and bind them to both saved runs."""
import hashlib
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

sys.path.insert(0,str(Path(__file__).resolve().parent))
from records import N, FULL, STEP, ENGINES, require, number, game, measured, intervals
from records import combine, load, save, object_text
from independent import confirm
from oracle import sequence, witnesses
from binary import solve
from ledger import regular, logged, single_stream

BUILD=Path('how-we-built-it')
CHECK=Path('verify-it-yourself')
PRIOR=BUILD/'prior'
OBJ=Path('object')/'A389690_29.txt'
THIRD='timetables'
ALL=(*ENGINES,THIRD)
# Earlier published values of the same statistic, in order from n=1. See table record.
KNOWN=(2,4,6,8,10,12,22,25,28,58,54,87,114,144,189,336,306,456,728,1178,1180,4464,
       3570,3680,4104,10400,10400)


def hash_text(raw):
    return hashlib.sha256(raw).hexdigest()


def compile_programs(tmp, methods):
    for name in methods:
        src=(BUILD if name in ENGINES else CHECK)/(name+'.cpp')
        regular(src)
        subprocess.run(['c++','-O3','-std=c++17',str(src),'-o',str(tmp/name)],check=True)
        print('compiled',name,hash_text(src.read_bytes()),flush=True)


def invoke(exe,n,lo,hi):
    label=exe.parent/'fresh.bin'
    require(not label.exists(), 'stale label stream')
    text=subprocess.check_output([str(exe),str(n),str(lo),str(hi),str(label)])
    raw=label.read_bytes()
    label.unlink()
    block,vals=measured(n,lo,hi,raw,text)
    return block,vals,raw


def parse_object(raw):
    lines=raw.decode('ascii').splitlines()
    require(lines[:2]==['sequence A389690','n 29'],'identity or width')
    best=number(lines[2].split()[1])
    winners=[]
    k=4
    while lines[k].startswith('maximising '):
        s=tuple(map(number,lines[k].split()[1:]))
        require(s and s==tuple(sorted(set(s))) and s[0]>0 and s[-1]==N,'invalid subtraction set')
        winners.append(sum(2**(d-1) for d in s[:-1]))
        t,p=confirm(s)
        require(p==best,'wrong period for witness')
        print('legal play and literal recurrence',*s,'onset',t,'period',p,flush=True)
        k+=1
    bins={}
    for line in lines[k+1:]:
        p,c=map(number,line.split())
        require(p not in bins,'duplicate global bin')
        bins[p]=c
    require(object_text(N,bins,winners)==raw,'canonical object')
    return best


def earlier_summary(n,blocks,stream):
    counts,winners=combine(n,blocks)
    require(max(counts)==KNOWN[n-1],'prior nimber maximum')
    row=object_text(n,counts,winners)
    return (f'{n} {sum(counts.values())} {max(counts)} {len(winners)} {len(counts)} '
            f'{hash_text(row)} {stream.hexdigest()}\n').encode('ascii'),row


def historical(tmp,methods,width,dest=None):
    """Independent check of earlier cells, or regeneration of the original two records."""
    log={m:bytearray() for m in methods}
    ps=None
    for n in range(1,width+1):
        size=2**(n-1)
        blocks={m:[] for m in methods}
        digests={m:hashlib.sha256() for m in methods}
        for lo in range(0,size,STEP):
            hi=min(size,lo+STEP)
            last=None
            for name in methods:
                b,vals,raw=invoke(tmp/name,n,lo,hi)
                require(last is None or last==raw,'prior label discrepancy')
                blocks[name].append(b)
                digests[name].update(raw)
                last=raw
            if n<=12:
                require(lo==0 and hi==size,'small interval')
                for s in witnesses(n):
                    ident=sum(2**(d-1) for d in s[:-1])
                    require(game(n,ident)==s and sequence(s)[1]==vals[ident],'literal prior')
        for name in methods:
            line,text=earlier_summary(n,blocks[name],digests[name])
            log[name].extend(line)
        if n==23:
            ps=text
            s=(2,3,5,7,9,10,13,14,16,18,20,21,22,23)
            require(confirm(s)[1]==3570,'initial nimber prerequisite')
            print('nimber 23 all sets',size,'first gap',3570,'row',hash_text(ps),flush=True)
        elif n>=24:
            print('nimber',n,'sets',size,'row',hash_text(text),flush=True)
    require(ps is not None and all(log[methods[0]]==v for v in log.values()),'prior records')
    if dest is None:
        require(ps==(PRIOR/'nim23.txt').read_bytes(),'prior nimber row')
        for name in ENGINES:
            lines=(PRIOR/(name+'.txt')).read_bytes().splitlines(keepends=True)
            require(len(lines)==len(KNOWN),'earlier comparison count')
            require(b''.join(lines[:width])==log[methods[0]],'earlier checks differ')
            for i,x in enumerate(lines,1):
                a=x.decode('ascii').split()
                require(len(a)==7 and list(map(number,a[:3]))==[i,2**(i-1),KNOWN[i-1]],'prior terms')
                require(number(a[3])>0 and number(a[4])>0,'prior counts')
                require(all(len(h)==64 and all(c in '0123456789abcdef' for c in h) for h in a[5:]),'prior digests')
        require((PRIOR/'window.txt').read_bytes()==(PRIOR/'replay.txt').read_bytes(),'prior methods differ')
    else:
        dest.mkdir(parents=True)
        (dest/'nim23.txt').write_bytes(ps)
        for name,data in log.items():
            (dest/(name+'.txt')).write_bytes(data)
    binary=solve(tmp/'outcome',25,1036,False)
    require(sequence((5,8,17,20,25),True)[:2]==(0,1036),'initial binary witness')
    if dest is None:
        require((PRIOR/'outcome25.txt').read_bytes()==binary,'binary reconstruction')
    else:
        (dest/'outcome25.txt').write_bytes(binary)
    print('binary 25 full histogram',hash_text(binary),flush=True)


def samples():
    indices=[]
    score={}
    for i in range(400):
        tag=('sg29-control-v1-'+str(i)).encode('ascii')
        m=int(hash_text(tag),16)%FULL
        require(m not in score, 'duplicate control')
        t,p,_=sequence(game(N,m))
        score[m]=p
        indices.append(f'{i}\t{m}\t{t}\t{p}\n')
    require(len(score)==400,'not 400 controls')
    return score,''.join(indices).encode('ascii')


def sources(tmp,names,controls,saved=None):
    """Run the specified algorithms on the entire population, without pruning."""
    records={key:[] for key in names}
    measured_hashes=logged(saved) if saved is not None else None
    stream=hashlib.sha256()
    seen={name:set() for name in names}
    marks={i:[] for i in range(FULL//STEP)}
    for k in controls:
        marks[k//STEP].append(k)
    for j,(lo,hi) in enumerate(intervals()):
        last=None
        for key in names:
            block,vals,raw=invoke(tmp/key,N,lo,hi)
            require(last is None or raw==last,'different ordered labels')
            last=raw
            if key==names[0]:
                stream.update(raw)
            if saved is not None:
                require(hash_text(raw)==measured_hashes[j],'ordered interval bytes disagree')
                for other in ENGINES:
                    require(block==saved[other][j],f'block {j} vs {other}')
            for m in marks[j]:
                require(m not in seen[key] and controls[m]==vals[m-lo],'control vs label')
                seen[key].add(m)
            for offset in (0,hi-lo-1):
                require(vals[offset]==sequence(game(N,lo+offset))[1],'direct interval edge')
            records[key].append(block)
        if (j+1)%16==0:
            print('independently regenerated through',hi,flush=True)
    require(all(s==set(controls) for s in seen.values()),'control coverage')
    for key in names:
        require(records[key]==records[names[0]],'replayed records differ')
    if saved is not None:
        require(stream.hexdigest()==single_stream(),'whole stream disagrees')
    print('ordered labels SHA-256',stream.hexdigest(),flush=True)
    return records


def control_lines(score,values):
    best=max(score.values())
    peak=max(values)
    print('controls:',len(score))
    print('best_control:',best)
    print('real:',peak)
    print('real_beats_all_controls:','yes' if peak>best else 'no')
    print('command: sh verify-it-yourself/run_checks.sh',flush=True)
    require(peak>best,'control threshold')


def read_records():
    ledger=BUILD/'intervals'
    require(ledger.is_dir() and not ledger.is_symlink() and not BUILD.is_symlink(),'record paths')
    require(sorted(p.name for p in ledger.iterdir())==sorted(ENGINES),'method list')
    saved={name:load(ledger/name) for name in ENGINES}
    require(saved['window']==saved['replay'],'independent interval records disagree')
    return saved


def live_probes(tmp,saved,score):
    # Test each submitted code path on the full control population and four
    # complete intervals. The full third computation follows in check().
    for method in ENGINES:
        for m,p in score.items():
            got=subprocess.check_output([str(tmp/method),'29',str(m),str(m+1)])
            require(got==f'29 {m} {m+1} 1 {p} {m} 1\n{p} 1\n'.encode(),'single-case replay')
        for k in (0,255,256,511):
            block,_,_=invoke(tmp/method,N,k*STEP,(k+1)*STEP)
            require(block==saved[method][k],'recorded source probe')
        print(method,'all 400 controls and 4 recorded intervals matched',flush=True)


def check(tmp):
    for path in (BUILD/'controls.tsv',BUILD/'test-design.txt',BUILD/'null_test.md',
                 PRIOR/'nim23.txt',PRIOR/'outcome25.txt',PRIOR/'window.txt',PRIOR/'replay.txt'):
        regular(path)
    claimed=regular(OBJ).read_bytes()
    parse_object(claimed)
    saved=read_records()
    controls,tsv=samples()
    require(tsv==(BUILD/'controls.tsv').read_bytes(),'control table differs')
    compile_programs(tmp,(*ALL,'outcome'))
    historical(tmp,ALL,23)
    live_probes(tmp,saved,controls)
    records=sources(tmp,(THIRD,),controls,saved)
    totals,peaks=combine(N,records[THIRD])
    for name in ENGINES:
        require(combine(N,saved[name])==(totals,peaks),'rebuilt frequencies')
    control_lines(controls,totals)
    record=(f'controls: {len(controls)}\nbest_control: {max(controls.values())}\n'
            f'real: {max(totals)}\nreal_beats_all_controls: yes\n'
            'command: sh verify-it-yourself/run_checks.sh\n')
    require((BUILD/'null_test.md').read_bytes()==record.encode('ascii'),'control receipt')
    row=object_text(N,totals,peaks)
    require(row==claimed,'final object differs from full regeneration')
    print('independent sweep matched both sets of 512 interval records, all',sum(totals.values()),'labels')
    print('distinct periods',len(totals),'maximising sets',len(peaks))
    print('terminal object comparison equal',hash_text(row),flush=True)


def command():
    os.umask(0o077)
    if hasattr(os,'getpriority'):
        delta=10-os.getpriority(os.PRIO_PROCESS,0)
        if delta>0:
            os.nice(delta)
    with TemporaryDirectory(prefix='sg-') as tmpname:
        tmp=Path(tmpname).resolve()
        if len(sys.argv)==1:
            check(tmp)
            return
        if sys.argv[1:]==['--inspect']:
            saved=read_records()
            logged(saved)
            single_stream()
            totals,peaks=combine(N,saved['window'])
            text=object_text(N,totals,peaks)
            require(text==regular(OBJ).read_bytes(),'aggregate and object differ')
            parse_object(text)
            print('stored records and individual witnesses only',hash_text(text))
            return
        if len(sys.argv)==3 and sys.argv[1] in ('--rebuild','--history'):
            dest=Path(sys.argv[2])
            require(not dest.exists() and not dest.is_symlink(),'new path required')
            if sys.argv[1]=='--history':
                compile_programs(tmp,(*ENGINES,'outcome'))
                historical(tmp,ENGINES,27,dest)
                return
            compile_programs(tmp,ENGINES)
            controls,tsv=samples()
            blocks=sources(tmp,ENGINES,controls)
            totals,peaks=combine(N,blocks['window'])
            control_lines(controls,totals)
            for name in ENGINES:
                save(dest/'intervals'/name,blocks[name])
            (dest/'controls.tsv').write_bytes(tsv)
            (dest/OBJ.name).write_bytes(object_text(N,totals,peaks))
            print('rebuilt from source',hash_text((dest/OBJ.name).read_bytes()))
            return
        raise ValueError('use no arguments, --inspect, --rebuild NEW or --history NEW')


if __name__=='__main__':
    command()
