from direct import *
import filecmp
for s in 'AB':
    out=Path(f'{s}-range-new.log')
    command([claim/'tools/cadical','-q',claim/f'proof/range/{s}.cnf'],10,out,300)
    assert read_model(out)==read_model(claim/f'jobs/range-sat-{s}.out')
    validate(s,out,True)
Path('data').mkdir(exist_ok=True)
for prog in ['rows','pivot','orbit']:
    src=claim/'attempts'/('cover' if prog=='orbit' else 'packing')/'code'/(prog+'.cpp')
    command(['clang++','-O3','-std=c++17',src,'-o',prog])
command(['./rows','13','7','1','2','3','4','5','6','7'],0,'rows.log',400)
command(['./pivot','13','9'],0,'pivot.log',900)
for path in sorted((claim/'data').glob('*.bin')):
    assert filecmp.cmp(path,Path('data')/path.name,shallow=False)
    print('IDENTICAL',path)
command(['./orbit','4','131341','10000000','10000','regenerated.txt'],0,'orbit.log',300)
assert Path('regenerated.txt').read_bytes()==(claim/'candidates/quarter.txt').read_bytes()
print('SUPPLEMENTARY PASS')
