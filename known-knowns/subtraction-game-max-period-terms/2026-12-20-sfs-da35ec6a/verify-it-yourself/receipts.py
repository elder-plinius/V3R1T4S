"""Cross-reference the recorded terminal runs with the frozen portable inputs. No new sweep here."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import sys, json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ledger import regular, logged, single_stream
from records import ENGINES, N, FULL, require, combine, object_text
from verify import CHECK, BUILD, OBJ, ALL, read_records, samples, parse_object


def digest(b):
    return sha256(b).hexdigest()


def changed(raw):
    lines=raw.decode('ascii').splitlines()
    k=next(i for i,s in enumerate(lines) if s.startswith('histogram '))+1
    choices=[i for i in range(k,len(lines)-1) if int(lines[i].split()[1])>=2]
    for i,delta in zip(choices[:2],(-1,1)):
        p,c=map(int,lines[i].split())
        lines[i]=f'{p} {c+delta}'
    return ('\n'.join(lines)+'\n').encode('ascii')


def expected_observations():
    locations=[]
    for phase,code in [('nim','389690'),('outcomes','389689'),('verification','389690')]:
        prefix='https://oeis.org/A'+code
        urls=[prefix,prefix+'/b'+code+'.txt']
        urls+=['https://oeis.org/history?seq=A'+code+suffix
               for suffix in ('','&start=10','&start=20','&start=30')]
        if phase!='verification':
            urls.append(prefix+'/a'+code+('_2.txt' if code=='389690' else '_1.txt'))
        locations.extend((phase,url) for url in urls)
    server='https://api.github.com/repos/elder-plinius/V3R1T4S/'
    query=server+'pulls?state=all&sort=created&direction=desc&per_page=100&page='
    locations.extend(('filings',query+str(k)) for k in range(1,16))
    locations.extend([('filings',server+'releases?per_page=100'),('verification-filings',query+'1')])
    return locations


def check_observations(raw,table):
    from collections import Counter
    from datetime import timedelta
    import re
    lines=raw.splitlines()
    require(lines and lines[0]=='phase\turl\tutc_start\tutc_end\thttp\tbytes\tsha256\tcontent-type\tdate\tlast-modified','source header')
    items=[r.split('\t') for r in lines[1:]]
    require(all(len(r)==10 for r in items),'source fields')
    require(Counter((r[0],r[1]) for r in items)==Counter(expected_observations()),'source URL coverage')
    previous={}
    for phase,url,a,b,status,size,h,kind,date,modified in items:
        require(status=='200' and re.fullmatch('[1-9][0-9]*',size) and re.fullmatch('[a-f0-9]{64}',h),'source status, size or digest')
        start,end=datetime.fromisoformat(a),datetime.fromisoformat(b)
        require(start.tzinfo==end.tzinfo==timezone.utc and start<=end and
                end-start<timedelta(minutes=2) and previous.get(phase,start)<=start,'source time')
        previous[phase]=end
        mime=('application/json' if 'filings' in phase else 'text/plain' if url.endswith('.txt') else 'text/html')
        require(kind.split(';')[0]==mime and date and modified,'source headers')
    entry,=[r for r in items if r[:2]==['verification','https://oeis.org/A389690']]
    require(entry[2] in table and entry[6] in table,'status receipt link')
    require(previous['nim']<=datetime.fromisoformat(entry[2]),'source phase order')
    return len(items)


def audit():
    saved=read_records()
    raw=regular(OBJ).read_bytes()
    peak=parse_object(raw)
    logged(saved)
    labels=single_stream()
    for name in ENGINES:
        counts,leaders=combine(N,saved[name])
        require(object_text(N,counts,leaders)==raw,'input row')
    obj_hash=digest(raw)
    controls,matrix=samples()
    require(matrix==regular(BUILD/'controls.tsv').read_bytes(),'controls')
    null=regular(BUILD/'null_test.md').read_text('ascii')
    require(null==(f'controls: {len(controls)}\nbest_control: {max(controls.values())}\nreal: {peak}\n'
                    'real_beats_all_controls: yes\ncommand: sh verify-it-yourself/run_checks.sh\n'),'controls record')
    folder=BUILD/'timing'
    outputs={}
    previous=None
    for kind in ('clean','balanced'):
        metadata=json.loads(regular(folder/(kind+'.json')).read_bytes())
        data=regular(folder/(kind+'.txt')).read_bytes()
        outputs[kind]=data
        start,end=[datetime.fromisoformat(metadata[x]) for x in ('start','end')]
        require(start.tzinfo==end.tzinfo==timezone.utc and start<end and
                (previous is None or previous<=start),'chronology')
        previous=end
        elapsed=metadata['elapsed_seconds']
        require(0<elapsed<=900 and abs((end-start).total_seconds()-elapsed)<2,'runtime')
        require(metadata['kind']==kind and metadata['command']=='sh verify-it-yourself/run_checks.sh','command')
        require(metadata['rc']==int(kind=='balanced'),'exit status')
        require(metadata['original_sha256']==obj_hash and
                metadata['object_sha256']==digest(raw if kind=='clean' else changed(raw)),'object inputs')
        require(metadata['stdout_sha256']==digest(data),'output digest')
    lines=outputs['clean'].decode().splitlines()
    def contains(s):require(lines.count(s)==1,'missing or duplicate output '+s)
    for name in (*ALL,'outcome'):
        src=regular((BUILD if name in ENGINES else CHECK)/(name+'.cpp'))
        contains('compiled '+name+' '+digest(src.read_bytes()))
    prior=BUILD/'prior'
    earlier=regular(prior/'window.txt').read_bytes()
    require(earlier==regular(prior/'replay.txt').read_bytes() and len(earlier.splitlines())==27,'earlier rows')
    n23=regular(prior/'nim23.txt').read_bytes()
    require(earlier.splitlines()[22].split()[5].decode()==digest(n23),'earlier nimber record')
    contains('nimber 23 all sets 4194304 first gap 3570 row '+digest(n23))
    contains('binary 25 full histogram '+digest(regular(prior/'outcome25.txt').read_bytes()))
    for name in ENGINES:
        contains(name+' all 400 controls and 4 recorded intervals matched')
    progress=[int(s.split()[-1]) for s in lines if s.startswith('independently regenerated through ')]
    require(progress==list(range(FULL//32,FULL+1,FULL//32)),'incomplete progress')
    contains('ordered labels SHA-256 '+labels)
    require(null.encode() in outputs['clean'],'control lines')
    tail=[f'independent sweep matched both sets of 512 interval records, all {FULL} labels',
          f'distinct periods {len(counts)} maximising sets {len(leaders)}',
          'terminal object comparison equal '+obj_hash,'PASS']
    require(lines[-4:]==tail,'terminal comparison')
    require(outputs['balanced']==('\n'.join(lines[:-4]+['FAIL'])+'\n').encode('ascii'),'negative trial coverage')
    require(regular(folder/'balanced-error.txt').read_bytes()==
            b'ValueError: final object differs from full regeneration\n','missing failure cause')
    require(outputs['clean'] in regular(CHECK/'RECEIPTS.md').read_bytes(),'clean transcript')
    table=regular('the-record-we-beat/A389690.md').read_text()
    for name in ('A389689(25) = 1036','A389690(23) = 3570','https://oeis.org/A389690',
                 'https://github.com/elder-plinius/V3R1T4S/pull/781','https://github.com/elder-plinius/V3R1T4S/pull/859'):
        require(name in table,'prior fact or reference absent')
    check_observations(regular('the-record-we-beat/observations.tsv').read_text(),table)
    print('Recorded terminal comparisons, counts, controls and source references agree.')
    print('Run the full check separately to regenerate game values. Public status requires a direct check.')


if __name__=='__main__':
    audit()
