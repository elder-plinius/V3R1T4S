from direct import *
command(['clang++','-O3','-std=c++17','verify-data.cpp','-o','verify-data'])
command(['./verify-data'],0,'verify-data.log')
for q in ['board.py','seeds.py']:
    out=Path(q+'.repeat.log')
    command(['python3','-B',q],0,out)
    assert out.read_bytes()==Path(q[:-3]+'.log').read_bytes()
command(['./census'],0,'repeat-nodes.log',500)
assert Path('repeat-nodes.log').read_bytes()==Path('census-nodes.log').read_bytes()
command(['python3','-B','census.py'],0,'repeat-census.log')
assert Path('repeat-census.log').read_bytes()==Path('census.log').read_bytes()
print('EXTRAS PASS')
